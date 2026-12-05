from google.adk.agents.llm_agent import Agent
from .prompt import CRITIC_INSTRUCTION

critic_agent = Agent(
    model='gemini-3.5-flash-lite',
    name='critic_agent',
    description='Analyzes statements and identifies factual errors.',
    instruction=CRITIC_INSTRUCTION,
    output_key="temp:critic_findings",
)