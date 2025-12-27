import google.generativeai as genai
from judges.rubric import RUBRIC
from models.judge_score import JudgeScore
from config import MODEL_NAME
import json
import re

def run_judge(judge_id: str, question: str, agent_outputs: list) -> JudgeScore:
    rubric_text = "\n".join(
        [f"- {k}: {v}" for k, v in RUBRIC.items()]
    )

    answers_text = "\n\n".join(
        [f"{a.agent_id}:\n{a.answer}" for a in agent_outputs]
    )

    system_prompt = (
        f"You are {judge_id}, an impartial evaluator.\n"
        "You MUST NOT generate a new answer.\n"
        "Your task is ONLY to evaluate the answers provided.\n\n"
        "Rubric:\n"
        f"{rubric_text}\n\n"
        "Return your evaluation strictly in JSON with keys:\n"
        "- scores (object with rubric keys, values 1-5)\n"
        "- preferred_agent (string)\n"
        "- justification (string)\n"
    )

    model = genai.GenerativeModel(
        model_name=MODEL_NAME,
        system_instruction=system_prompt
    )

    response = model.generate_content(
        f"Question:\n{question}\n\nAnswers:\n{answers_text}"
    )

    raw_text = response.text.strip()

    clean_text = re.sub(r"```json|```", "", raw_text).strip()

    try:
        judge_json = json.loads(clean_text)
    except json.JSONDecodeError as e:
        raise ValueError(
            f"Judge output is not valid JSON.\nRaw output:\n{raw_text}"
        ) from e

    return JudgeScore(
        judge_id=judge_id,
        scores=judge_json["scores"],
        preferred_agent=judge_json["preferred_agent"],
        justification=judge_json["justification"]
    )
