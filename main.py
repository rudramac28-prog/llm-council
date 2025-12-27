from fastapi import FastAPI
from safety.gate import safety_gate
from agents.generator import run_generator_agent
from judges.judge import run_judge
from council.decision_builder import build_decision
from audit.logger import write_audit_log

app = FastAPI(title="Minimal LLM Council")


@app.get("/")
def health_check():
    return {"status": "ok"}


@app.post("/evaluate")
def evaluate(payload: dict):
    question = payload.get("question")

    if not question:
        return {"error": "Question is required"}

    # 1. Safety gate
    safety_result = safety_gate(question)
    if not safety_result["allowed"]:
        write_audit_log({
            "question": question,
            "safety": safety_result
        })
        return {
            "status": "rejected",
            "safety": safety_result
        }

    # 2. Generator agents
    agents = [
        run_generator_agent("agent_a", question),
        run_generator_agent("agent_b", question),
        run_generator_agent("agent_c", question)
    ]

    # 3. Judges
    judges = [
        run_judge("judge_1", question, agents),
        run_judge("judge_2", question, agents)
    ]

    # 4. Decision
    decision = build_decision(question, agents, judges)

    # 5. Audit log
    write_audit_log({
        "question": question,
        "safety": safety_result,
        "agents": [a.model_dump() for a in agents],
        "judges": [j.model_dump() for j in judges],
        "decision": decision.model_dump()
    })

    return decision.model_dump()
