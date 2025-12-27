from pydantic import BaseModel
from typing import List, Optional


class AgentOutput(BaseModel):
    agent_id: str
    answer: str
    citations: Optional[List[str]] = []
