# Open-Source Research

Research date: 22 November 2026.

## Chalk — ai-whiteboard-tutor

- Language/framework: TypeScript, Next.js 16, React 19, Zod, Tailwind, rough.js.
- Backend: Next.js route handlers; Vercel AI Gateway and TTS adapters.
- Licence: MIT, confirmed by the repository license file.
- Reusable: structured clip schema, cue-based drawing timeline, seeking, pause/resume, follow-up question context, safe element validation and sample/fallback mode.
- Limitations: tightly integrated with hosted AI and Vercel Gateway; English-first assumptions; no Karnataka curriculum or 3D teacher.
- Windows: source should run with Node.js and supported package dependencies.
- Paid APIs: live mode requires gateway credentials; sample mode works as a clearly labeled fallback.
- Security: server key handling and Zod/model-output validation are strong patterns. Hosted quotas and uploads require review before child use.

**Selection:** reuse the architecture and concepts, not a blind project copy. Chalk is the strongest foundation for the structured whiteboard engine.

## TextSage

- Language/framework: Python, FastAPI, vanilla JavaScript, PostgreSQL, Qdrant, Redis, Ollama.
- Licence: README claims MIT, but no license file was present in the inspected repository.
- Reusable: curriculum hierarchy, page-aligned PDF extraction, PyMuPDF/MinerU adapters, chunking, Qdrant retrieval and source-page metadata.
- Limitations: requires PostgreSQL, Qdrant, Redis and more infrastructure than the initial prototype; a hosted model is used for extraction; unverified textbook assumptions must not be presented as official.
- Windows: possible, but PostgreSQL/Qdrant/Redis/MinerU setup is more complex.
- Paid APIs: hosted inference is optional for some extraction stages; local Ollama can support inference.
- Security: upload, credential and data-retention controls need explicit implementation.

**Selection:** useful reference for RAG and PDF ingestion, but reject wholesale until licensing is clarified and child-safe isolation is designed.

## Remotion 3D AI Avatar

- Language/framework: TypeScript, React, Vite, React Three Fiber, Three.js, Express, Remotion.
- Licence: MIT, confirmed in the repository.
- Reusable: 3D scene structure, audio/lip-sync hook, browser speech recognition patterns and provider-independent API boundaries.
- Limitations: project is MIT, but packaged 3D identity may not match VIDYA VANI; README-level lip-sync should be audited because it may be text/energy driven; heavy OpenAI dependency.
- Windows: npm/Node and Express are Windows-compatible.
- Paid APIs: chat, TTS and vision require OpenAI or compatible providers.
- Security: API key separation is required; vision and recording need consent controls.

**Selection:** adapt patterns and 3D primitives only. Do not claim the available avatar is an authentic Indian teacher or that its lip-sync is production phoneme accuracy.

## StudyForge

- Language/framework: Python/FastAPI/SQLAlchemy and Next.js.
- Licence: MIT, confirmed in the repository.
- Reusable: adaptive progress concepts, spaced repetition, course/deletion semantics and SQLite-first development.
- Limitations: source anchoring and course-wide student privacy are not complete; not a voice/3D/whiteboard application.
- Windows: FastAPI and Next.js should work with Python 3.11+ and Node.js.
- Paid APIs: Anthropic or other models are configurable; local model support is intended.
- Security: account, child consent and multi-tenant school isolation still need product-specific work.

**Selection:** use as a reference for quizzes and progress, not as the application foundation.

## Final foundation

Build a modular React/Vite SPA for the vertical prototype, with:

- React Three Fiber procedural teacher replacement for the initial character.
- A typed, declarative SVG board engine with step, cue and animation state.
- Browser speech synthesis fallback and clearly labelled demo status.
- localStorage demo profile only.
- Provider-independent adapters planned for future FastAPI and RAG services.

No candidate repository was copied wholesale. Any future copied component will preserve its MIT license notice.
