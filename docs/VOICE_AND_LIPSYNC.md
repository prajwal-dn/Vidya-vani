# Voice and Lip-Sync

## Current status

English is the only active language during local development. The UI defaults to English speech and subtitles, and the backend rejects Kannada tutoring, transcription and synthesis while `KANNADA_ENABLED=false`. Sarvam Saaras v4 and Bulbul v4 Flash remain available for English when `SARVAM_API_KEY` is configured. Browser speech is the visible output fallback; typed questions remain available if speech recognition is unavailable.

Kannada transcription and synthesis implementations remain in the speech adapter. To re-enable Kannada, set both `KANNADA_ENABLED=true` and `VITE_KANNADA_ENABLED=true`, then restart FastAPI and Vite. Kannada curriculum records and translations are not removed.

Before speech, the client removes Markdown markers and spells out common arithmetic operators while retaining punctuation for natural pauses. The backend synthesis endpoint returns WAV audio. AI-generated Chalk narration is played while cue timing gradually reveals validated board elements; the timing is approximate and is not phoneme-accurate.

Character mouth motion and hand gestures are tied to the active recording or audio playback state, so they stop when the actual generated audio ends. Eyelids blink periodically. This is playback-synchronized animation, not measured phoneme or viseme synchronization.

## Configuration

Ollama provides local tutoring; no LLM API key is required. Set `OLLAMA_MODEL` to an installed model. Set `SARVAM_API_KEY` only in the project-root `.env` if English speech services are needed. Optional speaker overrides are `SARVAM_KANNADA_SPEAKER` and `SARVAM_ENGLISH_SPEAKER`; synthesis uses Bulbul v4 Flash. The API status endpoint reports the selected local model without exposing credentials.

`KANNADA_ENABLED` controls backend access and `VITE_KANNADA_ENABLED` controls the UI options. Leave both false for English-only mode; set both true to restore Kannada.

Sarvam's REST transcription response provides phrase/chunk timestamps only when requested; this integration does not request word-level timing. Do not claim phoneme-accurate lip-sync. Rotate any credentials shared in chat or another shared location before configuring the local environment.
