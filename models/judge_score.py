from pydantic import BaseModel
from typing import Dict


class JudgeScore(BaseModel):
    judge_id: str
    scores: Dict[str, int]  # e.g. {"accuracy": 4, "clarity": 5}
    preferred_agent: str
    justification: str
