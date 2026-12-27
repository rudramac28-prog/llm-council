# LLM Council

Ask one question, get three independent answers, and let two judges pick the best one. Every step is written to a log you can read back later.

It is a small, readable example of using several LLM calls together, with a safety check, scoring and an audit trail.

## How it works

```mermaid
flowchart TD
    Q[Question] --> S{Safety check}
    S -- blocked --> R[Rejected]
    S -- allowed --> A[Agent A: short and factual]
    S -- allowed --> B[Agent B: step by step]
    S -- allowed --> C[Agent C: risks and edge cases]
    A --> J[Two judges score each answer]
    B --> J
    C --> J
    J --> D[Decision]
    D --> L[Audit log]
```

1. **Safety check.** A keyword list blocks harmful questions before any model is called, and labels medical, legal and financial ones as sensitive.
2. **Three agents.** The same model answers three times with different instructions. No agent sees another's answer.
3. **Two judges.** Each scores the answers from 1 to 5 on accuracy, completeness, clarity and safety, then names a favourite. Judges never write an answer of their own.
4. **Decision.** The answer with the most votes wins. The result includes confidence and each judge's reasoning.
5. **Audit log.** The question, answers, scores and decision are added to `audit_logs/council_audit.jsonl`.

The council recommends an answer, and a person decides whether to accept it. That is on purpose: automatic approval would give false confidence on unclear or high-risk questions.

## Run it

You need Python and a [Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/rudramac28-prog/llm-council.git
cd llm-council
python -m venv venv
venv\Scripts\activate        # on Mac or Linux: source venv/bin/activate
pip install -r requirements.txt
```

Create a file called `.env` with your key:

```
GEMINI_API_KEY=your-key-here
```

Then start the demo page:

```bash
python frontend.py
```

Or start the API and open http://127.0.0.1:8000/docs to try it:

```bash
uvicorn main:app --reload
```

```bash
curl -X POST http://127.0.0.1:8000/evaluate \
  -H "Content-Type: application/json" \
  -d '{"question": "What is an LLM?"}'
```

## Where things are

| Folder | What it does |
| --- | --- |
| `safety/` | Checks the question first |
| `agents/` | The three agents and their instructions |
| `judges/` | The rubric and the two judges |
| `council/` | Counts votes and builds the decision |
| `audit/` | Writes the log |
| `main.py` | The API (FastAPI) |
| `frontend.py` | The demo page (Gradio) |

## Known limits

- With two judges, confidence is either 100% (they agree) or 50% (they split).
- The risks shown with each answer are a fixed list, not worked out from the answer.
- The safety check matches keywords, so it can miss harmful questions and block harmless ones.
- The agents run one after another, so each question takes five model calls in a row.
- The demo page does not log questions that the safety check rejects. The API does.
