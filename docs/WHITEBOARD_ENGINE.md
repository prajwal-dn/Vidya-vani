# Whiteboard Engine

The classroom uses Chalk's MIT-licensed typed lesson schema, cue timeline, rough.js shapes and React SVG renderer in `src/chalk/`. The backend asks the configured tutor for a compact lesson clip; its output is filtered server-side and validated against Chalk's Zod schema before display. The client never executes model-provided code or markup.

Each clip contains narration segments and declarative board elements. Unicode-aware cue matching schedules Chalk elements against the narration timeline. Timing is approximate because the app currently synthesizes the whole lesson as one audio response; it is not phoneme-accurate. Play/pause, replay, and previous/next segment navigation are available. The old Photosynthesis illustration is no longer used as the classroom board.

When the provider is unavailable, the clearly labeled development fallback can answer supported questions but does not fabricate a Chalk board or textbook source. Unsupported or invalid lesson output is reported while the answer remains available.
