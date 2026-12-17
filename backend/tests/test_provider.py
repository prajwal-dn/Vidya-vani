import json
import os
import unittest
from io import BytesIO
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from backend.app.providers import OllamaProvider, configured_provider


def _chalk_lesson(answer="A clear explanation."):
    return {
        "title": "Key idea",
        "reply": answer,
        "segments": [{
            "newBoard": True,
            "boardTitle": "Key idea",
            "narration": "First, note the main idea. Then, look at the example.",
            "elements": [
                {
                    "type": "text",
                    "id": "idea",
                    "cue": "main idea",
                    "x": 100,
                    "y": 120,
                    "text": "Main idea",
                    "size": "md",
                    "color": "blue",
                },
                {
                    "type": "text",
                    "id": "example",
                    "cue": "First",
                    "x": 100,
                    "y": 180,
                    "text": "Example",
                    "size": "md",
                    "color": "ink",
                },
            ],
        }],
    }


def _visual_steps():
    return [
        {"title": "First", "description": "Notice the main idea.", "visual": "text"},
        {"title": "Then", "description": "Look at the example.", "visual": "flow"},
    ]


class OllamaProviderTests(unittest.TestCase):
    @patch.dict(os.environ, {
        "OLLAMA_MODEL": "qwen3:8b",
        "OLLAMA_BASE_URL": "http://localhost:11434",
    }, clear=True)
    def test_configured_provider_is_local_ollama(self):
        provider = configured_provider()
        self.assertIsInstance(provider, OllamaProvider)
        self.assertEqual(provider.model, "qwen3:8b")
        self.assertEqual(provider.base_url, "http://localhost:11434")

    @patch("backend.app.providers.urlopen")
    def test_native_chat_preserves_history_and_chalk_schema(self, urlopen):
        lesson = {
            "title": "Multiplication",
            "reply": "25 times 14 is 350.",
            "segments": [{
                "newBoard": True,
                "boardTitle": "Split 14",
                "narration": "Split fourteen into ten and four. Then multiply each part by 25.",
                "elements": [{
                    "type": "text",
                    "id": "split-fourteen",
                    "cue": "ten and four",
                    "x": 100,
                    "y": 120,
                    "text": "14 = 10 + 4",
                    "size": "md",
                    "color": "blue",
                }, {
                    "type": "text",
                    "id": "first-product",
                    "cue": "Split fourteen",
                    "x": 100,
                    "y": 180,
                    "text": "25 x 10 = 250",
                    "size": "md",
                    "color": "ink",
                }],
            }],
        }
        content = json.dumps({
            "answer": "Split fourteen into ten and four, then add the products.",
            "subtitle": "",
            "visual_steps": _visual_steps(),
            "chalk_lesson": lesson,
        })
        urlopen.return_value.__enter__.return_value = BytesIO(
            json.dumps({"message": {"content": content}, "done": True}).encode("utf-8")
        )
        provider = OllamaProvider("http://localhost:11434", "qwen3:8b")

        reply = provider.answer(
            "Solve 25 times 14.", 7, "English", "Ananya",
            [{"role": "user", "content": "What is multiplication?"},
             {"role": "assistant", "content": "Repeated addition."}],
            "English", "Mathematics",
        )

        request = urlopen.call_args.args[0]
        payload = json.loads(request.data.decode("utf-8"))
        prompt = payload["messages"][0]["content"]
        self.assertEqual(request.full_url, "http://localhost:11434/api/chat")
        self.assertIsNone(request.get_header("Authorization"))
        self.assertEqual(payload["model"], "qwen3:8b")
        self.assertFalse(payload["stream"])
        self.assertFalse(payload["think"])
        self.assertEqual(payload["format"]["type"], "object")
        self.assertNotIn("chalk_lesson", payload["format"]["required"])
        self.assertEqual(payload["options"]["num_predict"], 512)
        self.assertEqual(payload["options"]["num_ctx"], 2048)
        self.assertIn("application builds the whiteboard", prompt)
        self.assertNotIn("Kannada", prompt)
        self.assertNotIn("faithful translation", prompt)
        self.assertEqual(payload["messages"][-3]["content"], "What is multiplication?")
        self.assertEqual(payload["messages"][-2]["content"], "Repeated addition.")
        self.assertEqual(reply.provider, "Ollama")
        self.assertEqual(reply.chalk_lesson["segments"][0]["elements"][0]["id"], "split-fourteen")
        self.assertEqual(
            reply.chalk_lesson["segments"][0]["elements"][1]["cue"],
            "Then multiply each part by 25.",
        )

    @patch("backend.app.providers.urlopen")
    def test_ollama_can_generate_a_requested_subtitle_for_later_reenablement(self, urlopen):
        content = json.dumps({
            "answer": "Gravity pulls objects together.",
            "subtitle": "ಗುರುತ್ವಾಕರ್ಷಣೆ ವಸ್ತುಗಳನ್ನು ಒಟ್ಟಿಗೆ ಎಳೆಯುತ್ತದೆ.",
            "visual_steps": _visual_steps(),
            "chalk_lesson": _chalk_lesson("Gravity pulls objects together."),
        })
        urlopen.return_value.__enter__.return_value = BytesIO(
            json.dumps({"message": {"content": content}}).encode("utf-8")
        )
        provider = OllamaProvider("http://localhost:11434", "qwen3:8b")

        reply = provider.answer(
            "How does gravity work?", 7, "English", "Student", [], "Kannada"
        )

        prompt = json.loads(urlopen.call_args.args[0].data.decode("utf-8"))["messages"][0]["content"]
        self.assertIn("faithful translation in Kannada", prompt)
        self.assertEqual(reply.subtitle, "ಗುರುತ್ವಾಕರ್ಷಣೆ ವಸ್ತುಗಳನ್ನು ಒಟ್ಟಿಗೆ ಎಳೆಯುತ್ತದೆ.")

    @patch("backend.app.providers.urlopen")
    def test_compact_json_response_builds_chalk_lesson_without_nested_model_json(self, urlopen):
        content = json.dumps({
            "answer": "Fractions show equal parts of a whole.",
            "subtitle": "",
            "visual_steps": [
                {"title": "One whole", "description": "Start with one complete shape.", "visual": "circle"},
                {"title": "Equal parts", "description": "Divide it into equal pieces.", "visual": "flow"},
            ],
        })
        urlopen.return_value.__enter__.return_value = BytesIO(
            json.dumps({"message": {"content": content}, "done": True}).encode("utf-8")
        )
        reply = OllamaProvider("http://localhost:11434", "qwen2.5-coder:3b").answer(
            "What is a fraction?", 5, "English", "Student", [], subject="Mathematics"
        )
        self.assertIn("Fractions show", reply.answer)
        self.assertEqual(len(reply.chalk_lesson["segments"][0]["elements"]), 3)
        self.assertEqual(reply.chalk_lesson["segments"][0]["elements"][0]["text"].splitlines()[0], "One whole")

    @patch("backend.app.providers.urlopen")
    def test_reports_output_token_truncation_clearly(self, urlopen):
        urlopen.return_value.__enter__.return_value = BytesIO(
            json.dumps({"message": {"content": ""}, "done": True, "done_reason": "length"}).encode("utf-8")
        )
        with self.assertRaisesRegex(RuntimeError, "output token limit"):
            OllamaProvider("http://localhost:11434", "qwen2.5-coder:3b").answer(
                "Explain fractions.", 5, "English", "Student", []
            )

    @patch("backend.app.providers.urlopen")
    def test_reports_missing_model_without_fallback(self, urlopen):
        urlopen.side_effect = HTTPError(
            "http://localhost:11434/api/chat",
            404,
            "Not Found",
            {},
            BytesIO(b'{"error":"model not found, try pulling it first"}'),
        )
        provider = OllamaProvider("http://localhost:11434", "qwen3:8b")
        with self.assertRaisesRegex(RuntimeError, "ollama pull qwen3:8b"):
            provider.answer("Explain gravity.", 7, "English", "Student", [])

    @patch("backend.app.providers.urlopen")
    def test_reports_service_unavailable_and_timeout(self, urlopen):
        provider = OllamaProvider("http://localhost:11434", "qwen3:8b")
        urlopen.side_effect = URLError(ConnectionRefusedError())
        with self.assertRaisesRegex(RuntimeError, "Start Ollama"):
            provider.answer("Explain gravity.", 7, "English", "Student", [])

        urlopen.side_effect = TimeoutError()
        with self.assertRaisesRegex(RuntimeError, "too long to respond"):
            provider.answer("Explain gravity.", 7, "English", "Student", [])

    @patch("backend.app.providers.urlopen")
    def test_rejects_malformed_response_and_text_only_photo_questions(self, urlopen):
        provider = OllamaProvider("http://localhost:11434", "qwen3:8b")
        urlopen.return_value.__enter__.return_value = BytesIO(
            json.dumps({"message": {"content": "not-json"}}).encode("utf-8")
        )
        with self.assertRaisesRegex(RuntimeError, "invalid JSON"):
            provider.answer("Explain gravity.", 7, "English", "Student", [])

        urlopen.reset_mock()
        with self.assertRaisesRegex(RuntimeError, "text-only"):
            provider.answer(
                "Explain this photo.", 7, "English", "Student", [],
                images=[{"media_type": "image/jpeg", "data": "aGVsbG8="}],
            )
        urlopen.assert_not_called()

    @patch("backend.app.providers.urlopen")
    def test_uses_pdf_text_and_warns_that_page_images_were_skipped(self, urlopen):
        content = json.dumps({
            "answer": "The page explains how plants use light.",
            "subtitle": "",
            "visual_steps": _visual_steps(),
            "chalk_lesson": _chalk_lesson("Plants use light to make food."),
        })
        urlopen.return_value.__enter__.return_value = BytesIO(
            json.dumps({"message": {"content": content}}).encode("utf-8")
        )
        provider = OllamaProvider("http://localhost:11434", "qwen3:8b")

        reply = provider.answer(
            "Explain this page.", 7, "English", "Student", [],
            source_text="[plants.pdf, page 1]\nPlants use light to make food.",
            images=[{"media_type": "image/jpeg", "data": "aGVsbG8="}],
            sources=[{"title": "plants.pdf", "pages": [1]}],
        )

        payload = json.loads(urlopen.call_args.args[0].data.decode("utf-8"))
        self.assertIn("Plants use light", payload["messages"][-1]["content"])
        self.assertNotIn("image_url", json.dumps(payload["messages"]))
        self.assertIn("not analyzed", reply.configuration_message)
        self.assertEqual(reply.sources[0]["title"], "plants.pdf")

    @patch("backend.app.providers.urlopen")
    def test_discards_invalid_chalk_color_without_losing_answer(self, urlopen):
        content = json.dumps({
            "answer": "25 times 14 equals 350.",
            "subtitle": "",
            "visual_steps": [{
                "title": "Calculation",
                "description": "Multiply 25 by 14.",
                "visual": "text",
            }, {
                "title": "Result",
                "description": "The answer is 350.",
                "visual": "flow",
            }],
            "chalk_lesson": {
                "title": "Multiplication",
                "reply": "25 times 14 equals 350.",
                "segments": [{
                    "narration": "Multiply 25 by 10. Then multiply 25 by 4.",
                    "elements": [{
                        "type": "text",
                        "id": "calculation",
                        "cue": "Multiply 25",
                        "x": 100,
                        "y": 120,
                        "text": "25 x 14 = 350",
                        "color": ["invalid"],
                    }, {
                        "type": "text",
                        "id": "result",
                        "cue": "by 14",
                        "x": 100,
                        "y": 180,
                        "text": "350",
                    }],
                }],
            },
        })
        urlopen.return_value.__enter__.return_value = BytesIO(
            json.dumps({"message": {"content": content}}).encode("utf-8")
        )
        provider = OllamaProvider("http://localhost:11434", "qwen2.5-coder:3b")

        reply = provider.answer("Solve 25 times 14.", 7, "English", "Student", [])

        self.assertEqual(reply.answer, "25 times 14 equals 350.")
        element = reply.chalk_lesson["segments"][0]["elements"][0]
        self.assertNotIn("color", element)

    @patch("backend.app.providers.urlopen")
    def test_builds_safe_chalk_board_from_valid_steps_when_model_chalk_is_invalid(self, urlopen):
        content = json.dumps({
            "answer": "Gravity pulls objects together.",
            "subtitle": "",
            "visual_steps": _visual_steps(),
            "chalk_lesson": {
                "title": "Gravity",
                "reply": "Gravity pulls objects together.",
                "segments": [{
                    "newBoard": True,
                    "boardTitle": "Gravity",
                    "narration": "Gravity pulls objects together. Objects with more mass attract more strongly.",
                    "elements": [{
                        "type": "text",
                        "id": "gravity",
                        "cue": "gravity is",
                        "y": 120,
                        "text": "Gravity",
                    }, {
                        "type": "text",
                        "id": "objects",
                        "cue": "objects together",
                        "x": 100,
                        "y": 180,
                        "text": "Objects attract",
                    }],
                }],
            },
        })
        urlopen.return_value.__enter__.return_value = BytesIO(
            json.dumps({"message": {"content": content}}).encode("utf-8")
        )

        reply = OllamaProvider("http://localhost:11434", "qwen3:8b").answer(
            "How does gravity work?", 7, "English", "Student", []
        )
        self.assertEqual(reply.answer, "Gravity pulls objects together.")
        self.assertEqual(len(reply.chalk_lesson["segments"][0]["elements"]), 3)
        self.assertIn("Step 1", reply.chalk_lesson["segments"][0]["narration"])

    @patch("backend.app.providers.urlopen")
    def test_diagram_generator_creates_subject_specific_illustrations(self, urlopen):
        provider = OllamaProvider("http://localhost:11434", "qwen3:8b")
        steps = [
            {"title": "Absorption", "description": "Sunlight energizes leaves.", "visual": "text"},
            {"title": "Synthesis", "description": "Glucose is produced.", "visual": "flow"},
        ]
        
        # Science: Photosynthesis
        urlopen.return_value.__enter__.return_value = BytesIO(json.dumps({
            "message": {"content": json.dumps({
                "answer": "Photosynthesis turns sunlight into food.",
                "subtitle": "",
                "visual_steps": steps,
            })},
        }).encode("utf-8"))
        reply_science = provider.answer("Explain photosynthesis in plants", 7, "English", "Student", [], subject="Science")
        types_science = {el["type"] for el in reply_science.chalk_lesson["segments"][0]["elements"]}
        self.assertIn("icon", types_science)
        self.assertIn("curve", types_science)
        self.assertIn("note", types_science)

        # Mathematics: Geometry
        urlopen.return_value.__enter__.return_value = BytesIO(json.dumps({
            "message": {"content": json.dumps({
                "answer": "A right triangle has perpendicular base and height.",
                "subtitle": "",
                "visual_steps": steps,
            })},
        }).encode("utf-8"))
        reply_math = provider.answer("What is the area of a right triangle?", 7, "English", "Student", [], subject="Mathematics")
        types_math = {el["type"] for el in reply_math.chalk_lesson["segments"][0]["elements"]}
        self.assertIn("path", types_math)
        self.assertIn("line", types_math)
        self.assertIn("note", types_math)

        # Social Science: Civics / Government
        urlopen.return_value.__enter__.return_value = BytesIO(json.dumps({
            "message": {"content": json.dumps({
                "answer": "The Indian constitution establishes three branches of government.",
                "subtitle": "",
                "visual_steps": steps,
            })},
        }).encode("utf-8"))
        reply_civics = provider.answer("Explain the structure of Indian government", 7, "English", "Student", [], subject="Social Science")
        types_civics = {el["type"] for el in reply_civics.chalk_lesson["segments"][0]["elements"]}
        self.assertIn("rect", types_civics)
        self.assertIn("arrow", types_civics)
        self.assertIn("note", types_civics)

        # English: Syntax / Sentence Structure
        urlopen.return_value.__enter__.return_value = BytesIO(json.dumps({
            "message": {"content": json.dumps({
                "answer": "An English sentence follows Subject Verb Object order.",
                "subtitle": "",
                "visual_steps": steps,
            })},
        }).encode("utf-8"))
        reply_english = provider.answer("Explain subject verb object sentence structure", 7, "English", "Student", [], subject="English")
        types_english = {el["type"] for el in reply_english.chalk_lesson["segments"][0]["elements"]}
        self.assertIn("rect", types_english)
        self.assertIn("arrow", types_english)
        self.assertIn("note", types_english)


if __name__ == "__main__":
    unittest.main()
