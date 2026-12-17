# Architecture

## Current prototype

- React 19 + TypeScript + Vite
- React Three Fiber / Three.js for a procedural 3D teacher
- SVG for the declarative step-by-step board
- LocalStorage for synthetic demo profile persistence
- Sarvam Saaras v4 speech-to-text and Bulbul v4 Flash speech synthesis, with a transparent browser TTS fallback
- FastAPI `/api/tutor` endpoint with typed request/response validation
- Native local Ollama provider; model failures are returned rather than replaced with canned answers

## Planned modular backend

- FastAPI
- Pydantic
- SQLAlchemy
- SQLite development / PostgreSQL production
- Provider-independent LLM, speech, OCR and vision adapters
- PDF text extraction and RAG index
- Curriculum and source-reference models

## Core modules

- `LessonEngine`: typed visual steps and timeline state
- `TeacherScene`: replaceable GLB/GLTF or procedural character
- `VoiceAdapter`: provider or browser voice implementations
- `LipSyncAdapter`: phoneme/viseme timeline or honest audio fallback
- `CurriculumAdapter`: verified textbook hierarchy
- `QuestionAdapter`: textbook-grounded or supplementary answer routing

The frontend sends the current question, class level, spoken language, subtitle language, preferred name and recent chat turns. The API response contains answer text, optional translated subtitles and a bounded list of safe declarative visual steps. Microphone recordings reach Sarvam only through the backend; recognized text is sent to the existing tutor API. AI output is never executed as code. Configured-provider errors are surfaced rather than replaced with fallback answers.
