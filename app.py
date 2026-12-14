import os
import random
from typing import Dict, List, Optional

import streamlit as st


st.set_page_config(
    page_title="Namaa | UAE Learning",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)


QUESTION_BANK = [
    {
        "id": "m1",
        "subject": "Mathematics",
        "topic": "Fractions",
        "difficulty": 1,
        "question": "Which fraction is equivalent to 1/2?",
        "options": ["2/3", "3/6", "4/6", "1/3"],
        "answer": "3/6",
        "explanation": "Multiply the numerator and denominator of 1/2 by 3: 1/2 = 3/6.",
    },
    {
        "id": "m2",
        "subject": "Mathematics",
        "topic": "Area",
        "difficulty": 1,
        "question": "A rectangle is 6 cm long and 4 cm wide. What is its area?",
        "options": ["10 cm²", "20 cm²", "24 cm²", "28 cm²"],
        "answer": "24 cm²",
        "explanation": "Area of a rectangle = length × width, so 6 × 4 = 24 cm².",
    },
    {
        "id": "m3",
        "subject": "Mathematics",
        "topic": "Fractions",
        "difficulty": 2,
        "question": "What is 3/4 of 20?",
        "options": ["12", "15", "16", "18"],
        "answer": "15",
        "explanation": "Divide 20 by 4 to get 5, then multiply by 3: 5 × 3 = 15.",
    },
    {
        "id": "m4",
        "subject": "Mathematics",
        "topic": "Algebra",
        "difficulty": 2,
        "question": "Solve: 3x + 5 = 20.",
        "options": ["x = 3", "x = 5", "x = 8", "x = 15"],
        "answer": "x = 5",
        "explanation": "Subtract 5 from both sides to get 3x = 15, then divide by 3.",
    },
    {
        "id": "m5",
        "subject": "Mathematics",
        "topic": "Percentages",
        "difficulty": 3,
        "question": "A book costs AED 80. It is discounted by 15%. What is the sale price?",
        "options": ["AED 12", "AED 65", "AED 68", "AED 72"],
        "answer": "AED 68",
        "explanation": "15% of 80 is 12. Subtract the discount: 80 − 12 = AED 68.",
    },
    {
        "id": "m6",
        "subject": "Mathematics",
        "topic": "Ratio",
        "difficulty": 3,
        "question": "The ratio of red to blue counters is 2:3. There are 25 counters altogether. How many are blue?",
        "options": ["10", "12", "15", "18"],
        "answer": "15",
        "explanation": "There are 5 equal parts. Each part is 25 ÷ 5 = 5, so blue counters = 3 × 5 = 15.",
    },
    {
        "id": "s1",
        "subject": "Science",
        "topic": "Materials",
        "difficulty": 1,
        "question": "What happens to liquid water when it freezes?",
        "options": ["It becomes a gas", "It becomes a solid", "It disappears", "It becomes hotter"],
        "answer": "It becomes a solid",
        "explanation": "When water loses enough heat, it freezes and changes from a liquid to solid ice.",
    },
    {
        "id": "s2",
        "subject": "Science",
        "topic": "Plants",
        "difficulty": 1,
        "question": "Which part of most plants absorbs water from the soil?",
        "options": ["Flower", "Leaf", "Root", "Fruit"],
        "answer": "Root",
        "explanation": "Roots take in water and minerals from the soil and help anchor the plant.",
    },
    {
        "id": "s3",
        "subject": "Science",
        "topic": "Forces",
        "difficulty": 2,
        "question": "What is the standard unit of force?",
        "options": ["Joule", "Newton", "Watt", "Metre"],
        "answer": "Newton",
        "explanation": "Force is measured in newtons, named after the scientist Isaac Newton.",
    },
    {
        "id": "s4",
        "subject": "Science",
        "topic": "Electricity",
        "difficulty": 2,
        "question": "What is needed for a simple circuit to light a bulb?",
        "options": [
            "A complete conducting path",
            "A plastic wire",
            "An open switch only",
            "A second bulb with no battery",
        ],
        "answer": "A complete conducting path",
        "explanation": "Electric current can flow when the circuit forms a complete conducting path.",
    },
    {
        "id": "s5",
        "subject": "Science",
        "topic": "Forces",
        "difficulty": 3,
        "question": "A 2 kg object accelerates at 3 m/s². What is the net force on it?",
        "options": ["1.5 N", "5 N", "6 N", "9 N"],
        "answer": "6 N",
        "explanation": "Newton's second law is force = mass × acceleration, so 2 × 3 = 6 N.",
    },
    {
        "id": "s6",
        "subject": "Science",
        "topic": "Ecosystems",
        "difficulty": 3,
        "question": "In a food chain, what is the main role of a producer?",
        "options": [
            "To make food using an energy source",
            "To hunt every consumer",
            "To break rocks into soil",
            "To remove all oxygen",
        ],
        "answer": "To make food using an energy source",
        "explanation": "Producers, such as plants, make their own food, usually using sunlight.",
    },
    {
        "id": "e1",
        "subject": "English",
        "topic": "Grammar",
        "difficulty": 1,
        "question": "Choose the correct word: “They ___ ready for the lesson.”",
        "options": ["is", "am", "are", "be"],
        "answer": "are",
        "explanation": "“They” is a plural subject, so it takes the verb “are.”",
    },
    {
        "id": "e2",
        "subject": "English",
        "topic": "Vocabulary",
        "difficulty": 1,
        "question": "Which word is closest in meaning to “rapid”?",
        "options": ["Slow", "Quick", "Quiet", "Careful"],
        "answer": "Quick",
        "explanation": "“Rapid” means happening or moving quickly.",
    },
    {
        "id": "e3",
        "subject": "English",
        "topic": "Grammar",
        "difficulty": 2,
        "question": "Which sentence uses the past tense correctly?",
        "options": [
            "She walk to school yesterday.",
            "She walked to school yesterday.",
            "She walking to school yesterday.",
            "She walks to school yesterday.",
        ],
        "answer": "She walked to school yesterday.",
        "explanation": "The word “yesterday” signals the past; the past-tense form is “walked.”",
    },
    {
        "id": "e4",
        "subject": "English",
        "topic": "Punctuation",
        "difficulty": 2,
        "question": "Which punctuation mark should end a direct question?",
        "options": ["Full stop (.)", "Comma (,)", "Question mark (?)", "Colon (:)"],
        "answer": "Question mark (?)",
        "explanation": "A direct question ends with a question mark.",
    },
    {
        "id": "e5",
        "subject": "English",
        "topic": "Grammar",
        "difficulty": 3,
        "question": "Choose the correct sentence.",
        "options": [
            "Neither of the answers are correct.",
            "Neither of the answers is correct.",
            "Neither answers is correct.",
            "Neither of answers are correct.",
        ],
        "answer": "Neither of the answers is correct.",
        "explanation": "“Neither” is treated as singular here, so it takes “is.”",
    },
    {
        "id": "e6",
        "subject": "English",
        "topic": "Vocabulary",
        "difficulty": 3,
        "question": "In “Although it was raining, we continued the match,” what does “although” signal?",
        "options": ["A contrast", "A time sequence", "A cause", "A definition"],
        "answer": "A contrast",
        "explanation": "“Although” introduces a contrast between the rain and continuing the match.",
    },
]

BOARDS = [
    "British Curriculum",
    "CBSE",
    "IB",
    "US Curriculum",
    "UAE Ministry of Education",
]
GRADES = ["Grade 6", "Grade 7", "Grade 8"]
SUBJECTS = ["Mathematics", "Science", "English"]
LANGUAGES = ["English", "Arabic", "Hindi", "Urdu", "Malayalam", "Tamil", "Tagalog"]
DIFFICULTY_LABELS = {1: "Foundation", 2: "Developing", 3: "Stretch"}


def init_state() -> None:
    defaults = {
        "page": "Student assessment",
        "active_assessment": False,
        "assessment_complete": False,
        "attempts": [],
        "asked_ids": [],
        "ability_level": 1,
        "current_question_id": None,
        "assessment_config": {},
        "teacher_reviewed_ids": set(),
        "teacher_selected_ids": set(),
        "teacher_custom_questions": [],
        "tutor_messages": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def get_questions(subject: str) -> List[Dict]:
    return [item for item in QUESTION_BANK if item["subject"] == subject]


def get_all_questions() -> List[Dict]:
    return QUESTION_BANK + st.session_state.teacher_custom_questions


def choose_next_question(subject: str, difficulty: int, asked_ids: List[str]) -> Optional[Dict]:
    remaining = [q for q in get_questions(subject) if q["id"] not in asked_ids]
    if not remaining:
        return None
    nearest_distance = min(abs(q["difficulty"] - difficulty) for q in remaining)
    candidates = [q for q in remaining if abs(q["difficulty"] - difficulty) == nearest_distance]
    return random.choice(candidates)


def start_assessment(board: str, grade: str, subject: str, language: str) -> None:
    st.session_state.active_assessment = True
    st.session_state.assessment_complete = False
    st.session_state.pop("last_feedback", None)
    st.session_state.attempts = []
    st.session_state.asked_ids = []
    st.session_state.ability_level = 1
    st.session_state.assessment_config = {
        "board": board,
        "grade": grade,
        "subject": subject,
        "language": language,
    }
    question = choose_next_question(subject, 1, [])
    st.session_state.current_question_id = question["id"] if question else None


def finish_attempt(question: Dict, selected_answer: str) -> None:
    is_correct = selected_answer == question["answer"]
    st.session_state.attempts.append(
        {
            "question_id": question["id"],
            "topic": question["topic"],
            "difficulty": question["difficulty"],
            "selected_answer": selected_answer,
            "is_correct": is_correct,
        }
    )
    st.session_state.asked_ids.append(question["id"])
    if is_correct:
        st.session_state.ability_level = min(3, st.session_state.ability_level + 1)
    else:
        st.session_state.ability_level = max(1, st.session_state.ability_level - 1)


def render_sidebar() -> None:
    st.sidebar.markdown("# 🌱 Namaa")
    st.sidebar.caption("Learning that grows with you")
    st.sidebar.markdown("---")
    st.session_state.page = st.sidebar.radio(
        "Workspace",
        ["Student assessment", "Teacher review", "Multilingual tutor"],
        index=["Student assessment", "Teacher review", "Multilingual tutor"].index(
            st.session_state.page
        ),
    )
    st.sidebar.markdown("---")
    st.sidebar.caption("Prototype for exploration. Not an official exam or curriculum endorsement.")


def render_student_page() -> None:
    st.title("Your learning check-in")
    st.write("A short, adaptive practice session to help you see what you know and what to work on next.")
    st.info(
        "This prototype uses a small set of sample questions. They have not been validated against "
        "any listed board's official curriculum; results are for practice only."
    )

    if not st.session_state.active_assessment:
        with st.form("assessment_setup"):
            col1, col2 = st.columns(2)
            with col1:
                board = st.selectbox("Curriculum / board", BOARDS)
                grade = st.selectbox("Grade", GRADES)
            with col2:
                subject = st.selectbox("Subject", SUBJECTS)
                language = st.selectbox("Preferred tutor language", LANGUAGES)
            submitted = st.form_submit_button("Start readiness check", type="primary")
        if submitted:
            start_assessment(board, grade, subject, language)
            st.rerun()
        return

    if st.session_state.assessment_complete:
        render_results()
        return

    config = st.session_state.assessment_config
    feedback = st.session_state.get("last_feedback")
    if feedback:
        if feedback["correct"]:
            st.success("That's right!")
        else:
            st.warning(f'Not quite. The answer is **{feedback["answer"]}**.')
        st.write(feedback["explanation"])
        if st.button("Next question", type="primary"):
            st.session_state.pop("last_feedback", None)
            next_question = choose_next_question(
                config["subject"],
                st.session_state.ability_level,
                st.session_state.asked_ids,
            )
            if next_question is None or len(st.session_state.attempts) >= 6:
                st.session_state.assessment_complete = True
            else:
                st.session_state.current_question_id = next_question["id"]
            st.rerun()
        return

    question = next(
        (q for q in QUESTION_BANK if q["id"] == st.session_state.current_question_id),
        None,
    )
    if question is None:
        st.session_state.assessment_complete = True
        st.rerun()
        return

    progress = len(st.session_state.attempts) / len(get_questions(config["subject"]))
    st.progress(progress, text=f"Question {len(st.session_state.attempts) + 1} of 6")
    st.caption(
        f'{config["board"]} · {config["grade"]} · {config["subject"]} · '
        f'{DIFFICULTY_LABELS[question["difficulty"]]}'
    )
    st.subheader(question["question"])

    with st.form(f"answer_{question['id']}"):
        answer = st.radio("Choose one answer", question["options"], index=None)
        submitted = st.form_submit_button("Check answer", type="primary")
    if submitted:
        if answer is None:
            st.warning("Choose an answer before continuing.")
        else:
            finish_attempt(question, answer)
            st.session_state.last_feedback = {
                "correct": answer == question["answer"],
                "answer": question["answer"],
                "explanation": question["explanation"],
            }
            st.rerun()


def render_results() -> None:
    attempts = st.session_state.attempts
    total = len(attempts)
    correct = sum(1 for attempt in attempts if attempt["is_correct"])
    score = round((correct / total) * 100) if total else 0
    config = st.session_state.assessment_config

    st.title("Your practice snapshot")
    st.caption(f'{config["subject"]} · {config["grade"]} · {config["board"]}')
    col1, col2, col3 = st.columns(3)
    col1.metric("Questions answered", total)
    col2.metric("Correct", f"{correct} / {total}")
    col3.metric("Practice score", f"{score}%")

    topic_totals: Dict[str, List[int]] = {}
    for attempt in attempts:
        totals = topic_totals.setdefault(attempt["topic"], [0, 0])
        totals[0] += int(attempt["is_correct"])
        totals[1] += 1
    st.subheader("Topic check-in")
    for topic, (topic_correct, topic_total) in topic_totals.items():
        st.write(f"**{topic}** — {topic_correct} of {topic_total} correct")
        st.progress(topic_correct / topic_total)
    st.caption(
        "This is a short practice snapshot, not a standardized score, grade prediction, "
        "or formal diagnosis."
    )
    if st.button("Try another practice check", type="primary"):
        st.session_state.active_assessment = False
        st.session_state.assessment_complete = False
        st.session_state.pop("last_feedback", None)
        st.rerun()


def render_teacher_page() -> None:
    st.title("Teacher question review")
    st.write("Write curriculum-specific questions, review the sample bank, and export a classroom practice set.")
    st.warning(
        "The sample questions are for demonstration only. Teacher review here is stored only "
        "for this browser session; it does not certify curriculum alignment."
    )

    st.subheader("Add a teacher-authored question")
    st.caption("Tag your original question to the board, grade, and learning outcome you teach.")
    with st.form("teacher_question_form"):
        col1, col2 = st.columns(2)
        with col1:
            custom_board = st.selectbox("Board", BOARDS, key="custom_board")
            custom_grade = st.selectbox("Grade", GRADES, key="custom_grade")
            custom_subject = st.selectbox("Subject", SUBJECTS, key="custom_subject")
        with col2:
            custom_topic = st.text_input("Topic")
            custom_outcome = st.text_input("Learning outcome")
            custom_difficulty = st.selectbox(
                "Difficulty",
                options=[1, 2, 3],
                format_func=lambda level: DIFFICULTY_LABELS[level],
            )
        custom_prompt = st.text_area("Question")
        option_cols = st.columns(2)
        with option_cols[0]:
            option_a = st.text_input("Option A")
            option_c = st.text_input("Option C")
        with option_cols[1]:
            option_b = st.text_input("Option B")
            option_d = st.text_input("Option D")
        custom_options = [option_a.strip(), option_b.strip(), option_c.strip(), option_d.strip()]
        correct_option = st.selectbox(
            "Correct option",
            options=[0, 1, 2, 3],
            format_func=lambda index: f"{chr(65 + index)}: {custom_options[index] or '(enter option text)'}",
        )
        custom_explanation = st.text_area("Answer explanation")
        confirmed_review = st.checkbox(
            "I have checked the answer and explanation for the selected board and grade."
        )
        save_custom = st.form_submit_button("Add question to my review bank", type="primary")

    if save_custom:
        required_values = [
            custom_topic.strip(),
            custom_outcome.strip(),
            custom_prompt.strip(),
            custom_explanation.strip(),
        ] + custom_options
        if not all(required_values):
            st.error("Complete the topic, learning outcome, question, four options, and explanation.")
        elif len(set(custom_options)) != 4:
            st.error("Each answer option must be different.")
        elif not confirmed_review:
            st.error("Confirm that you checked the answer and explanation before adding the question.")
        else:
            custom_id = f"teacher-{len(st.session_state.teacher_custom_questions) + 1}"
            custom_question = {
                "id": custom_id,
                "subject": custom_subject,
                "topic": custom_topic.strip(),
                "learning_outcome": custom_outcome.strip(),
                "board": custom_board,
                "grade": custom_grade,
                "difficulty": custom_difficulty,
                "question": custom_prompt.strip(),
                "options": custom_options,
                "answer": custom_options[correct_option],
                "explanation": custom_explanation.strip(),
            }
            st.session_state.teacher_custom_questions.append(custom_question)
            st.session_state.teacher_reviewed_ids.add(custom_id)
            st.success("Question added to this session's teacher review bank.")
            st.rerun()

    st.subheader("Question bank")
    subject = st.selectbox("Filter by subject", ["All subjects"] + SUBJECTS, key="teacher_subject")
    questions = [
        q for q in get_all_questions() if subject == "All subjects" or q["subject"] == subject
    ]

    for q in questions:
        reviewed = q["id"] in st.session_state.teacher_reviewed_ids
        selected = q["id"] in st.session_state.teacher_selected_ids
        with st.expander(
            f'{q["subject"]} · {q["topic"]} · {DIFFICULTY_LABELS[q["difficulty"]]} — {q["question"]}'
        ):
            if "board" in q:
                st.caption(
                    f'{q["board"]} · {q["grade"]} · Learning outcome: {q["learning_outcome"]}'
                )
            st.write("**Choices:** " + " · ".join(q["options"]))
            st.write(f'**Answer:** {q["answer"]}')
            st.write(f'**Explanation:** {q["explanation"]}')
            review_col, select_col = st.columns(2)
            with review_col:
                if st.button(
                    "Mark reviewed" if not reviewed else "Reviewed",
                    key=f"review_{q['id']}",
                    disabled=reviewed,
                ):
                    st.session_state.teacher_reviewed_ids.add(q["id"])
                    st.rerun()
            with select_col:
                if st.checkbox("Include in practice set", value=selected, key=f"select_{q['id']}"):
                    st.session_state.teacher_selected_ids.add(q["id"])
                else:
                    st.session_state.teacher_selected_ids.discard(q["id"])

    chosen = [q for q in get_all_questions() if q["id"] in st.session_state.teacher_selected_ids]
    if chosen:
        st.download_button(
            "Download selected questions (CSV)",
            data="question,subject,board,grade,topic,learning_outcome,difficulty,options,answer,explanation\n"
            + "\n".join(
                ",".join(
                    '"' + str(value).replace('"', '""') + '"'
                    for value in [
                        q["question"],
                        q["subject"],
                        q.get("board", ""),
                        q.get("grade", ""),
                        q["topic"],
                        q.get("learning_outcome", ""),
                        DIFFICULTY_LABELS[q["difficulty"]],
                        " | ".join(q["options"]),
                        q["answer"],
                        q["explanation"],
                    ]
                )
                for q in chosen
            ),
            file_name="namaa_practice_set.csv",
            mime="text/csv",
        )


def render_tutor_page() -> None:
    st.title("Ask your learning tutor")
    st.write("Ask for a hint or a step-by-step explanation in the language you prefer.")

    language = st.selectbox("Reply in", LANGUAGES, key="tutor_language")
    models = [model.strip() for model in os.getenv("AI_MODELS", "").split(",") if model.strip()]
    api_key = os.getenv("AI_API_KEY")
    base_url = os.getenv("AI_BASE_URL") or None
    if not api_key or not models:
        st.info(
            "The live tutor needs an AI provider key and at least one model name. "
            "Set `AI_API_KEY`, `AI_MODELS` (comma-separated), and optionally `AI_BASE_URL` "
            "in your local environment. The app does not return simulated AI answers."
        )
        return

    model = st.selectbox("AI model", models)
    config = st.session_state.assessment_config
    for message in st.session_state.tutor_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("What would you like help understanding?")
    if not prompt:
        return

    st.session_state.tutor_messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        from openai import OpenAI
        from openai import OpenAIError
    except ImportError:
        st.error("The optional AI client is missing. Install the project requirements and try again.")
        return

    system_message = (
        "You are a patient educational tutor for school-age learners. Give age-appropriate, "
        "step-by-step explanations and hints. Do not claim that content is officially aligned "
        "to a curriculum. Do not ask for personal or sensitive information. "
        f"Reply in {language}."
    )
    if config:
        system_message += (
            f' The learner selected {config["grade"]}, {config["subject"]}, '
            f'and {config["board"]}; treat this only as context, not proof of curriculum alignment.'
        )
    messages = [{"role": "system", "content": system_message}]
    messages.extend(st.session_state.tutor_messages[-12:])

    try:
        client = OpenAI(api_key=api_key, base_url=base_url)
        response = client.chat.completions.create(model=model, messages=messages)
    except OpenAIError as error:
        st.error(f"The AI provider request failed: {error}")
        return

    reply = response.choices[0].message.content
    if not reply:
        st.error("The selected model returned an empty response.")
        return
    st.session_state.tutor_messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)


def main() -> None:
    init_state()
    render_sidebar()
    st.markdown(
        """
        <style>
        .stApp { background: #f7f8f6; }
        [data-testid="stSidebar"] { background: #eef4ed; }
        div[data-testid="stMetric"] {
            background: white; border: 1px solid #e4e9e2;
            padding: 1rem; border-radius: 0.8rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    if st.session_state.page == "Student assessment":
        render_student_page()
    elif st.session_state.page == "Teacher review":
        render_teacher_page()
    else:
        render_tutor_page()


if __name__ == "__main__":
    main()
