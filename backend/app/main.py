import base64
import json
import os
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import pymupdf as fitz
from starlette.responses import Response

from .providers import configured_provider
from .curriculum import (
    get_catalog_overview,
    get_curriculum_catalog,
    get_curriculum_coverage_report,
)
from .speech import SpeechProviderError, sarvam_configured, synthesize_speech, transcribe_audio

load_dotenv()
KANNADA_ENABLED = os.getenv("KANNADA_ENABLED", "false").strip().lower() in {
    "1", "true", "yes",
}
KANNADA_DISABLED_MESSAGE = "Kannada is temporarily disabled during English-only development."
app = FastAPI(title="VIDYA VANI Tutor API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=2000)


class TutorRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    class_level: int = Field(ge=1, le=10)
    subject: str = Field(default="General", min_length=1, max_length=80)
    language: Literal["Kannada", "English"] = "English"
    subtitle_language: Literal["Kannada", "English", "None"] = "English"
    preferred_name: str = Field(default="Student", max_length=80)
    history: list[Message] = Field(default_factory=list, max_length=10)


class TutorResponse(BaseModel):
    answer: str
    subtitle: str | None = None
    chalk_lesson: dict | None = None
    sources: list[dict[str, object]] = Field(default_factory=list)
    visual_steps: list[dict[str, str]]
    provider: str
    is_ai: bool
    configuration_message: str | None = None


class SpeechRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2500)
    language: Literal["Kannada", "English"] = "English"


@app.get("/api/tutor/status")
def status():
    provider = configured_provider()
    speech_ready = sarvam_configured()
    curriculum = get_catalog_overview()
    speech = {
        "stt_configured": speech_ready,
        "tts_configured": speech_ready,
        "stt_provider": "Sarvam Saaras v4" if speech_ready else "Not configured",
        "tts_provider": "Sarvam Bulbul v4 Flash" if speech_ready else "Not configured",
    }
    return {
        "configured": True,
        "provider": provider.name,
        "llm": {
            "configured": True,
            "provider": provider.name,
            "model": getattr(provider, "model", None),
        },
        "speech": speech,
        "curriculum": curriculum,
        "kannada_enabled": KANNADA_ENABLED,
    }


@app.post("/api/tutor", response_model=TutorResponse)
def ask_tutor(request: TutorRequest):
    return _generate_tutor_reply(request)


def _generate_tutor_reply(
    request: TutorRequest,
    source_text: str = "",
    images: list[dict[str, str]] | None = None,
    sources: list[dict[str, object]] | None = None,
):
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=422, detail="Question cannot be blank.")
    if not KANNADA_ENABLED and (
        request.language == "Kannada" or request.subtitle_language == "Kannada"
    ):
        raise HTTPException(status_code=503, detail=KANNADA_DISABLED_MESSAGE)
    history = [message.model_dump() for message in request.history[-8:]]
    try:
        provider = configured_provider()
        reply = provider.answer(
            question=question,
            class_level=request.class_level,
            language=request.language,
            preferred_name=request.preferred_name,
            history=history,
            subtitle_language=request.subtitle_language,
            subject=request.subject,
            source_text=source_text,
            images=images,
            sources=sources,
        )
        config_message = reply.configuration_message
    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error
    return TutorResponse(
        answer=reply.answer,
        subtitle=(
            None
            if request.subtitle_language == "None"
            else reply.subtitle
            or (reply.answer if request.subtitle_language == request.language else None)
        ),
        visual_steps=reply.visual_steps,
        chalk_lesson=reply.chalk_lesson,
        sources=reply.sources or [],
        provider=reply.provider,
        is_ai=reply.is_ai,
        configuration_message=config_message,
    )


@app.get("/api/curriculum")
def curriculum_catalog(class_level: int, medium: Literal["Kannada", "English"]):
    if class_level < 1 or class_level > 10:
        raise HTTPException(status_code=422, detail="Class must be between 1 and 10.")
    try:
        return get_curriculum_catalog(class_level, medium)
    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error


@app.get("/api/curriculum/coverage")
def curriculum_coverage():
    try:
        return get_curriculum_coverage_report()
    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error


_UPLOAD_LIMIT = 10 * 1024 * 1024
_IMAGE_TYPES = {"image/jpeg", "image/png", "image/webp"}


def _read_uploaded_material(upload: UploadFile):
    content_type = (upload.content_type or "").split(";", 1)[0].strip().lower()
    filename = Path(upload.filename or "learning-material").name[:160]
    contents = upload.file.read(_UPLOAD_LIMIT + 1)
    if not contents:
        raise HTTPException(status_code=422, detail="The uploaded file is empty.")
    if len(contents) > _UPLOAD_LIMIT:
        raise HTTPException(status_code=413, detail="Uploads must be 10 MB or smaller.")

    if content_type in _IMAGE_TYPES:
        signatures = {
            "image/jpeg": contents.startswith(b"\xff\xd8\xff"),
            "image/png": contents.startswith(b"\x89PNG\r\n\x1a\n"),
            "image/webp": contents.startswith(b"RIFF") and contents[8:12] == b"WEBP",
        }
        if not signatures[content_type]:
            raise HTTPException(status_code=415, detail="The uploaded image format does not match its content.")
        return "", [{
            "media_type": content_type,
            "data": base64.b64encode(contents).decode("ascii"),
        }], [{"title": filename, "pages": []}]

    if content_type != "application/pdf":
        raise HTTPException(
            status_code=415,
            detail="Upload a PDF or a JPEG, PNG, or WebP image.",
        )

    try:
        document = fitz.open(stream=contents, filetype="pdf")
    except (fitz.FileDataError, RuntimeError, ValueError) as error:
        raise HTTPException(status_code=422, detail="This PDF could not be opened.") from error
    if document.is_encrypted:
        document.close()
        raise HTTPException(status_code=422, detail="Password-protected PDFs are not supported.")
    if not 1 <= document.page_count <= 100:
        document.close()
        raise HTTPException(status_code=422, detail="PDFs must contain between 1 and 100 pages.")

    page_text = []
    images = []
    included_pages = []
    rendered_pages = []
    try:
        for page_index, page in enumerate(document):
            page_number = page_index + 1
            text = page.get_text("text").strip()
            if text and sum(len(item) for item in page_text) < 30000:
                page_text.append(f"[{filename}, page {page_number}]\n{text[:4000]}")
                included_pages.append(page_number)
            if page_index < 3:
                page_size = page.rect
                scale = min(1.25, 1400 / max(page_size.width, page_size.height))
                pixmap = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
                image_bytes = pixmap.tobytes("jpg", jpg_quality=78)
                images.append({
                    "media_type": "image/jpeg",
                    "data": base64.b64encode(image_bytes).decode("ascii"),
                })
                rendered_pages.append(page_number)
    except (fitz.FileDataError, RuntimeError, ValueError) as error:
        raise HTTPException(status_code=422, detail="One or more PDF pages could not be processed.") from error
    finally:
        document.close()
    if not page_text and not images:
        raise HTTPException(status_code=422, detail="No readable pages were found in this PDF.")
    page_labels = sorted(set(included_pages + rendered_pages))
    source_text = "\n\n".join(page_text)
    if rendered_pages:
        source_text = (
            f"Rendered page images, in order: {', '.join(str(page) for page in rendered_pages)}.\n\n"
            f"{source_text}"
        )
    sources = [{"title": filename, "pages": page_labels[:50]}]
    return source_text, images, sources


@app.post("/api/tutor/lesson", response_model=TutorResponse)
def ask_tutor_with_upload(
    question: str = Form(..., min_length=1, max_length=2000),
    class_level: int = Form(..., ge=1, le=10),
    subject: str = Form("General", min_length=1, max_length=80),
    language: Literal["Kannada", "English"] = Form("English"),
    subtitle_language: Literal["Kannada", "English", "None"] = Form("English"),
    preferred_name: str = Form("Student", max_length=80),
    history: str = Form("[]"),
    file: UploadFile = File(...),
):
    try:
        history_items = json.loads(history)
        if not isinstance(history_items, list):
            raise ValueError("History must be a list.")
        request = TutorRequest(
            question=question,
            class_level=class_level,
            subject=subject,
            language=language,
            subtitle_language=subtitle_language,
            preferred_name=preferred_name,
            history=history_items[-10:],
        )
    except (ValueError, TypeError) as error:
        raise HTTPException(status_code=422, detail="Conversation history is invalid.") from error
    source_text, images, sources = _read_uploaded_material(file)
    return _generate_tutor_reply(request, source_text, images, sources)


@app.post("/api/speech/transcribe")
async def transcribe_question(
    audio: UploadFile = File(...),
    language: Literal["Kannada", "English"] = Form("English"),
):
    if not KANNADA_ENABLED and language == "Kannada":
        await audio.close()
        raise HTTPException(status_code=503, detail=KANNADA_DISABLED_MESSAGE)
    content_type = (audio.content_type or "").split(";", 1)[0].strip().lower()
    extensions = {
        "audio/webm": ".webm",
        "audio/ogg": ".ogg",
        "audio/mp4": ".m4a",
        "audio/mpeg": ".mp3",
        "audio/wav": ".wav",
        "audio/x-wav": ".wav",
        "audio/aac": ".aac",
        "audio/flac": ".flac",
    }
    if content_type not in extensions:
        await audio.close()
        raise HTTPException(status_code=415, detail="Use a supported audio recording format.")
    try:
        audio_bytes = await audio.read(10 * 1024 * 1024 + 1)
        result = await transcribe_audio(
            audio_bytes,
            f"question{extensions[content_type]}",
            content_type,
            language,
        )
    except SpeechProviderError as error:
        raise HTTPException(status_code=error.status_code, detail=str(error)) from error
    finally:
        await audio.close()
    return result


@app.post("/api/speech/synthesize")
async def synthesize_answer(request: SpeechRequest):
    if not KANNADA_ENABLED and request.language == "Kannada":
        raise HTTPException(status_code=503, detail=KANNADA_DISABLED_MESSAGE)
    try:
        audio_bytes = await synthesize_speech(request.text, request.language)
    except SpeechProviderError as error:
        raise HTTPException(status_code=error.status_code, detail=str(error)) from error
    return Response(
        content=audio_bytes,
        media_type="audio/wav",
        headers={
            "Cache-Control": "no-store",
            "X-Speech-Provider": "Sarvam Bulbul v4 Flash",
        },
    )
