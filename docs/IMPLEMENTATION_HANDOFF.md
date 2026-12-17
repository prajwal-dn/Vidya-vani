# VIDYA VANI implementation handoff

This handoff describes the source snapshot updated in this working copy. It is not a claim that the product is production-ready.

## Changes in this pass

- Replaced the fixed Science / Mathematics / English dashboard cards with cards derived from the selected class and medium's textbook listings in `backend/curriculum/catalog.json`.
- Added dashboard entry points for Explore Anything and direct PDF/photo selection. The selected file is carried into the classroom upload flow.
- Connected the verified-topic selector's **Start selected topic** action to a textbook-aware classroom prompt.
- Removed the Photosynthesis-only sample quiz route and the unused Photosynthesis teaching-board component. The landing illustration is now a generic lesson-flow visual.
- Simplified Ollama's required structured output to `answer`, `subtitle`, and two `visual_steps`. The backend constructs and validates a compact Chalk clip from those model-generated steps. If a legacy/partial model-generated Chalk clip is supplied, it is retained only if it contains enough valid elements; otherwise the validated-step clip is used.
- Kept English-only mode and the Kannada provider code/configuration for later re-enablement.
- Updated the README to describe the actual limitations.

## Validation performed

- Backend test suite: **39 passed** (`python -m pytest -q` from the project root).
- The provider tests cover compact Ollama JSON, Chalk clip construction, provider errors, upload behavior, speech adapters and curriculum metadata.
- Live Ollama generation was **not** tested in this environment because this workspace cannot access the user's Windows Ollama service.
- Frontend production build was **not** verified here: the uploaded `node_modules` contains Windows-specific native packages, while this validation environment is Linux. Run `npm install` and `npm run build` on the Windows development machine.

## Still incomplete / limitations

1. The official textbook catalogue contains listings, not imported/authorized textbook content. The current catalogue has Mathematics, Environmental Studies, Science and Social Science listings where available. It does not prove that every subject or textbook for every class has been captured.
2. Chapter/topic selectors remain empty until authorized local PDFs are imported, extracted, and reviewed. The app must not invent chapter names.
3. The Ollama model is machine-dependent. Validate response latency and educational accuracy with the exact model installed on the Windows laptop.
4. The generated whiteboard currently uses two AI-generated teaching steps rendered as a simple connected Chalk board. Rich subject-specific diagrams and multi-segment narration still need further work.
5. Photo/scanned-page understanding needs a vision-capable model. The current text-only Ollama provider cannot reliably interpret photographs. PDF text extraction works for text-based PDFs; OCR is not included.
6. Progress tracking, real student authentication, school/guardian authorization, production persistence, and production-grade privacy controls are not implemented.
7. Kannada remains disabled for this development phase. Re-enable only after separate performance and quality testing.

## Windows verification

From the project root:

```powershell
# Install dependencies if needed
npm install
python -m pip install -r backend\requirements.txt

# Check the configured model
ollama list
Get-Content .env | Select-String '^OLLAMA_MODEL='

# Start both services
npm run dev:all

# In a second terminal, run backend tests
python -m pytest -q

# Check frontend type-check and production build
npm run build
```

Do not overwrite an existing `.env` when extracting this handoff. The archive intentionally excludes `.env`; retain your local environment file and rotate any API key that was exposed in previous prompts or screenshots.
