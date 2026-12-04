
from google.adk.agents import Agent, SequentialAgent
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
    description="Responde exclusivamente consultas sobre la capital de un país. No proporciona datos de población, superficie ni idioma.",
    instruction="""
    Identifica el país solicitado y proporciona su capital.

    Devuelve únicamente los datos solicitados mediante
    el esquema de salida configurado.
    """,
    output_schema=CountryOutput,
    output_key="temp:country_info",
    disallow_transfer_to_parent=False,
    disallow_transfer_to_peers=True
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

    Si está disponible, utiliza la información obtenida
    por el agente anterior:

    {temp:country_info?}

    Si no está disponible, identifica el país directamente
    a partir de la consulta actual.

    Proporciona la población aproximada y superficie territorial
    del país en kilómetros cuadrados.

    Devuelve únicamente los datos solicitados mediante
    el esquema de salida configurado.
    """,
    output_schema=GeographyOutput,
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True
)


# ==========================================
# 4. Pipeline secuencial
# ==========================================

# geo_pipeline = SequentialAgent(
#     name="geo_pipeline",
#     description="Obtiene información geográfica mediante dos agentes secuenciales.",
#     sub_agents=[
#         country_agent,
#         geography_agent
#     ]
# )


# ==========================================
# 5. Agente raíz
# ==========================================

# root_agent = geo_pipeline

root_agent = Agent(
    name="geo_assistant",
    model="gemini-3.5-flash-lite",
    description="Asistente de información geográfica que coordina subagentes.",
    instruction="""
    Analiza la consulta actual e identifica qué información solicita el usuario.

    - Si solicita la capital de un país, utiliza country_agent.
    - Si solicita población o superficie territorial, utiliza geography_agent.
    - Si solicita el idioma oficial u otro dato que no cubren los subagentes,
    responde directamente si puedes hacerlo con confianza.

    No utilices resultados almacenados de turnos anteriores
    para responder preguntas sobre otros países o datos diferentes.

    No consideres completa una respuesta que solo cubre
    una parte de la información solicitada.
    """,
    sub_agents=[country_agent, geography_agent]
)