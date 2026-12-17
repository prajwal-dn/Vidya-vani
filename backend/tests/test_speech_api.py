import unittest
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from backend.app.main import app
from backend.app.speech import SpeechProviderError


class SpeechApiRouteTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    @patch("backend.app.main.KANNADA_ENABLED", True)
    @patch(
        "backend.app.main.transcribe_audio",
        new_callable=AsyncMock,
        return_value={"transcript": "ನೀರಿನ water cycle ಏನು?", "language_code": "kn-IN"},
    )
    def test_microphone_audio_can_use_kannada_after_reenablement(self, transcribe):
        response = self.client.post(
            "/api/speech/transcribe",
            files={"audio": ("question.webm", b"audio bytes", "audio/webm")},
            data={"language": "Kannada"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("water cycle", response.json()["transcript"])
        self.assertEqual(transcribe.await_args.args[3], "Kannada")

    @patch("backend.app.main.KANNADA_ENABLED", False)
    @patch("backend.app.main.transcribe_audio", new_callable=AsyncMock)
    def test_kannada_recognition_is_blocked_without_calling_speech_provider(self, transcribe):
        response = self.client.post(
            "/api/speech/transcribe",
            files={"audio": ("question.webm", b"audio bytes", "audio/webm")},
            data={"language": "Kannada"},
        )

        self.assertEqual(response.status_code, 503)
        self.assertIn("temporarily disabled", response.json()["detail"])
        transcribe.assert_not_awaited()

    @patch("backend.app.main.KANNADA_ENABLED", True)
    @patch("backend.app.main.synthesize_speech", new_callable=AsyncMock, return_value=b"RIFF-audio")
    def test_tts_returns_wav_audio_for_kannada_after_reenablement(self, synthesize):
        response = self.client.post(
            "/api/speech/synthesize",
            json={"text": "ಗುರುತ್ವಾಕರ್ಷಣೆ ಎಂದರೇನು?", "language": "Kannada"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["content-type"], "audio/wav")
        self.assertEqual(response.content, b"RIFF-audio")
        synthesize.assert_awaited_once_with("ಗುರುತ್ವಾಕರ್ಷಣೆ ಎಂದರೇನು?", "Kannada")

    @patch("backend.app.main.KANNADA_ENABLED", False)
    @patch("backend.app.main.synthesize_speech", new_callable=AsyncMock)
    def test_kannada_tts_is_blocked_without_calling_speech_provider(self, synthesize):
        response = self.client.post(
            "/api/speech/synthesize",
            json={"text": "ಗುರುತ್ವಾಕರ್ಷಣೆ ಎಂದರೇನು?", "language": "Kannada"},
        )

        self.assertEqual(response.status_code, 503)
        self.assertIn("temporarily disabled", response.json()["detail"])
        synthesize.assert_not_awaited()

    @patch("backend.app.main.synthesize_speech", new_callable=AsyncMock, return_value=b"RIFF-audio")
    def test_tts_defaults_to_english(self, synthesize):
        response = self.client.post("/api/speech/synthesize", json={"text": "Hello."})

        self.assertEqual(response.status_code, 200)
        synthesize.assert_awaited_once_with("Hello.", "English")

    @patch(
        "backend.app.main.transcribe_audio",
        new_callable=AsyncMock,
        side_effect=SpeechProviderError(429, "Sarvam is rate-limited. Please wait a moment and retry."),
    )
    def test_provider_rate_limit_is_returned_to_the_client(self, _transcribe):
        response = self.client.post(
            "/api/speech/transcribe",
            files={"audio": ("question.webm", b"audio bytes", "audio/webm")},
            data={"language": "English"},
        )

        self.assertEqual(response.status_code, 429)
        self.assertIn("rate-limited", response.json()["detail"])

    def test_unsupported_recording_type_is_rejected(self):
        response = self.client.post(
            "/api/speech/transcribe",
            files={"audio": ("question.txt", b"not audio", "text/plain")},
            data={"language": "English"},
        )
        self.assertEqual(response.status_code, 415)


if __name__ == "__main__":
    unittest.main()
