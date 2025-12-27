from collections import Counter
from models.decision import DecisionObject


def build_decision(
    question: str,
    agent_outputs: list,
    judge_scores: list
) -> DecisionObject:
    # 1. Determine winning agent (majority vote)
    preferred_agents = [j.preferred_agent for j in judge_scores]
    winner, votes = Counter(preferred_agents).most_common(1)[0]

    # 2. Confidence calculation
    confidence = votes / len(judge_scores)

    # 3. Get final answer
    winning_answer = next(
        a.answer for a in agent_outputs if a.agent_id == winner
    )

    # 4. Risks (simple, explicit)
    risks = [
        "Answer may be incomplete for highly specialized use cases",
        "Model-generated explanations may omit recent developments"
    ]

    # 5. Citations (if any agent provides them)
    citations = next(
        (a.citations for a in agent_outputs if a.agent_id == winner),
        []
    )

    # 6. Judge summaries
    judge_summary = {
        j.judge_id: j.justification for j in judge_scores
    }

    return DecisionObject(
        question=question,
        selected_agent=winner,
        final_answer=winning_answer,
        confidence=confidence,
        risks=risks,
        citations=citations,
        judge_summary=judge_summary
    )
