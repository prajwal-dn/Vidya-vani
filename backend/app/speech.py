import base64
import binascii
import os
from typing import Literal

import httpx


SARVAM_API_URL = "https://api.sarvam.ai"
MAX_AUDIO_BYTES = 10 * 1024 * 1024


class SpeechProviderError(RuntimeError):
    def __init__(self, status_code: int, message: str):
        super().__init__(message)
        self.status_code = status_code


def sarvam_configured() -> bool:
    return bool(os.getenv("SARVAM_API_KEY", "").strip())


def _api_key() -> str:
    api_key = os.getenv("SARVAM_API_KEY", "").strip()
    if not api_key:
        raise SpeechProviderError(
            503, "Sarvam voice services are not configured. Set SARVAM_API_KEY on the backend."
        )
    return api_key


def _check_response(response: httpx.Response) -> None:
    if response.is_success:
        return
    if response.status_code == 429:
        raise SpeechProviderError(429, "Sarvam is rate-limited. Please wait a moment and retry.")
    if response.status_code in {401, 403}:
        raise SpeechProviderError(
            503, "Sarvam rejected its backend credentials. Check the server configuration."
        )
    if response.status_code >= 500:
        raise SpeechProviderError(502, "Sarvam is temporarily unavailable. Please try again.")
    raise SpeechProviderError(502, "Sarvam could not process this audio or speech request.")


def _provider_timeout(error: httpx.TimeoutException) -> SpeechProviderError:
    return SpeechProviderError(504, "Sarvam took too long to respond. Please try again.")


async def transcribe_audio(
    audio: bytes,
    filename: str,
    content_type: str,
    language: Literal["Kannada", "English"],
    transport: httpx.AsyncBaseTransport | None = None,
) -> dict[str, str | None]:
    if not audio:
        raise SpeechProviderError(422, "The recorded audio is empty.")
    if len(audio) > MAX_AUDIO_BYTES:
        raise SpeechProviderError(413, "Audio must be 10 MB or smaller.")

    fields = {
        "model": "saaras:v4",
        "language_code": "kn-IN" if language == "Kannada" else "en-IN",
        "mode": "codemix" if language == "Kannada" else "transcribe",
    }
    try:
        async with httpx.AsyncClient(
            timeout=httpx.Timeout(35.0, connect=5.0),
            transport=transport,
        ) as client:
            response = await client.post(
                f"{SARVAM_API_URL}/speech-to-text",
                headers={"api-subscription-key": _api_key()},
                data=fields,
                files={"file": (filename, audio, content_type)},
            )
    except httpx.TimeoutException as error:
        raise _provider_timeout(error) from error
    except httpx.HTTPError as error:
        raise SpeechProviderError(502, "Could not reach Sarvam speech recognition.") from error

    _check_response(response)
    try:
        payload = response.json()
    except ValueError as error:
        raise SpeechProviderError(502, "Sarvam returned an invalid transcription response.") from error
    if not isinstance(payload, dict):
        raise SpeechProviderError(502, "Sarvam returned an invalid transcription response.")
    transcript = payload.get("transcript")
    if not isinstance(transcript, str) or not transcript.strip():
        raise SpeechProviderError(502, "Sarvam did not detect any speech. Please try again.")
    detected_language = payload.get("language_code")
    return {
        "transcript": transcript.strip(),
        "language_code": detected_language if isinstance(detected_language, str) else None,
    }


async def synthesize_speech(
    text: str,
    language: Literal["Kannada", "English"],
    transport: httpx.AsyncBaseTransport | None = None,
) -> bytes:
    cleaned_text = text.strip()
    if not cleaned_text:
        raise SpeechProviderError(422, "Speech text cannot be blank.")
    if len(cleaned_text) > 2500:
        raise SpeechProviderError(422, "Speech text must be 2,500 characters or fewer.")

    language_code = "kn-IN" if language == "Kannada" else "en-IN"
    speaker_variable = (
        "SARVAM_KANNADA_SPEAKER" if language == "Kannada" else "SARVAM_ENGLISH_SPEAKER"
    )
    default_speaker = (
        "chaitra_kn_narration" if language == "Kannada" else "simran_en_narration"
    )
    body = {
        "text": cleaned_text,
        "language_code": language_code,
        "model": "bulbul:v4-flash",
        "speaker": os.getenv(speaker_variable, default_speaker),
        "pace": 0.92,
        "output_audio_codec": "wav",
    }
    try:
        async with httpx.AsyncClient(
            timeout=httpx.Timeout(35.0, connect=5.0),
            transport=transport,
        ) as client:
            response = await client.post(
                f"{SARVAM_API_URL}/text-to-speech",
                headers={
                    "api-subscription-key": _api_key(),
                    "Content-Type": "application/json",
                },
                json=body,
            )
    except httpx.TimeoutException as error:
        raise _provider_timeout(error) from error
    except httpx.HTTPError as error:
        raise SpeechProviderError(502, "Could not reach Sarvam speech synthesis.") from error

    _check_response(response)
    try:
        payload = response.json()
        if not isinstance(payload, dict):
            raise ValueError("Invalid response shape.")
        audios = payload.get("audios")
        if not isinstance(audios, list) or not audios or not all(
            isinstance(audio, str) for audio in audios
        ):
            raise ValueError("Missing audio data.")
        return base64.b64decode("".join(audios), validate=True)
    except (ValueError, binascii.Error) as error:
        raise SpeechProviderError(502, "Sarvam returned invalid audio data.") from error
