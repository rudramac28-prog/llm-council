import gradio as gr

from safety.gate import safety_gate
from agents.generator import run_generator_agent
from judges.judge import run_judge
from council.decision_builder import build_decision
from audit.logger import write_audit_log


def run_llm_council(question: str):
    if not question.strip():
        return "❌ Please enter a question.", "", "", ""

    # 1. Safety gate
    safety = safety_gate(question)
    if not safety["allowed"]:
        return (
            "❌ Question rejected by safety gate",
            safety["reason"],
            "",
            ""
        )

    # 2. Agents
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
        "safety": safety,
        "agents": [a.model_dump() for a in agents],
        "judges": [j.model_dump() for j in judges],
        "decision": decision.model_dump()
    })

    return (
        decision.final_answer,
        f"{decision.confidence:.2f}",
        "\n".join(decision.risks),
        "\n\n".join(
            f"{k}: {v}" for k, v in decision.judge_summary.items()
        )
    )


with gr.Blocks(title="LLM Council Demo") as demo:
    gr.Markdown("""
    # 🧠 LLM Council Demo

    This tool demonstrates a **minimal LLM Council**:
    - 3 independent LLM agents generate answers
    - 2 judges evaluate them using a rubric
    - A final decision is selected with confidence & risks
    - Safety gating and audit logging are enforced

    ---
    """)

    question_input = gr.Textbox(
        label="Enter your question",
        placeholder="e.g. What is an LLM?",
        lines=3
    )

    submit_btn = gr.Button("Run LLM Council")

    with gr.Tab("✅ Final Answer"):
        answer_output = gr.Textbox(label="Final Answer", lines=15)

    with gr.Tab("📊 Confidence"):
        confidence_output = gr.Textbox(label="Confidence Score")

    with gr.Tab("⚠️ Risks"):
        risks_output = gr.Textbox(label="Identified Risks")

    with gr.Tab("⚖️ Judge Reasoning"):
        judge_output = gr.Textbox(label="Judge Summaries", lines=10)

    submit_btn.click(
        fn=run_llm_council,
        inputs=question_input,
        outputs=[
            answer_output,
            confidence_output,
            risks_output,
            judge_output
        ]
    )

demo.launch()
