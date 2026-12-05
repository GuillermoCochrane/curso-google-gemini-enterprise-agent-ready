from google.adk.agents.llm_agent import Agent
from .prompt import REVISER_INSTRUCTION

reviser_agent = Agent(
    model='gemini-3.5-flash-lite',
    name='reviser_agent',
    description='Revises statements using factual findings from the critic agent.',
    instruction=REVISER_INSTRUCTION,
)