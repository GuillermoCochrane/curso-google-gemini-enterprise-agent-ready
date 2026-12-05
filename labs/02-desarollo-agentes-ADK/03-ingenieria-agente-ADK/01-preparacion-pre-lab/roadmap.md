# Roadmap de preparación para GSP540

## Objetivo

Preparar los conocimientos y la práctica necesarios para completar el laboratorio de desafío **Ingeniería de agentes de IA con el Kit de desarrollo de agentes (ADK)** (GSP540), antes de iniciar su entorno cronometrado.

La preparación se organiza en cinco etapas. La prioridad es comprender cómo se combinan los componentes de ADK y practicar cada parte en VS Code, sin volver a estudiar desde cero los temas que ya fueron cubiertos.

## 1. Punto de partida

### Ya estudiado

- [x] Crear y configurar `LlmAgent`.
- [x] Instrucciones, modelos y herramientas a nivel general.
- [x] Ejecución con `adk run` y `adk web`.
- [x] `Runner`, `SessionService`, `Session` y estado.
- [x] `output_key` y plantillas `{key}`.
- [x] Pydantic y `output_schema`.
- [x] Configuración de modelos, planners y parámetros.
- [x] Conceptos de herramientas predefinidas de ADK y su incorporación mediante `tools`.
- [x] Fundamentos de grounding y diferencia entre conocimiento del modelo e información externa.
- [x] Criterios para decidir cuándo una consulta requiere información actualizada.
- [x] Jerarquía de agentes mediante `sub_agents`.
- [x] Delegación dinámica desde un agente padre.
- [x] Diferencia entre delegación dinámica y ejecución secuencial.
- [x] Transferencia de control entre agentes.
- [x] Intercambio de resultados mediante el estado y `output_key`.
- [x] Configuración de restricciones de transferencia.
- [x] Inspección de los destinos de transferencia permitidos según las restricciones, utilizando ADK 2.15.1.

### Necesita práctica o ampliación

- [x] Ejecutar agentes desde scripts Python en un proyecto con varios directorios, utilizando `InMemoryRunner`.
- [x] Usar un esquema Pydantic dentro de un agente ejecutable.
- [x] Observar la salida estructurada y comprobar que cumple el esquema.
- [ ] Inspeccionar directamente desde un script Python el contenido completo del estado de sesión (práctica complementaria, no bloqueante). El flujo ya consumió el valor de `output_key` correctamente, aunque todavía no se imprimió el estado completo.
- [x] Consolidar a nivel operativo la diferencia entre delegación del padre, transferencia explícita de un subagente y retorno del control al padre. No se profundizará más en la implementación interna de las restricciones.
- [ ] Configurar la autenticación de Google Cloud para ADK.
- [ ] Integrar y probar Google Search en el entorno de Google Cloud.
- [x] Implementar y probar localmente un flujo de crítica y revisión. La integración específica de GSP540 con Google Search y Agent Platform sigue pendiente.

**Criterio de estudio:** no es necesario volver a estudiar Pydantic, sesiones o configuración de modelos desde cero. El objetivo es aprender a combinar esas piezas para resolver problemas concretos.

## 2. Roadmap por etapas

### Etapa 1 — Herramientas: Google Search

**Estado:**

- [x] Conceptos, configuración y comportamiento básico.
- [ ] Integración funcional y búsqueda real en Google Cloud.

**Objetivo:** conseguir que un agente consulte información externa y utilice los resultados para responder.

**Material principal:** [Google Search Tool para ADK](https://adk.dev/integrations/google-search/).

**Conceptos estudiados:**

- Qué es una herramienta predefinida de ADK.
- Cómo importar `google_search`.
- Cómo incorporarla mediante `tools`.
- Qué significa grounding.
- Cómo distinguir una respuesta basada en una búsqueda real de una respuesta generada con el conocimiento previo del modelo.
- Diferencia entre tener una herramienta disponible, decidir utilizarla y ejecutar su invocación.
- Responsabilidad de `instruction` frente a `tools`.

**Práctica realizada en VS Code:**

Se creó un agente explorador de viajes con `gemini-3.5-flash-lite` y una instrucción especializada para planificar viajes.

Se probaron dos escenarios:

1. Una consulta general sobre un viaje de cinco días a Tokio.
2. Una consulta sobre el precio actual de una habitación de hotel en Shinjuku.

**Resultados observados:**

- El agente pudo generar un itinerario utilizando conocimiento general.
- Reconoció que no tenía acceso a información actualizada y evitó inventar precios.
- La instrucción permitió establecer límites y criterios de comportamiento para el agente.

**Limitación encontrada:**

La integración de `google_search` no pudo probarse en Google AI Studio porque la cuota gratuita de grounding para Gemini 3+ figuraba como `0 / 0` en el proyecto utilizado. Al intentar invocar la herramienta se obtuvo un error `429 RESOURCE_EXHAUSTED`.

Por este motivo, se dejó temporalmente comentada su configuración:

```python
# from google.adk.tools import google_search
# tools=[google_search],
```

Esto no significa que el modelo sea incompatible con la herramienta. La integración queda pendiente de validación en el entorno de Google Cloud utilizado por GSP540.

**Resultado esperado:** un agente que realmente busca y fundamenta sus respuestas.

**Relación con GSP540:** prepara las tareas 2 y 3. La integración real se validará al utilizar Agent Platform y la configuración del laboratorio.

### Etapa 2 — Salidas estructuradas

**Estado:**

- [x] Conceptos de Pydantic y `output_schema` repasados.
- [x] Agente independiente implementado y ejecutado.
- [ ] Práctica complementaria de lectura del estado de sesión mediante `output_key`.

**Objetivo:** construir el agente `geo_validator` y comprender cómo ADK restringe la respuesta de un agente a una estructura definida.

**Material principal:** [Estructuración de datos con ADK](https://adk.dev/agents/llm-agents/#structuring-data-input_schema-output_schema-output_key).

**Conceptos trabajados:**

- Declarar un modelo Pydantic con `BaseModel`.
- Definir campos, tipos y descripciones mediante `Field`.
- Aplicar el modelo mediante `output_schema`.
- Diferenciar una respuesta JSON estructurada de una respuesta en texto libre.
- Entender que Pydantic valida la salida contra el esquema y puede producir un error de validación si los datos no cumplen los tipos o campos esperados.
- Reconocer el papel de `output_key` en el almacenamiento de la respuesta final dentro del estado de sesión. Su inspección desde un script propio queda como práctica complementaria.

**Práctica realizada en VS Code:**

Se creó un agente `capital_extractor` con el esquema `CapitalOutput`, que contiene los campos `country` y `capital`, ambos de tipo `str` y documentados mediante `Field`.

El agente utiliza `output_schema=CapitalOutput` y se ejecutó mediante `adk run`. Se comprobó que devuelve una salida estructurada con ambos campos. También se probó una entrada incompatible con el tipo declarado y se observó el `ValidationError` de Pydantic.

**Commit realizado:**

```text
feat: implementar agente de extracción de capitales con salida estructurada
```

**Resultado esperado:** un agente que reciba un país y devuelva un objeto estructurado con su capital.

**Relación con GSP540:** prepara la parte de salidas estructuradas de la tarea 4. Las restricciones de transferencia que también aparecen en esa tarea se estudiaron después de comprender la jerarquía y la delegación multiagente.

### Etapa 3 — Arquitectura multiagente, delegación y ejecución secuencial

**Estado:**

- [x] Fundamentos conceptuales estudiados.
- [x] Arquitectura jerárquica implementada y ejecutada.
- [x] Delegación dinámica observada.
- [x] Ejecución secuencial implementada y comparada.
- [x] Intercambio de resultados mediante `output_key` practicado.
- [x] Restricciones de transferencia configuradas y destinos permitidos inspeccionados.
- [x] Diferencia operativa entre delegación, transferencia explícita y finalización/retorno comprendida.
- [x] Ejercicio integrador local de crítica y revisión implementado y ejecutado mediante `InMemoryRunner`.
- [ ] Integrar el flujo del laboratorio con Google Search y Agent Platform (Etapas 1 y 4).

**Objetivo:** comprender cómo se organizan y colaboran los agentes, cómo se transfiere el control de ejecución y qué diferencias existen entre delegación dinámica y ejecución secuencial.

**Material principal:**

- [Sequential workflow](https://adk.dev/agents/workflow-agents/sequential-agents/).
- [Jerarquías y coordinación multiagente](https://adk.dev/agents/custom-agents/).
- Curso *Comprende los agentes de Google Cloud*, especialmente las lecciones «Organización de varios agentes con ADK» y «Caso de uso: Habilita acciones de agentes con ADK».

**Orden de estudio realizado:**

1. Qué es un agente padre y qué es un subagente.
2. Cómo se registra la jerarquía mediante `sub_agents`.
3. Qué responsabilidad tiene cada agente y cómo el padre decide cuándo recurrir a un subagente.
4. Cómo funciona la delegación dinámica: el agente padre puede disponer de varios subagentes y elegir a cuál delegar según la tarea.
5. Qué significa transferir el control de la ejecución y en qué se diferencia de devolver o compartir información.
6. Cómo comparten resultados los agentes mediante el estado y `output_key`.
7. Qué diferencia existe entre delegación dinámica y ejecución secuencial.
8. Cómo funciona `SequentialAgent` como patrón de ejecución secuencial determinística.
9. Cómo se aplican las restricciones de transferencia una vez entendida la jerarquía.
10. Cómo ADK calcula los destinos permitidos para cada agente según esas restricciones.

**Aclaración sobre herramientas y subagentes:**

Un agente puede tener herramientas disponibles y decidir cuándo invocarlas. Del mismo modo, un agente padre puede tener subagentes disponibles mediante `sub_agents` y decidir cuándo delegarles una tarea. La analogía se refiere al criterio de invocación: disponer de una capacidad no implica utilizarla siempre.

La diferencia está en la ejecución: una herramienta ejecuta una operación y devuelve un resultado; un subagente es otro agente, con sus propias instrucciones y configuración, al que se puede transferir el control para que realice su proceso.

**Delegación dinámica y jerarquía:**

Se implementó una arquitectura con un agente principal y dos subagentes:

```text
geo_assistant
    ├── country_agent
    │       └── Identifica el país y su capital
    │
    └── geography_agent
            └── Obtiene población y superficie
```

Ambos subagentes tienen sus propios esquemas Pydantic. El agente principal tiene acceso a los dos mediante `sub_agents`.

Se probaron cuatro consultas:

| Consulta | Agente que respondió | Comportamiento |
|---|---|---|
| Capital de Japón | `country_agent` | Delegación al subagente correspondiente. |
| Población y superficie de Japón | `geography_agent` | Delegación al otro subagente. |
| Capital de Alemania | `country_agent` | Nueva delegación al subagente correspondiente. |
| Idioma de Alemania | `geo_assistant` | El padre resuelve directamente la consulta. |

**Resultados observados:**

- `country_agent` devolvió los datos estructurados de Japón y Alemania.
- `geography_agent` devolvió población y superficie de Japón.
- `geo_assistant` respondió directamente que el idioma oficial de Alemania es el alemán.
- No apareció nuevamente el problema de reutilización de datos de un turno anterior.

**Resultado:** se comprobó que el agente principal puede seleccionar un subagente según la solicitud o responder por sí mismo, sin ejecutar necesariamente todos los agentes disponibles.

**Aclaración sobre el estado temporal:**

En la implementación jerárquica actual, `country_agent` utiliza:

```python
output_key="temp:country_info"
```

Y `geography_agent` tiene disponible la plantilla:

```python
{temp:country_info?}
```

El prefijo `temp:` se incorporó para evitar reutilizar información obsoleta de consultas anteriores.

La última prueba de población y superficie de Japón no demuestra por sí sola que `geography_agent` haya consumido ese valor, porque la consulta ya incluía el nombre del país. Por lo tanto, no se considera todavía una comprobación del intercambio entre estos dos agentes dentro de la arquitectura jerárquica activa.

El intercambio de información mediante `output_key` sí se había practicado previamente con el pipeline secuencial.

**Ejecución secuencial:**

Luego se modificó el ejercicio para utilizar `SequentialAgent`.

El flujo quedó organizado de esta manera:

```text
geo_pipeline
    │
    ├── country_agent
    │       └── output_key="country_info"
    │
    └── geography_agent
            └── Consume {country_info}
```

Se comprobó que:

- `SequentialAgent` ejecuta los subagentes en el orden definido.
- `country_agent` almacena su resultado mediante `output_key="country_info"`.
- `geography_agent` recibe esa información mediante `{country_info}`.
- Ambos agentes se ejecutan aunque la consulta original solo solicite uno de los datos.

**Resultado:** se comprobó el intercambio de resultados mediante el estado y se observó la diferencia entre una delegación decidida por un LLM y un flujo secuencial determinístico.

**Aclaración sobre la implementación actual:**

En el archivo de trabajo se conserva el bloque `SequentialAgent` comentado para mantener esa alternativa disponible. La arquitectura activa sigue siendo la jerárquica, con `root_agent` apuntando a `geo_assistant`.

No se debe interpretar el bloque comentado como un error ni como una parte pendiente de implementación.

**Transferencia de control:**

Se estudió la diferencia entre entregar información y transferir el control de ejecución.

La transferencia explícita permite que un agente entregue el control a otro mediante la herramienta `transfer_to_agent`. No significa simplemente pasarle un dato ni equivale a que un agente termine normalmente su ejecución.

Hay que distinguir tres comportamientos:

- **Delegación del padre:** el agente principal selecciona un subagente y le entrega la tarea.
- **Transferencia explícita del subagente:** el agente que está trabajando llama a `transfer_to_agent` para entregar el control a otro agente habilitado.
- **Finalización y retorno:** un subagente termina su ejecución y devuelve el resultado al flujo que lo invocó. Esto no significa necesariamente que haya llamado explícitamente a `transfer_to_agent`.

La analogía con Express permitió distinguir entre:

- Un controlador que invoca a otro controlador.
- La transferencia de responsabilidad para continuar una tarea.
- La devolución de un resultado.
- La continuación de un flujo después de recibir ese resultado.

**Restricciones de transferencia:**

Se incorporaron estas propiedades a los dos subagentes:

| Parámetro | Qué restringe |
|---|---|
| `disallow_transfer_to_parent=True` | Impide que el agente transfiera explícitamente el control a su agente padre. |
| `disallow_transfer_to_peers=True` | Impide que transfiera explícitamente el control a agentes hermanos. |

Hay una particularidad importante en `disallow_transfer_to_parent=True`: la documentación de ADK indica que también impide que ese agente continúe respondiendo directamente al usuario y que el control vuelve al padre en el siguiente turno. No debe interpretarse como una prohibición de que el padre invoque al subagente.

Estas restricciones regulan las transferencias que puede iniciar el agente hijo. No impiden que el padre seleccione e invoque a ese hijo mediante su propia jerarquía `sub_agents`.

**Comprobación realizada en ADK 2.15.1:**

Se investigó cómo el framework determina los destinos disponibles para cada agente.

La función interna `_get_transfer_targets()` calcula los destinos habilitados según la jerarquía y los flags configurados. Después, ADK utiliza esa lista para construir la herramienta `TransferToAgentTool`.

Esta herramienta restringe el parámetro `agent_name` a los nombres permitidos mediante un `enum`. Cuando un agente no tiene destinos habilitados, el procesador de transferencias no incorpora esa herramienta a la solicitud del modelo.

Esto significa que el mecanismo normal de ADK no consiste en esperar un intento de transferencia prohibida y rechazarlo posteriormente. Primero determina qué destinos están habilitados y limita las opciones disponibles para el agente.

**Configuración utilizada:**

| Agente | `disallow_transfer_to_parent` | `disallow_transfer_to_peers` |
|---|---|---|
| `country_agent` | `False` | `True` |
| `geography_agent` | `True` | `True` |

Se ejecutó un pequeño script de diagnóstico con `python agent.py`, utilizando temporalmente la función interna `_get_transfer_targets()`.

La salida obtenida fue:

```text
country_agent: ['geo_assistant']
geography_agent: []
```

**Interpretación:**

- `country_agent` tiene permitido transferir explícitamente el control a `geo_assistant`, pero no a su hermano `geography_agent`.
- `geography_agent` no tiene destinos habilitados para una transferencia explícita.
- El hecho de que `geography_agent` no tenga destinos de transferencia no impide que el padre lo invoque ni significa que no pueda completar una tarea y devolver su resultado.

**Resultado:** se comprobó qué destinos habilita ADK para cada subagente según la configuración de restricciones.

**Corrección del experimento originalmente previsto:**

La prueba inicial buscaba provocar un intento de transferencia prohibida y observar cómo ADK lo rechazaba.

Ese experimento no representa el funcionamiento normal del mecanismo: ADK excluye los destinos prohibidos de las opciones de transferencia que presenta al modelo. Por eso, insistir mediante instrucciones para que el LLM intente una transferencia prohibida no era una forma fiable de comprobar la restricción.

La comprobación realizada mediante `_get_transfer_targets()` fue una inspección de diagnóstico, no una ejecución de un intento inválido ni una observación de un rechazo.

El bloque de diagnóstico se eliminó de la implementación definitiva, porque utiliza una función interna de ADK y no forma parte de la lógica de nuestra aplicación.

**Estado de aprendizaje:** etapa completada para el alcance de preparación local. La diferencia entre delegación del padre, transferencia explícita del subagente y finalización/retorno está comprendida a nivel operativo. Las restricciones se tratarán como una caja negra: conocemos qué limitan y qué efecto práctico tienen; no hace falta seguir inspeccionando funciones privadas ni diseñar pruebas artificiales de transferencias prohibidas.

**Ejercicio integrador completado: `llm_auditor` local**

Se creó el proyecto de práctica en `03-arquitectura-multiagente-y-secuencial/llm_auditor`, con un agente raíz y dos subagentes especializados:

```text
llm_auditor/
├── agent.py
├── runner.py
└── sub_agent/
    ├── critic/
    │   ├── agent.py
    │   └── prompt.py
    └── reviser/
        ├── agent.py
        └── prompt.py
```

La composición local quedó así:

```text
root_agent (Agent: llm_auditor)
    └── auditor_pipeline (SequentialAgent)
            ├── critic_agent
            │       └── Analiza la afirmación
            │           output_key="temp:critic_findings"
            │
            └── reviser_agent
                    └── Consume {temp:critic_findings}
                        y redacta la corrección
```

El agente crítico guarda sus hallazgos mediante `output_key="temp:critic_findings"`. El prompt del revisor consulta ese valor mediante `{temp:critic_findings}`. De este modo, `SequentialAgent` garantiza el orden y el estado compartido permite que el segundo agente consuma el resultado del primero.

**Ejecución controlada desde Python:**

Se agregó `runner.py` con `InMemoryRunner`. El script crea una sesión en memoria, envía una frase definida manualmente, ejecuta el `root_agent` mediante `run_async` e imprime los eventos identificando al agente emisor. Esto permitió probar la arquitectura desde un script propio, sin depender de `adk run`, `adk web` ni de la integración con Google Search.

**Casos probados:**

| Entrada manual | Resultado observado |
|---|---|
| `Earth is further away from the Sun than Mars.` | `critic_agent` identificó el error y `reviser_agent` produjo: `Earth is closer to the Sun than Mars.` |
| `The Sun revolves around the Earth.` | `critic_agent` identificó el error y `reviser_agent` produjo: `The Earth revolves around the Sun.` |

**Qué quedó comprobado:**

- El agente raíz inicia el flujo.
- `SequentialAgent` ejecuta primero al crítico y después al revisor.
- El crítico produce una respuesta y la publica en el estado con `output_key`.
- El revisor accede a los hallazgos mediante la plantilla de estado y genera una corrección.
- El `InMemoryRunner` permite ejecutar y observar el flujo desde un script Python con una entrada controlada.

**Límite de esta práctica:** el crítico no utilizó Google Search. Las dos afirmaciones fueron sencillas y se resolvieron con el conocimiento interno del modelo. Por lo tanto, esta práctica valida la composición, la ejecución y el intercambio de estado; no valida grounding, búsqueda externa ni la integración de Agent Platform. Esas partes siguen pendientes para el entorno GSP540.

Durante la ejecución apareció una advertencia sobre `context_cache_config`. No impidió que los agentes se ejecutaran ni alteró los resultados observados. Se deja como optimización de caché fuera del alcance de esta práctica.

**Aprendizaje metodológico:** cuando la ejecución habitual mezcla demasiadas variables —CLI, permisos, herramientas y configuración del entorno—, un `Runner` dentro de un script permite aislar el flujo y controlar la entrada. Esta alternativa resultó más adecuada para comprobar específicamente la coordinación de los agentes.

**Resultado:** ejercicio integrador local completado. No se debe confundir esta arquitectura de práctica (un `Agent` raíz que contiene un `SequentialAgent`) con la implementación exacta de GSP540; el código del laboratorio debe revisarse antes de trasladar los cambios.

**Relación con GSP540:**

El laboratorio pide incorporar `reviser_agent` a `sub_agents` de `llm_auditor`. Eso confirma que tenemos que reconocer la relación padre-subagentes, la transferencia de control y el intercambio de resultados.

**No debemos asumir que `llm_auditor` sea un `SequentialAgent`:** la coordinación puede estar a cargo de un `LlmAgent` principal que delega en sus subagentes siguiendo sus instrucciones. Verificaremos la clase y el flujo exactos en el código que proporciona el laboratorio.

`SequentialAgent` también sirve como patrón alternativo para comparar: ejecuta sus subagentes en un orden definido por el flujo, en lugar de depender de la delegación dinámica de un agente LLM.

**Resultado esperado:** comprender quién decide la transferencia de control, cómo un agente recibe resultados de otro, qué garantías de orden ofrece cada patrón y cómo se limitan las transferencias.

**Relación con GSP540:** prepara las transferencias de la tarea 4 y la arquitectura de la tarea 5.

> **Nota de compatibilidad:** la documentación de ADK y el estado de sus APIs pueden variar según la versión. El laboratorio puede utilizar una versión o un patrón diferente al de la documentación vigente. Antes de implementar, hay que verificar la versión de ADK y seguir la estructura que proporciona el propio desafío. Para esta preparación no vamos a modernizar el proyecto ni cambiar su arquitectura sin necesidad.

### Etapa 4 — Entorno de Google Cloud y ejecución del proyecto

**Estado:**

- [ ] Procedimiento nuevo · Conceptos parcialmente conocidos.

No es un tema tan grande, pero tenemos que familiarizarnos con el entorno exacto del laboratorio.

**Temas que vamos a repasar:**

- Instalación de ADK en Cloud Shell.
- Autenticación mediante `gcloud auth application-default login`.
- Descarga y preparación del proyecto `adk_project`.
- Instalación de dependencias desde `requirements.txt`.
- Configuración de `.env` para utilizar Agent Platform.
- Uso de `GOOGLE_GENAI_USE_ENTERPRISE`, `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION` y `MODEL`.
- Ejecución con `adk web`, `adk run` y `python3`.

**Criterio:** el laboratorio utiliza Agent Platform y las credenciales de Google Cloud, no una clave de Gemini API. También configura la ubicación como `global`. Tenemos que reconocer qué configura cada variable y saber seguir el procedimiento sin improvisar.

### Etapa 5 — Ensayo general

Antes de iniciar el laboratorio cronometrado, deberíamos poder realizar lo siguiente sin consultar continuamente las instrucciones:

| Prueba | Condición para darla por superada |
|---|---|
| Explorador | Ejecuta búsquedas reales y fundamenta respuestas. |
| CLI | Responde usando `adk run`. |
| Verificador | Devuelve un objeto JSON válido con la capital. |
| Jerarquía | Reconocemos padre, subagentes y responsabilidades. |
| Delegación | Comprendemos cuándo el padre decide delegar y cómo se comparten resultados. |
| Secuenciación | Distinguimos la delegación dinámica de un flujo secuencial determinístico. |
| Restricciones | Podemos interpretar los flags y explicar qué destinos de transferencia habilita ADK para cada agente. |
| Auditor local | Ejecuta crítica y revisión en secuencia desde `InMemoryRunner` con entradas manuales. **Completado:** prueba de arquitectura local. |
| Auditor GSP540 | Integra la lógica del proyecto del laboratorio con Google Search y Agent Platform. **Pendiente:** validar en Cloud Shell. |
| Entorno | Sabemos configurar y ejecutar el proyecto de Cloud Shell. |

**Criterio para comenzar GSP540:** completar estas pruebas y confirmar que el entorno de Cloud Shell está preparado. El laboratorio dura 90 minutos y no se puede pausar; conviene llegar con los conceptos y los procedimientos ya practicados.

## 3. Orden de trabajo

1. Google Search y grounding — conceptos y comportamiento básico completados; falta validar la búsqueda real en Google Cloud.
2. Salidas estructuradas — agente `capital_extractor` implementado y commit realizado.
3. Arquitectura multiagente — fundamentos, jerarquía, delegación dinámica, ejecución secuencial e intercambio de estado practicados. Se completó `llm_auditor` local con `critic_agent` y `reviser_agent`, y se probaron dos entradas manuales mediante `InMemoryRunner`. Las restricciones de transferencia quedan comprendidas a nivel operativo y se tratarán como caja negra. Pendiente únicamente trasladar los conocimientos al proyecto real de GSP540, junto con Search y Agent Platform.
4. Entorno de Google Cloud — configurar y comprobar autenticación, dependencias y ejecución.
5. Ensayo general — integrar los componentes y practicar el flujo completo.
6. Laboratorio GSP540.

## 4. Recursos complementarios

El PDF de materiales relacionados recomienda revisar estos recursos para preparar el laboratorio:

### Documentación en línea

- [Kit de desarrollo de agentes (ADK)](https://adk.dev/).
- [Herramienta de Búsqueda de Google para ADK](https://adk.dev/integrations/google-search/).
- [Estructuración de datos con ADK](https://adk.dev/agents/llm-agents/#structuring-data-input_schema-output_schema-output_key).
- [Agentes secuenciales](https://adk.dev/agents/workflow-agents/sequential-agents/).

### Código fuente de ADK 2.15.1

Estos archivos se incorporan como referencia puntual para entender el comportamiento de las restricciones de transferencia en la versión utilizada durante la práctica:

- [`_agent_transfer.py`](https://github.com/google/adk-python/blob/v2.15.1/src/google/adk/flows/llm_flows/extensions/_agent_transfer.py) — cálculo de destinos permitidos y construcción de la herramienta de transferencia.
- [`transfer_to_agent_tool.py`](https://github.com/google/adk-python/blob/v2.15.1/src/google/adk/tools/transfer_to_agent_tool.py) — definición de `TransferToAgentTool` y restricción de destinos mediante `enum`.
- [`llm_agent.py`](https://github.com/google/adk-python/blob/v2.15.1/src/google/adk/agents/llm_agent.py) — propiedades de transferencia, `output_schema` y `output_key`.

### Cursos, labs e instructivos

- [Comprende los agentes de Google Cloud](https://www.skills.google/course_templates/1504).
- [Crea tu primer agente con el Kit de desarrollo de agentes (ADK)](https://www.skills.google/paths/3545/course_templates/1563) — completado.
- *Crea agentes inteligentes con el Kit de desarrollo de agentes (ADK)* — recurso recomendado para profundización; revisar su temario antes de decidir si es necesario cursarlo completo.

---

**Principio de esta preparación:** aprender las piezas que faltan, integrarlas en ejercicios pequeños y recién después enfrentarnos al laboratorio. No se trata de memorizar la API completa, sino de entender qué responsabilidad cumple cada componente y cómo colaboran dentro del sistema.