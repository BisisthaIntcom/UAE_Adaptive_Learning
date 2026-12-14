# Namaa — UAE Adaptive Learning Prototype

A Streamlit prototype for student readiness checks, teacher question review, and a multilingual AI tutor interface.

## What is included

- Student flow for curriculum, grade, subject, and preferred language selection
- A short multiple-choice assessment that adjusts question difficulty based on answers
- A practice snapshot with topic-level feedback
- Teacher-authored questions tagged to a selected board, grade, and learning outcome
- Teacher preview/review of the question bank and CSV export for classroom practice
- Optional multilingual chatbot with configurable models through an OpenAI-compatible API

## Important prototype limits

- Sample questions are demonstrations, not official or board-validated curriculum material.
- Only grades 6–8 are currently available; the question bank is small and limited to Mathematics, Science, and English.
- Assessment results are not standardized scores, diagnoses, or exam predictions.
- Teacher-authored questions and review status are kept in Streamlit session state; they are not saved to a school database.
- The tutor requires an API key and a compatible model provider. Do not commit credentials.

## Run locally (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py --server.port 8501
```

Run the adaptive-selection checks with:

```powershell
python -m unittest discover -s tests
```

## Optional live AI tutor

Set these environment variables before starting Streamlit:

```powershell
$env:AI_API_KEY = "your-provider-key"
$env:AI_MODELS = "model-name-one,model-name-two"
# Optional for OpenAI-compatible providers:
$env:AI_BASE_URL = "https://your-provider.example/v1"
streamlit run app.py --server.port 8501
```

The model selector uses the names in `AI_MODELS`. Keep the key private and use a provider endpoint you trust. Requests include the learner's selected board, grade, subject, preferred reply language, and recent chat messages; do not enter personal student information.

## Next steps before a pilot

1. Select one UAE-relevant curriculum and confirm exact learning outcomes with teachers.
2. Replace demonstration questions with original, reviewed items mapped to outcomes and difficulty.
3. Add authentication, persistent storage, consent and retention controls before collecting student data.
4. Evaluate Arabic and other language responses with educators and fluent speakers.
5. Test the adaptive algorithm against a larger, calibrated item bank.

## Open-source references reviewed

- [Sven-Bo/streamlit-quiztube](https://github.com/Sven-Bo/streamlit-quiztube) — a Streamlit quiz-generation project centered on YouTube material.
- [th30d4y/OpenLearnX](https://github.com/th30d4y/OpenLearnX) — an open-source learning and assessment platform whose repository describes adaptive learning features.

Based on their public READMEs, QuizTube describes video-caption quiz generation, while OpenLearnX describes a broad adaptive learning platform. Those READMEs do not describe the same UAE board/grade/learning-outcome-tagged, teacher-authored workflow included in this prototype. This is a comparison of documented features, not a claim that the projects lack other capabilities. These are references for product patterns, not dependencies or copied code.
