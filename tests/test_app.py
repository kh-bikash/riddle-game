import unittest

from app import RIDDLES, app


class RiddleRoutesTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_riddle_does_not_reveal_answer(self):
        response = self.client.get("/get_riddle")
        self.assertEqual(response.status_code, 200)
        self.assertIn("id", response.json)
        self.assertIn("question", response.json)
        self.assertNotIn("answer", response.json)

    def test_answer_is_checked_against_server_riddle(self):
        riddle_id = 0
        wrong = self.client.post(
            "/check_answer",
            json={"riddle_id": riddle_id, "answer": "wrong", "correct_answer": "wrong"},
        )
        self.assertFalse(wrong.json["correct"])
        correct = self.client.post(
            "/check_answer",
            json={"riddle_id": riddle_id, "answer": RIDDLES[riddle_id]["answer"]},
        )
        self.assertTrue(correct.json["correct"])

    def test_bad_riddle_id_is_rejected(self):
        response = self.client.post("/check_answer", json={"riddle_id": 999, "answer": "a"})
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
