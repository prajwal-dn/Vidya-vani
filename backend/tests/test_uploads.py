import unittest
from unittest.mock import patch

import pymupdf as fitz
from fastapi.testclient import TestClient

from backend.app.main import app
from backend.app.providers import TutorReply


class UploadLessonTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def form_data(self):
        return {
            "question": "Explain this page",
            "class_level": "7",
            "subject": "Science",
            "language": "English",
            "subtitle_language": "English",
            "preferred_name": "Ananya",
            "history": "[]",
        }

    def test_photo_reaches_vision_provider_with_source_reference(self):
        provider = _CaptureProvider()
        with patch("backend.app.main.configured_provider", return_value=provider):
            response = self.client.post(
                "/api/tutor/lesson",
                data=self.form_data(),
                files={"file": ("diagram.jpg", b"\xff\xd8\xffsample", "image/jpeg")},
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(provider.kwargs["subject"], "Science")
        self.assertEqual(provider.kwargs["images"][0]["media_type"], "image/jpeg")
        self.assertEqual(response.json()["sources"][0]["title"], "diagram.jpg")

    def test_pdf_extracts_page_text_and_renders_a_vision_preview(self):
        document = fitz.open()
        page = document.new_page()
        page.insert_text((72, 72), "Gravity pulls objects toward Earth.")
        pdf = document.tobytes()
        document.close()
        provider = _CaptureProvider()

        with patch("backend.app.main.configured_provider", return_value=provider):
            response = self.client.post(
                "/api/tutor/lesson",
                data=self.form_data(),
                files={"file": ("gravity.pdf", pdf, "application/pdf")},
            )

        self.assertEqual(response.status_code, 200)
        self.assertIn("[gravity.pdf, page 1]", provider.kwargs["source_text"])
        self.assertEqual(provider.kwargs["sources"][0]["pages"], [1])
        self.assertTrue(provider.kwargs["images"])

    def test_upload_returns_local_model_failure_without_fallback(self):
        class FailedLocalProvider:
            name = "Ollama"

            def answer(self, **kwargs):
                raise RuntimeError("Ollama is not reachable.")

        with patch("backend.app.main.configured_provider", return_value=FailedLocalProvider()):
            response = self.client.post(
                "/api/tutor/lesson",
                data=self.form_data(),
                files={"file": ("diagram.jpg", b"\xff\xd8\xffsample", "image/jpeg")},
            )

        self.assertEqual(response.status_code, 502)
        self.assertEqual(response.json()["detail"], "Ollama is not reachable.")


class _CaptureProvider:
    name = "Test provider"

    def answer(self, **kwargs):
        self.kwargs = kwargs
        return TutorReply(
            "This is a test explanation.",
            [],
            self.name,
            True,
            "ಇದು ಪರೀಕ್ಷಾ ವಿವರಣೆ.",
            sources=kwargs["sources"],
        )


if __name__ == "__main__":
    unittest.main()
