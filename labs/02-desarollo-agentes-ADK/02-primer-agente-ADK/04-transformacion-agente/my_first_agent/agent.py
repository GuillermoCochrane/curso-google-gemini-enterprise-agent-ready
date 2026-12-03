from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-3.5-flash-lite',
    name="math_tutor_agent",  # More specific internal name
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
