from google.adk.agents import Agent, SequentialAgent
from sub_agent.critic.agent import critic_agent
from sub_agent.reviser.agent import reviser_agent


auditor_pipeline = SequentialAgent(
    name="auditor_pipeline",
    description="Audits and revises statements in sequence.",
    sub_agents=[
        critic_agent,
        reviser_agent,
    ],
)

root_agent = Agent(
    model="gemini-3.5-flash-lite",
    name="llm_auditor",
    description="Coordinates the factual auditing and revision process.",
    instruction="""
    You are an auditor coordinator.

    Delegate the user's request to auditor_pipeline.
    Return the final revised statement produced by the pipeline.
    """,
    sub_agents=[auditor_pipeline],
)