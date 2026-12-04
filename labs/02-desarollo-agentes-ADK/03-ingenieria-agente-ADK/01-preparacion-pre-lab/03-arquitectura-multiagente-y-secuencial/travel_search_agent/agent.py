
from google.adk.agents import Agent
from pydantic import BaseModel, Field
from typing import Literal


# ==========================================
# 1. Esquemas de salida
# ==========================================

class CountryOutput(BaseModel):
  agent: Literal["country_agent"] = "country_agent"
  country: str = Field(description="Nombre del país")
  capital: str = Field(description="Capital del país")


class GeographyOutput(BaseModel):
  agent: Literal["geography_agent"] = "geography_agent"
  country: str = Field(description="Nombre del país")
  population: int = Field(description="Población aproximada")
  area_km2: int = Field(description="Superficie en kilómetros cuadrados")


# ==========================================
# 2. Subagente: país y capital
# ==========================================

country_agent = Agent(
  name="country_agent",
  model="gemini-3.5-flash-lite",
  description="Proporciona información sobre países y sus capitales.",
  instruction="""
  Identifica el país solicitado y proporciona su capital.

  Devuelve únicamente los datos solicitados mediante
  el esquema de salida configurado.
  """,
  output_schema=CountryOutput
)


# ==========================================
# 3. Subagente: población y superficie
# ==========================================

geography_agent = Agent(
  name="geography_agent",
  model="gemini-3.5-flash-lite",
  description="Proporciona población y superficie territorial de países.",
  instruction="""
  Identifica el país solicitado.

  Proporciona su población aproximada y superficie
  territorial en kilómetros cuadrados.

  Devuelve únicamente los datos solicitados mediante
  el esquema de salida configurado.
  """,
  output_schema=GeographyOutput
)


# ==========================================
# 4. Agente principal: orquestador
# ==========================================

root_agent = Agent(
  name="geo_assistant",
  model="gemini-3.5-flash-lite",
  description="Asistente de información geográfica que coordina subagentes.",
  instruction="""
Eres un asistente de información geográfica.

Tienes dos subagentes disponibles:

- country_agent: proporciona país y capital.
- geography_agent: proporciona población y superficie.

Cuando el usuario solicite información completa de un país,
debes consultar a ambos subagentes.

Cuando solicite únicamente capital, utiliza country_agent.

Cuando solicite únicamente población o superficie,
utiliza geography_agent.

Para consultas generales, responde directamente.
""",
  sub_agents=[
    country_agent,
    geography_agent
  ]
)
