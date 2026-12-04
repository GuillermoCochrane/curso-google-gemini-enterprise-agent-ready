from google.adk.agents.llm_agent import Agent
from pydantic import BaseModel, Field

class CapitalOutput(BaseModel):
    country: str = Field(description="The country")
    capital: str = Field(description="The capital of the country")

root_agent = Agent(
  model='gemini-3.5-flash-lite',
  name="capital_extractor",
  description="Returns country capital information in a structured schema", 
  instruction="""
  You are a Capital Information Agent.
  Given a country, respond ONLY with a JSON object containing the capital.
  Format: {
            "capital": "capital_name",
            "country": "country_name"
          }
  """,
  output_schema=CapitalOutput,
)