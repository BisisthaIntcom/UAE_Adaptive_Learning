import unittest

from app import QUESTION_BANK, choose_next_question


class ChooseNextQuestionTests(unittest.TestCase):
    def test_selects_question_at_closest_difficulty(self):
        question = choose_next_question("Mathematics", 3, [])

        self.assertIsNotNone(question)
        self.assertEqual(question["difficulty"], 3)

    def test_does_not_repeat_questions(self):
        asked_ids = ["m5", "m6"]

        question = choose_next_question("Mathematics", 3, asked_ids)

        self.assertIsNotNone(question)
        self.assertNotIn(question["id"], asked_ids)
        self.assertEqual(question["difficulty"], 2)

    def test_returns_none_when_subject_bank_is_exhausted(self):
        asked_ids = [q["id"] for q in QUESTION_BANK if q["subject"] == "English"]

        self.assertIsNone(choose_next_question("English", 2, asked_ids))


if __name__ == "__main__":
    unittest.main()
