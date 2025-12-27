from pydantic import BaseModel
from typing import List, Dict


class DecisionObject(BaseModel):
    question: str
    selected_agent: str
    final_answer: str
    confidence: float
    risks: List[str]
    citations: List[str]
    judge_summary: Dict[str, str]
