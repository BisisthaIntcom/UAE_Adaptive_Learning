import os
import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


def build_teacher_form(confirmed: bool) -> AppTest:
    app = AppTest.from_file(str(APP_PATH)).run()
    app.radio[0].set_value("Teacher review").run()

    text_inputs = {
        "Topic": "Fractions",
        "Learning outcome": "Compare simple fractions",
        "Option A": "1/2",
        "Option B": "1/4",
        "Option C": "Equal",
        "Option D": "Not enough information",
    }
    for widget in app.text_input:
        if widget.label in text_inputs:
            widget.set_value(text_inputs[widget.label])
    for widget in app.text_area:
        if widget.label == "Question":
            widget.set_value("Which is greater, 1/2 or 1/4?")
        elif widget.label == "Answer explanation":
            widget.set_value("One half is greater than one quarter.")
    app.checkbox[0].set_value(confirmed)
    return app


class TeacherQuestionFormTests(unittest.TestCase):
    def submit(self, app: AppTest) -> AppTest:
        button = next(
            widget
            for widget in app.button
            if widget.label == "Add question to my review bank"
        )
        return button.click().run()

    def test_saves_question_with_teacher_review_confirmation(self):
        app = self.submit(build_teacher_form(confirmed=True))

        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.session_state["teacher_custom_questions"]), 1)
        saved = app.session_state["teacher_custom_questions"][0]
        self.assertEqual(saved["learning_outcome"], "Compare simple fractions")
        self.assertEqual(saved["answer"], "1/2")

    def test_requires_teacher_review_confirmation(self):
        app = self.submit(build_teacher_form(confirmed=False))

        self.assertEqual(len(app.session_state["teacher_custom_questions"]), 0)
        self.assertTrue(
            any("Confirm that you checked" in item.value for item in app.error)
        )

    def test_selecting_question_offers_csv_export(self):
        app = AppTest.from_file(str(APP_PATH)).run()
        app.radio[0].set_value("Teacher review").run()
        practice_set = next(
            widget for widget in app.checkbox if widget.label == "Include in practice set"
        )
        practice_set.set_value(True)
        app.run()

        self.assertIn("m1", app.session_state["teacher_selected_ids"])
        self.assertEqual(
            app.download_button[0].label,
            "Download selected questions (CSV)",
        )

    def test_tutor_shows_language_choice_without_provider_credentials(self):
        with patch.dict(
            os.environ,
            {"AI_API_KEY": "", "AI_MODELS": "", "AI_BASE_URL": ""},
        ):
            app = AppTest.from_file(str(APP_PATH)).run()
            app.radio[0].set_value("Multilingual tutor").run()

        self.assertEqual(len(app.exception), 0)
        self.assertTrue(any(widget.label == "Reply in" for widget in app.selectbox))
        self.assertTrue(
            any("live tutor needs an AI provider key" in item.value for item in app.info)
        )


if __name__ == "__main__":
    unittest.main()
