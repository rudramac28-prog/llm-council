import google.generativeai as genai
from agents.prompts import AGENT_PROMPTS
from models.agent_output import AgentOutput
from config import MODEL_NAME


def run_generator_agent(agent_id: str, question: str) -> AgentOutput:
    system_prompt = AGENT_PROMPTS[agent_id]

    model = genai.GenerativeModel(
        model_name=MODEL_NAME,
        system_instruction=system_prompt
    )

    response = model.generate_content(question)

    answer_text = response.text.strip()

    return AgentOutput(
        agent_id=agent_id,
        answer=answer_text,
        citations=[]
    )
