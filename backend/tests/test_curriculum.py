import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pymupdf

from backend.app.curriculum import (
    get_curriculum_catalog,
    get_curriculum_coverage_report,
)
from backend.app.curriculum_ingest import ingest_authorized_batch, ingest_authorized_pdf


class CurriculumCatalogTests(unittest.TestCase):
    def test_catalog_lists_only_officially_linked_titles_and_marks_them_pending(self):
        response = get_curriculum_catalog(7, "English")
        textbooks = response["textbooks"]

        self.assertTrue(response["verified"])
        self.assertEqual(len(textbooks), 6)
        self.assertEqual(
            {subject["name"] for subject in response["subjects"]},
            {"Mathematics", "Science", "Social Science"},
        )
        self.assertTrue(all(book["authorization_status"] == "not_verified" for book in textbooks))
        self.assertTrue(all(book["import_status"] == "pending_authorization" for book in textbooks))
        self.assertTrue(all(book["listing_status"] == "official_listing_verified" for book in textbooks))
        self.assertTrue(all(book["chapter_contents_status"] == "verified" for book in textbooks))
        self.assertTrue(all(len(book["chapters"]) > 0 for book in textbooks))
        self.assertTrue(all(book["source_url"].startswith("https://textbooks.karnataka.gov.in/") for book in textbooks))

    def test_coverage_report_accurately_counts_textbooks_and_chapters(self):
        report = get_curriculum_coverage_report()
        self.assertEqual(report["total_official_textbooks"], 100)
        self.assertEqual(report["listing_verified_count"], 100)
        self.assertEqual(report["chapter_contents_verified_count"], 100)
        self.assertEqual(report["full_pdf_imported_count"], 0)
        self.assertEqual(report["authorization_verified_count"], 0)
        self.assertIn("Class 7 (English)", report["classes"])
        c7_eng = report["classes"]["Class 7 (English)"]
        self.assertEqual(c7_eng["textbooks_count"], 6)
        self.assertGreater(c7_eng["verified_chapters_count"], 50)
        self.assertGreater(c7_eng["verified_topics_count"], 150)

        # Verify primary and secondary classes
        c5_eng = report["classes"]["Class 5 (English)"]
        self.assertEqual(c5_eng["textbooks_count"], 4)
        self.assertGreater(c5_eng["verified_chapters_count"], 30)

        c10_eng = report["classes"]["Class 10 (English)"]
        self.assertEqual(c10_eng["textbooks_count"], 6)
        self.assertGreater(c10_eng["verified_chapters_count"], 40)

    def test_every_class_and_medium_has_only_records_found_in_the_official_listing(self):
        counts = {
            (class_level, medium): len(get_curriculum_catalog(class_level, medium)["textbooks"])
            for class_level in range(1, 11)
            for medium in ("Kannada", "English")
        }

        self.assertTrue(all(count == 4 for (class_level, _), count in counts.items() if class_level <= 5))
        self.assertTrue(all(count == 6 for (class_level, _), count in counts.items() if class_level >= 6))

    def test_unverified_chapters_and_topics_are_not_available(self):
        catalog = {
            "board": "Karnataka State Board",
            "academic_year": "2026-27",
            "license_status": "not_verified",
            "textbooks": [{
                "textbook_id": "book-1",
                "class_level": 7,
                "medium": "English",
                "subject": "Science",
                "chapters": [
                    {"chapter_id": "candidate", "title": "Unreviewed", "verified": False, "topics": []},
                    {
                        "chapter_id": "verified",
                        "title": "Reviewed",
                        "verified": True,
                        "topics": [
                            {"topic_id": "candidate-topic", "title": "Unreviewed topic", "verified": False},
                            {"topic_id": "verified-topic", "title": "Reviewed topic", "verified": True},
                        ],
                    },
                ],
            }],
        }
        with patch("backend.app.curriculum._load_catalog", return_value=catalog):
            textbook = get_curriculum_catalog(7, "English")["textbooks"][0]

        self.assertEqual([chapter["chapter_id"] for chapter in textbook["chapters"]], ["verified"])
        self.assertEqual(textbook["unverified_chapter_count"], 1)
        self.assertEqual([topic["topic_id"] for topic in textbook["chapters"][0]["topics"]], ["verified-topic"])
        self.assertEqual(textbook["chapters"][0]["unverified_topic_count"], 1)


class AuthorizedIngestionTests(unittest.TestCase):
    def setUp(self):
        self.record = {
            "textbook_id": "test-textbook",
            "board": "Karnataka State Board",
            "academic_year": "2026-27",
            "edition": "2026-27",
            "class_level": 7,
            "medium": "English",
            "subject": "Science",
            "source_url": "https://textbooks.karnataka.gov.in/example.pdf",
            "authorization_status": "not_verified",
        }

    def test_ingestion_is_blocked_without_recorded_authorization(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(PermissionError, "authorization_status"):
                ingest_authorized_pdf(self.record, Path(directory) / "missing.pdf", directory)

    def test_authorized_pdf_produces_page_cited_chunks_and_unverified_headings(self):
        with tempfile.TemporaryDirectory() as directory:
            pdf_path = Path(directory) / "sample.pdf"
            document = pymupdf.open()
            page = document.new_page()
            page.insert_text((72, 72), "Chapter 1: Gravity")
            page.insert_text((72, 104), "Gravity pulls objects toward Earth.")
            document.save(pdf_path)
            document.close()
            output_dir = Path(directory) / "indexed"
            record = {
                **self.record,
                "authorization_status": "authorized",
                "authorization_reference": "Written permission recorded for test",
            }

            report = ingest_authorized_pdf(record, pdf_path, output_dir)
            chunk = json.loads((output_dir / "test-textbook.jsonl").read_text(encoding="utf-8").splitlines()[0])

        self.assertEqual(report["status"], "extracted_needs_review")
        self.assertFalse(report["catalog_verified"])
        self.assertEqual(report["chapter_candidates"][0]["title"], "Chapter 1: Gravity")
        self.assertEqual(chunk["page_number"], 1)
        self.assertEqual(chunk["class_level"], 7)
        self.assertEqual(chunk["medium"], "English")
        self.assertEqual(chunk["topic_id"], None)
        self.assertIn("Gravity pulls objects", chunk["content"])

    def test_bulk_import_reports_each_entry_and_does_not_change_catalog(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            catalog_path = root / "catalog.json"
            batch_path = root / "batch.json"
            pdf_path = root / "sample.pdf"
            catalog = {"textbooks": [self.record]}
            catalog_path.write_text(json.dumps(catalog), encoding="utf-8")
            document = pymupdf.open()
            document.new_page().insert_text((72, 72), "Gravity pulls objects toward Earth.")
            document.save(pdf_path)
            document.close()
            batch_path.write_text(json.dumps({
                "imports": [
                    {
                        "textbook_id": "test-textbook",
                        "pdf_path": "sample.pdf",
                        "source_url": self.record["source_url"],
                        "authorization_status": "authorized",
                        "authorization_reference": "permission-123",
                    },
                    {
                        "textbook_id": "test-textbook",
                        "pdf_path": "sample.pdf",
                        "source_url": self.record["source_url"],
                        "authorization_status": "not_verified",
                        "authorization_reference": "",
                    },
                ],
            }), encoding="utf-8")

            result = ingest_authorized_batch(
                batch_path,
                root / "indexed",
                catalog_path=catalog_path,
            )
            unchanged_catalog = json.loads(catalog_path.read_text(encoding="utf-8"))

        self.assertEqual(result["status"], "completed_with_errors")
        self.assertEqual((result["succeeded"], result["failed"]), (1, 1))
        self.assertEqual(result["items"][0]["status"], "extracted_needs_review")
        self.assertEqual(result["items"][1]["status"], "failed")
        self.assertEqual(unchanged_catalog, catalog)


if __name__ == "__main__":
    unittest.main()
