# VIDYA VANI

VIDYA VANI is a voice-first, interactive virtual classroom prototype for Karnataka students from Classes 1–10.

## Run locally

Install the frontend dependencies and FastAPI requirements. Copy `.env.example` to `.env`, add the new backend credentials described below, then start both servers:

```powershell
npm install
python -m pip install -r backend\requirements.txt
Copy-Item .env.example .env
npm run dev:all
```

Open the URL printed by Vite.

## Learning workflow

1. Open the landing page and create a local demo profile.
2. Choose a class; English is the only active language in this development phase.
3. Subject cards are generated from the available Karnataka textbook catalogue for the selected class and medium. They are not a hardcoded three-subject list.
4. Use Explore Anything for questions outside the listed textbook subjects.
5. Select a textbook, chapter and topic when verified chapter data is available. Start selected topic pre-fills a textbook-aware prompt in the classroom.
6. Ask a typed or spoken question; the local Ollama model returns a concise answer and two teaching steps. The backend turns those validated steps into a compact Chalk whiteboard clip.
7. Play, pause, replay, and navigate the generated lesson parts.
8. Upload a PDF or photo from the dashboard or classroom (up to 10 MB) and ask the teacher to explain it.

The curriculum catalogue currently contains official textbook listings, but textbook reuse authorization and chapter/topic verification are not complete. Therefore the chapter and topic selectors remain unavailable until authorized PDFs are ingested and reviewed. Do not treat a textbook listing as proof that its content has been imported.

Tutoring uses the local Ollama API at `http://localhost:11434/api/chat`; no hosted LLM key or network provider is used. Set `OLLAMA_MODEL` to an installed model and start Ollama before asking questions. `OLLAMA_NUM_CTX` defaults to 2048 and `OLLAMA_NUM_PREDICT` defaults to 512; both can be adjusted in `.env` within the documented safe ranges. Check installed models with `ollama list`. The backend requests a compact JSON response containing the answer and two teaching steps, then builds a validated Chalk clip from those model-generated steps. This reduces the structured output burden on small local models; it does not guarantee live generation speed or teaching accuracy.

Ollama text models do not analyze photos or scanned pages. Readable PDF text can be explained; when a photo or scanned page cannot be interpreted by the selected model, the app reports that limitation rather than pretending to have read it. OCR and vision-model support remain future work. English voice input/output can use Sarvam Saaras v4 and Bulbul v4 Flash when `SARVAM_API_KEY` is configured, with browser speech fallback for output. Provider failures are returned as errors; the tutor never substitutes a hardcoded answer.

English is the only active UI language for this development phase. Kannada speech and subtitle selectors are hidden, and the backend returns a clear temporary-disabled error for Kannada API requests. Curriculum metadata and Kannada speech adapters remain intact. Set both `KANNADA_ENABLED=true` and `VITE_KANNADA_ENABLED=true`, then restart the backend and Vite, to re-enable Kannada. Chalk lessons are validated before rendering; teacher mouth movement is an approximate speaking animation, not phoneme-accurate lip-sync. The app still uses a synthetic demo profile and does not claim production authentication.

### Backend services

- Ollama — local model runtime; no API key required.
- `OLLAMA_MODEL` — exact installed model name.
- `SARVAM_API_KEY` — optional English voice input and output while Kannada is disabled.

Keep `SARVAM_API_KEY` in the project-root `.env`; do not place secrets in frontend code or commits. The backend status endpoint reports the selected local model without exposing credentials.

### Test English voice tutoring

1. Start Ollama and verify the configured name with `ollama list`.
2. Set `OLLAMA_MODEL` in `.env`, then start the backend with `npm run dev:api` (or use `npm run dev:all`).
3. Open the classroom, allow microphone access, and ask a short question in English by voice or text.
4. Confirm the local model answer, Chalk board and English narration. Without a configured Sarvam key, browser speech is used for output.
5. Query `GET http://127.0.0.1:8000/api/tutor/status` to see the selected provider and model.

## Scripts

- `npm run dev` — start Vite
- `npm run dev:api` — start FastAPI on port 8000
- `npm run dev:all` — start both services
- `npm run build` — TypeScript check and production build
- `npm run preview` — preview the production build
- `python -m unittest discover -s backend\tests -v` — test tutoring, provider selection, Sarvam adapters and API routes
- `npm test` — test frontend helpers

## Documentation

- [Product requirements](docs/PRODUCT_REQUIREMENTS.md)
- [Open-source research](docs/OPEN_SOURCE_RESEARCH.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Student journey](docs/STUDENT_JOURNEY.md)
- [Teacher character](docs/TEACHER_CHARACTER.md)
- [Whiteboard engine](docs/WHITEBOARD_ENGINE.md)
- [Curriculum engine](docs/CURRICULUM_ENGINE.md)
- [Voice and lip-sync](docs/VOICE_AND_LIPSYNC.md)
- [Development roadmap](docs/DEVELOPMENT_ROADMAP.md)
- [Implementation handoff and remaining limitations](docs/IMPLEMENTATION_HANDOFF.md)
