import base64
import json
import os
import unittest
from unittest.mock import patch

import httpx

from backend.app.speech import SpeechProviderError, synthesize_speech, transcribe_audio


class SarvamSpeechTests(unittest.IsolatedAsyncioTestCase):
    @patch.dict(os.environ, {"SARVAM_API_KEY": "test-sarvam-key"}, clear=True)
    async def test_kannada_transcription_uses_saaras_v4_codemix(self):
        requests = []

        def respond(request):
            requests.append(request)
            return httpx.Response(
                200,
                json={"transcript": "ನೀರಿನ water cycle ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ?", "language_code": "kn-IN"},
            )

        result = await transcribe_audio(
            b"recorded audio",
            "question.webm",
            "audio/webm",
            "Kannada",
            httpx.MockTransport(respond),
        )

        self.assertEqual(result["transcript"], "ನೀರಿನ water cycle ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ?")
        request = requests[0]
        self.assertEqual(request.headers["api-subscription-key"], "test-sarvam-key")
        self.assertIn(b'name="model"\r\n\r\nsaaras:v4', request.content)
        self.assertIn(b'name="language_code"\r\n\r\nkn-IN', request.content)
        self.assertIn(b'name="mode"\r\n\r\ncodemix', request.content)
        self.assertIn(b'name="file"; filename="question.webm"', request.content)

    @patch.dict(os.environ, {"SARVAM_API_KEY": "test-sarvam-key"}, clear=True)
    async def test_english_transcription_uses_english_mode(self):
        requests = []

        def respond(_request):
            requests.append(_request)
            return httpx.Response(
                200, json={"transcript": "Explain gravity", "language_code": "en-IN"}
            )

        result = await transcribe_audio(
            b"recorded audio",
            "question.webm",
            "audio/webm",
            "English",
            httpx.MockTransport(respond),
        )
        self.assertEqual(result["transcript"], "Explain gravity")
        self.assertIn(b'name="language_code"\r\n\r\nen-IN', requests[0].content)
        self.assertIn(b'name="mode"\r\n\r\ntranscribe', requests[0].content)

    @patch.dict(os.environ, {"SARVAM_API_KEY": "test-sarvam-key"}, clear=True)
    async def test_kannada_tts_uses_bulbul_v4_flash_and_female_voice(self):
        audio_bytes = b"RIFF-test-wav"
        request_payload = {}

        def respond(request):
            request_payload.update(json.loads(request.content))
            return httpx.Response(200, json={"audios": [base64.b64encode(audio_bytes).decode()]})

        audio = await synthesize_speech(
            "ನಮಸ್ಕಾರ, ಗುರುತ್ವಾಕರ್ಷಣೆ ಬಗ್ಗೆ ಕಲಿಯೋಣ.",
            "Kannada",
            httpx.MockTransport(respond),
        )

        self.assertEqual(audio, audio_bytes)
        self.assertEqual(request_payload["model"], "bulbul:v4-flash")
        self.assertEqual(request_payload["language_code"], "kn-IN")
        self.assertEqual(request_payload["speaker"], "chaitra_kn_narration")

    @patch.dict(os.environ, {"SARVAM_API_KEY": "test-sarvam-key"}, clear=True)
    async def test_english_tts_uses_english_language_and_voice(self):
        request_payload = {}

        def respond(request):
            request_payload.update(json.loads(request.content))
            return httpx.Response(
                200, json={"audios": [base64.b64encode(b"RIFF-test").decode()]}
            )

        await synthesize_speech(
            "Let's learn how gravity works.",
            "English",
            httpx.MockTransport(respond),
        )
        self.assertEqual(request_payload["language_code"], "en-IN")
        self.assertEqual(request_payload["speaker"], "simran_en_narration")

    @patch.dict(os.environ, {"SARVAM_API_KEY": "test-sarvam-key"}, clear=True)
    async def test_rate_limits_and_timeouts_are_reported(self):
        async def rate_limited(_request):
            return httpx.Response(429)

        with self.assertRaisesRegex(SpeechProviderError, "rate-limited"):
            await synthesize_speech(
                "Hello",
                "English",
                httpx.MockTransport(rate_limited),
            )

        async def timeout(_request):
            raise httpx.ReadTimeout("upstream timeout")

        with self.assertRaisesRegex(SpeechProviderError, "too long"):
            await transcribe_audio(
                b"audio",
                "question.webm",
                "audio/webm",
                "Kannada",
                httpx.MockTransport(timeout),
            )

    @patch.dict(os.environ, {}, clear=True)
    async def test_missing_key_fails_clearly(self):
        with self.assertRaisesRegex(SpeechProviderError, "SARVAM_API_KEY"):
            await synthesize_speech("Hello", "English", httpx.MockTransport(lambda _r: None))


if __name__ == "__main__":
    unittest.main()
