"""Test complete end-to-end curriculum learning flow for Class 7 English."""
import unittest
from unittest.mock import patch
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.providers import TutorReply


class Class7CurriculumFlowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_class7_english_complete_learning_flow(self):
        # 1. Fetch Class 7 English curriculum
        res = self.client.get("/api/curriculum?class_level=7&medium=English")
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertTrue(data["verified"])
        self.assertEqual(data["class_level"], 7)
        self.assertEqual(data["medium"], "English")

        # 2. Select Science Part 1 textbook
        science_p1 = next(
            (b for b in data["textbooks"] if b["subject"] == "Science" and b["part"] == 1),
            None,
        )
        self.assertIsNotNone(science_p1)
        self.assertEqual(science_p1["listing_status"], "official_listing_verified")
        self.assertEqual(science_p1["chapter_contents_status"], "verified")
        self.assertEqual(science_p1["import_status"], "pending_authorization")
        self.assertEqual(science_p1["authorization_status"], "not_verified")
        self.assertTrue(science_p1["chapters_available"])
        self.assertEqual(len(science_p1["chapters"]), 9)

        # 3. Select Chapter 1: Nutrition in Plants
        ch1 = science_p1["chapters"][0]
        self.assertEqual(ch1["title"], "1. Nutrition in Plants")
        self.assertTrue(ch1["topics_available"])
        self.assertGreaterEqual(len(ch1["topics"]), 4)

        # 4. Select Topic 2: Photosynthesis
        topic2 = next((t for t in ch1["topics"] if "Photosynthesis" in t["title"]), None)
        self.assertIsNotNone(topic2)
        self.assertTrue(topic2["verified"])

        # 5. Ask the AI Tutor for this topic
        prompt = (
            f"[Supplementary Explanation · Verified Syllabus Topic] "
            f"Teach me the topic \"{topic2['title']}\" from chapter \"{ch1['title']}\" "
            f"in {science_p1['title']} (Class 7 Science). "
            f"Explain it step by step with whiteboard visual illustrations."
        )

        mock_reply = TutorReply(
            answer="Photosynthesis is the process by which green plants synthesize nutrients using chlorophyll, sunlight, carbon dioxide, and water.",
            visual_steps=[
                {"title": "1. Solar Energy Trapping", "description": "Chlorophyll in leaves absorbs sunlight photons.", "visual": "circle"},
                {"title": "2. Water & CO2 Intake", "description": "Roots absorb water and stomata absorb carbon dioxide.", "visual": "arrow"},
                {"title": "3. Glucose Production", "description": "Light transforms inputs into glucose and releases oxygen.", "visual": "flow"},
            ],
            provider="Ollama (qwen3:8b)",
            is_ai=True,
            chalk_lesson={"title": "Photosynthesis", "segments": []},
        )

        with patch("backend.app.main.configured_provider") as mock_prov:
            mock_instance = unittest.mock.MagicMock()
            mock_instance.answer.return_value = mock_reply
            mock_prov.return_value = mock_instance

            tutor_res = self.client.post("/api/tutor", json={
                "question": prompt,
                "class_level": 7,
                "subject": "Science",
                "language": "English",
                "subtitle_language": "None",
                "preferred_name": "Student",
                "history": [],
            })
        self.assertEqual(tutor_res.status_code, 200)
        tutor_reply = tutor_res.json()

        # 6. Verify answer and visual steps
        self.assertTrue(isinstance(tutor_reply["answer"], str))
        self.assertGreater(len(tutor_reply["answer"]), 40)
        self.assertTrue(isinstance(tutor_reply["visual_steps"], list))
        self.assertGreaterEqual(len(tutor_reply["visual_steps"]), 2)
        for step in tutor_reply["visual_steps"]:
            self.assertIn("title", step)
            self.assertIn("description", step)
            self.assertIn("visual", step)

    def test_curriculum_coverage_endpoint(self):
        res = self.client.get("/api/curriculum/coverage")
        self.assertEqual(res.status_code, 200)
        coverage = res.json()
        self.assertEqual(coverage["total_official_textbooks"], 100)
        self.assertEqual(coverage["listing_verified_count"], 100)
        self.assertGreaterEqual(coverage["chapter_contents_verified_count"], 20)
        self.assertIn("Class 7 (English)", coverage["classes"])
        self.assertIn("Class 7 (Kannada)", coverage["classes"])
        self.assertIn("Class 5 (English)", coverage["classes"])
        self.assertIn("Class 5 (Kannada)", coverage["classes"])


if __name__ == "__main__":
    unittest.main()
