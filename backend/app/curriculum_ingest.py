import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlparse

import pymupdf


OFFICIAL_HOSTS = {
    "textbooks.karnataka.gov.in",
    "dsert.karnataka.gov.in",
    "diksha.gov.in",
}
MAX_PDF_BYTES = 500 * 1024 * 1024
MAX_PDF_PAGES = 3000
CHUNK_CHARACTERS = 1800
HEADING = re.compile(
    r"^(?:(?:chapter|unit|lesson)\s+[\w.-]+|(?:ಅಧ್ಯಾಯ|ಪಾಠ|ಘಟಕ)\s*[\w೦-೯.-]*)\s*[:.)\-–]?\s*(.{2,120})?$",
    re.IGNORECASE,
)


def _validate_textbook(record: dict) -> None:
    source = urlparse(record.get("source_url", ""))
    if source.scheme != "https" or not any(
        source.hostname == host or (source.hostname or "").endswith(f".{host}")
        for host in OFFICIAL_HOSTS
    ):
        raise ValueError("Textbook source must be an HTTPS URL from an approved official domain.")
    if record.get("authorization_status") != "authorized" or not str(
        record.get("authorization_reference", "")
    ).strip():
        raise PermissionError(
            "Import is blocked until authorization_status is 'authorized' and an authorization reference is recorded."
        )
    required = ("textbook_id", "board", "academic_year", "edition", "medium", "subject")
    if any(not isinstance(record.get(field), str) or not record[field].strip() for field in required):
        raise ValueError("Textbook metadata is incomplete.")
    if record.get("medium") not in {"Kannada", "English"}:
        raise ValueError("Only verified Kannada or English medium records can be ingested.")
    if isinstance(record.get("class_level"), bool) or record.get("class_level") not in range(1, 11):
        raise ValueError("Class must be between 1 and 10.")


def _chapter_heading(text: str):
    for line in text.splitlines()[:12]:
        candidate = line.strip()
        match = HEADING.fullmatch(candidate)
        if match:
            title = candidate[:160]
            return title
    return None


def _chunk_page(text: str):
    text = text.strip()
    chunks = []
    while text:
        end = min(CHUNK_CHARACTERS, len(text))
        if end < len(text):
            boundary = text.rfind(" ", 0, end)
            if boundary > CHUNK_CHARACTERS // 2:
                end = boundary
        chunks.append(text[:end].strip())
        text = text[end:].strip()
    return chunks


def ingest_authorized_pdf(record: dict, pdf_path: str | Path, output_dir: str | Path):
    _validate_textbook(record)
    pdf_path = Path(pdf_path)
    if not pdf_path.is_file() or pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Provide a local PDF file.")
    if pdf_path.stat().st_size > MAX_PDF_BYTES:
        raise ValueError("PDF exceeds the 500 MB ingestion limit.")

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    stem = re.sub(r"[^A-Za-z0-9_-]+", "-", record["textbook_id"]).strip("-")
    chunks_path = output_dir / f"{stem}.jsonl"
    report_path = output_dir / f"{stem}.report.json"
    if chunks_path.exists() or report_path.exists():
        raise FileExistsError("Ingestion output already exists; move or review it before re-running.")

    try:
        document = pymupdf.open(pdf_path)
    except (pymupdf.FileDataError, RuntimeError, ValueError) as error:
        raise ValueError("The PDF could not be opened.") from error
    if document.is_encrypted:
        document.close()
        raise ValueError("Password-protected PDFs cannot be ingested.")
    if not 1 <= document.page_count <= MAX_PDF_PAGES:
        document.close()
        raise ValueError("PDF must contain between 1 and 3,000 pages.")

    chunks = []
    chapter_titles = []
    current_chapter_id = None
    empty_text_pages = []
    visual_review_pages = []
    try:
        for page_index, page in enumerate(document):
            page_number = page_index + 1
            page_text = page.get_text("text").strip()
            if not page_text:
                empty_text_pages.append(page_number)
            if page.get_images(full=True):
                visual_review_pages.append(page_number)
            heading = _chapter_heading(page_text)
            if heading:
                if heading not in chapter_titles:
                    chapter_titles.append(heading)
                current_chapter_id = (
                    f"{record['textbook_id']}-chapter-{len(chapter_titles):03d}"
                )
            for chunk_index, content in enumerate(_chunk_page(page_text)):
                chunks.append({
                    "chunk_id": f"{record['textbook_id']}-p{page_number:04d}-c{chunk_index:02d}",
                    "board": record["board"],
                    "academic_year": record["academic_year"],
                    "edition": record["edition"],
                    "medium": record["medium"],
                    "class_level": record["class_level"],
                    "subject": record["subject"],
                    "textbook_id": record["textbook_id"],
                    "chapter_id": current_chapter_id,
                    "topic_id": None,
                    "page_number": page_number,
                    "source_url": record["source_url"],
                    "content": content,
                    "extraction_status": "text_extracted",
                })
    except (pymupdf.FileDataError, RuntimeError, ValueError) as error:
        raise ValueError("A PDF page could not be extracted.") from error
    finally:
        document.close()

    with chunks_path.open("x", encoding="utf-8", newline="\n") as output:
        for chunk in chunks:
            output.write(json.dumps(chunk, ensure_ascii=False) + "\n")
    report = {
        "textbook_id": record["textbook_id"],
        "source_url": record["source_url"],
        "chunks_path": str(chunks_path),
        "chunk_count": len(chunks),
        "chapter_candidates": [
            {"title": title, "verified": False}
            for title in chapter_titles
        ],
        "ocr_required_pages": empty_text_pages,
        "visual_review_pages": visual_review_pages,
        "topic_extraction": "not_performed",
        "catalog_verified": False,
        "status": "extracted_needs_review",
    }
    with report_path.open("x", encoding="utf-8") as output:
        json.dump(report, output, ensure_ascii=False, indent=2)
        output.write("\n")
    return report


def ingest_authorized_batch(
    batch_manifest_path: str | Path,
    output_dir: str | Path,
    catalog_path: str | Path | None = None,
):
    batch_manifest_path = Path(batch_manifest_path)
    catalog_path = Path(catalog_path) if catalog_path else Path(__file__).resolve().parents[1] / "curriculum" / "catalog.json"
    try:
        batch = json.loads(batch_manifest_path.read_text(encoding="utf-8"))
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError("The batch manifest or textbook catalog could not be read.") from error
    entries = batch.get("imports") if isinstance(batch, dict) else None
    if not isinstance(entries, list):
        raise ValueError("The batch manifest must contain an 'imports' list.")
    books = {
        book.get("textbook_id"): book
        for book in catalog.get("textbooks", [])
        if isinstance(book, dict) and isinstance(book.get("textbook_id"), str)
    }

    results = []
    for entry in entries:
        textbook_id = entry.get("textbook_id") if isinstance(entry, dict) else None
        try:
            if not isinstance(entry, dict):
                raise ValueError("Each import entry must be an object.")
            if not textbook_id or textbook_id not in books:
                raise ValueError("Textbook ID was not found in the catalog.")
            pdf_value = entry.get("pdf_path")
            if not isinstance(pdf_value, str) or not pdf_value.strip():
                raise ValueError("A local pdf_path is required.")
            pdf_path = Path(pdf_value)
            if not pdf_path.is_absolute():
                pdf_path = batch_manifest_path.parent / pdf_path
            record = {
                **books[textbook_id],
                "source_url": entry.get("source_url", ""),
                "authorization_status": entry.get("authorization_status", ""),
                "authorization_reference": entry.get("authorization_reference", ""),
            }
            report = ingest_authorized_pdf(record, pdf_path, output_dir)
            results.append({
                "textbook_id": textbook_id,
                "status": report["status"],
                "report_path": str(Path(report["chunks_path"]).with_suffix(".report.json")),
                "chunk_count": report["chunk_count"],
            })
        except (FileExistsError, OSError, PermissionError, ValueError) as error:
            results.append({
                "textbook_id": textbook_id,
                "status": "failed",
                "error": str(error),
            })

    failed = sum(result["status"] == "failed" for result in results)
    return {
        "status": "completed" if not failed else "completed_with_errors",
        "total": len(results),
        "succeeded": len(results) - failed,
        "failed": failed,
        "items": results,
    }


def main():
    parser = argparse.ArgumentParser(description="Extract authorized textbook PDFs into page-cited JSONL chunks.")
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--textbook-id")
    parser.add_argument("--pdf", type=Path)
    parser.add_argument("--batch-manifest", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    if args.batch_manifest:
        if args.manifest or args.textbook_id or args.pdf:
            parser.error("Use --batch-manifest or the single-PDF options, not both.")
        result = ingest_authorized_batch(args.batch_manifest, args.output_dir)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if result["failed"]:
            raise SystemExit(1)
        return
    if not args.manifest or not args.textbook_id or not args.pdf:
        parser.error("Provide --batch-manifest or all of --manifest, --textbook-id and --pdf.")
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        parser.error(f"The textbook manifest could not be read: {error}")
    record = next(
        (book for book in manifest["textbooks"] if book["textbook_id"] == args.textbook_id),
        None,
    )
    if not record:
        parser.error("Textbook ID was not found in the manifest.")
    report = ingest_authorized_pdf(record, args.pdf, args.output_dir)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
