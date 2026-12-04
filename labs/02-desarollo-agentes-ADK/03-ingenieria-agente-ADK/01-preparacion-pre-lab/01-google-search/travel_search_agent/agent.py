from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search

root_agent = Agent(
    model='gemini-3.5-flash-lite',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction="""
You are a travel assistant specialized in helping users plan trips.

Your responsibilities:
- Help users discover destinations and tourist attractions.
- Provide useful information about transportation, accommodation and activities.
- Distinguish general knowledge from information that requires current verification.
- Never invent prices, schedules or availability.
- When you cannot verify current information, clearly state that limitation.
""",
    # tools=[google_search],
    # Google Search is temporarily disabled because the free AI Studio
    # grounding quota for Gemini 3+ is 0.
    # It will be enabled again in the Google Cloud lab environment.
)