# Curriculum Engine

## Verified source inventory

The Karnataka Textbook Society's official portal lists 2026–27 PDF links in Kannada and English medium folders for Classes 1–10. The metadata-only manifest at `backend/curriculum/catalog.json` records 100 core listings: Mathematics and EVS (Parts 1–2) for Classes 1–5; Mathematics, Science and Social Science (Parts 1–2) for Classes 6–10. The source portal also lists separate language-textbook groups; their school-medium mapping has not been added because that relationship needs verification.

The entries record the official source URL, listing URL, edition/year, class, subject, medium and current import/authorization state. Titles appear in the dashboard as **listed, not imported**. No chapter names are included. A HEAD request confirmed one Class 7 English Maths PDF is publicly reachable, but its advertised size is about 292 MB; other PDFs were not individually checked.

The portal footer states that rights are reserved and its content belongs to the Karnataka Textbook Society / School Education Department. I found no explicit permission to republish or index these books for VIDYA VANI. Therefore the source URLs are recorded, but no textbook PDF was downloaded or ingested; authorization remains `not_verified`. This is not a completed or verified chapter catalogue. DIKSHA redirected the filtered resource listing to login, so its Karnataka textbook contents could not be independently verified.

## Student navigation

The dashboard offers a Subject → Textbook → Chapter → Topic selector. The subject and textbook levels use the official listing metadata. Chapter and topic options are returned only when their catalog entries explicitly contain `"verified": true`; unreviewed candidates are excluded and reported as unavailable. Currently, chapter/topic navigation is unavailable because none of the textbooks have been imported and reviewed.

Reviewed entries should use stable IDs and an explicit verification flag, for example:

```json
{
  "chapter_id": "derived-during-review",
  "title": "<reviewed chapter title>",
  "verified": true,
  "topics": [
    {
      "topic_id": "derived-during-review",
      "title": "<reviewed topic title>",
      "verified": true
    }
  ]
}
```

The existing classroom upload remains available from each subject workspace. Students can attach a PDF or photo (up to 10 MB) and ask the configured tutor to explain it. This is per-question file tutoring, not persistent textbook indexing, and selecting a listing does not ground the answer in its PDF.

## Authorized local ingestion

`backend/app/curriculum_ingest.py` accepts local PDFs only when each catalog record is paired with `authorization_status: "authorized"` and a non-empty `authorization_reference`. The source must be an HTTPS URL from the official Karnataka textbook, DSERT or DIKSHA domains. The pipeline emits page-cited JSONL chunks and a review report. It does not download PDFs, perform OCR, infer topic IDs, create embeddings, update the catalog, or mark curriculum verified. Pages without selectable text are flagged for OCR; chapter headings are conservative candidates and must be reviewed.

For a future bulk import, copy `backend/curriculum/bulk-import.example.json` and add one entry per textbook. Paths may be absolute or relative to the batch file:

```json
{
  "imports": [
    {
      "textbook_id": "<textbook-id-from-catalog>",
      "pdf_path": ".\\pdfs\\class-7-science-part-1.pdf",
      "source_url": "https://textbooks.karnataka.gov.in/<official-source>",
      "authorization_status": "authorized",
      "authorization_reference": "<written-permission-reference>"
    }
  ]
}
```

Run the batch (each failed entry is reported and the command exits non-zero if any fail):

```powershell
python -m backend.app.curriculum_ingest `
  --batch-manifest backend\curriculum\bulk-import.json `
  --output-dir backend\curriculum\indexed
```

The original single-PDF command remains supported. Each successful extraction creates page-cited chunks and an `extracted_needs_review` report; existing outputs are never overwritten. The batch process does not change `catalog.json`. After OCR, chapter/topic review and authorization checks, reviewed entries can be added to the catalog with verified flags. Until then, they remain unavailable to student navigation.

Each extracted page chunk retains:

`Board -> Academic year -> Medium -> Class -> Subject -> Textbook -> Chapter candidate -> Topic (unset) -> Page`

The existing student PDF/photo flow is separate, in-memory tutoring and is not textbook ingestion or persistent RAG.
