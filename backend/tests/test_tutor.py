import unittest
from unittest.mock import patch

from fastapi import HTTPException

from backend.app.main import TutorRequest, ask_tutor, status
from backend.app.providers import TutorReply


class TutorRouteTests(unittest.TestCase):
    def test_tutor_defaults_to_english_speech_and_subtitles(self):
        request = TutorRequest(question="What is gravity?", class_level=7)
        self.assertEqual(request.language, "English")
        self.assertEqual(request.subtitle_language, "English")

    def test_kannada_tutoring_and_subtitles_are_temporarily_disabled(self):
        with patch("backend.app.main.KANNADA_ENABLED", False):
            with patch("backend.app.main.configured_provider") as configured:
                for request in (
                    TutorRequest(question="ನೀರು ಎಂದರೇನು?", class_level=5, language="Kannada"),
                    TutorRequest(
                        question="What is water?",
                        class_level=5,
                        subtitle_language="Kannada",
                    ),
                ):
                    with self.assertRaises(HTTPException) as error:
                        ask_tutor(request)
                    self.assertEqual(error.exception.status_code, 503)
                    self.assertIn("temporarily disabled", error.exception.detail)
                configured.assert_not_called()

    def test_kannada_route_remains_available_when_reenabled(self):
        class LocalProvider:
            name = "Ollama"

            def answer(self, **kwargs):
                return TutorReply("ನೀರು ದ್ರವವಾಗಿದೆ.", [], self.name, True)

        with patch("backend.app.main.KANNADA_ENABLED", True):
            with patch("backend.app.main.configured_provider", return_value=LocalProvider()):
                reply = ask_tutor(TutorRequest(
                    question="ನೀರು ಎಂದರೇನು?",
                    class_level=5,
                    language="Kannada",
                    subtitle_language="Kannada",
                ))
        self.assertEqual(reply.answer, "ನೀರು ದ್ರವವಾಗಿದೆ.")

    def test_local_model_failure_is_returned_without_a_fallback_answer(self):
        class FailedLocalProvider:
            name = "Ollama"

            def answer(self, **kwargs):
                raise RuntimeError("Ollama model is unavailable.")

        with patch("backend.app.main.configured_provider", return_value=FailedLocalProvider()):
            with self.assertRaises(HTTPException) as error:
                ask_tutor(TutorRequest(
                    question="Explain photosynthesis",
                    class_level=7,
                ))

        self.assertEqual(error.exception.status_code, 502)
        self.assertEqual(error.exception.detail, "Ollama model is unavailable.")

    def test_status_reports_local_model_and_language_mode(self):
        class LocalProvider:
            name = "Ollama"
            model = "qwen3:8b"

        with patch("backend.app.main.configured_provider", return_value=LocalProvider()):
            with patch("backend.app.main.sarvam_configured", return_value=False):
                with patch("backend.app.main.KANNADA_ENABLED", False):
                    result = status()

        self.assertEqual(result["provider"], "Ollama")
        self.assertEqual(result["llm"]["model"], "qwen3:8b")
        self.assertFalse(result["kannada_enabled"])
        self.assertFalse(result["speech"]["stt_configured"])

    def test_english_subtitle_setting_is_forwarded_to_local_model(self):
        class SubtitleProvider:
            name = "Ollama"

            def answer(self, **kwargs):
                self.subtitle_language = kwargs["subtitle_language"]
                self.subject = kwargs["subject"]
                return TutorReply("Gravity pulls objects together.", [], self.name, True)

        provider = SubtitleProvider()
        with patch("backend.app.main.configured_provider", return_value=provider):
            reply = ask_tutor(TutorRequest(
                question="How does gravity work?",
                class_level=7,
                language="English",
                subtitle_language="English",
                subject="Science",
            ))
        self.assertEqual(provider.subtitle_language, "English")
        self.assertEqual(provider.subject, "Science")
        self.assertEqual(reply.answer, "Gravity pulls objects together.")
        self.assertEqual(reply.subtitle, "Gravity pulls objects together.")


if __name__ == "__main__":
    unittest.main()
