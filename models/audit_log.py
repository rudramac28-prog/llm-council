from pydantic import BaseModel
from typing import List, Dict
from datetime import datetime


class AuditLogEntry(BaseModel):
    timestamp: datetime
    question: str
    safety_result: Dict
    agent_outputs: List[Dict]
    judge_scores: List[Dict]
    decision: Dict
