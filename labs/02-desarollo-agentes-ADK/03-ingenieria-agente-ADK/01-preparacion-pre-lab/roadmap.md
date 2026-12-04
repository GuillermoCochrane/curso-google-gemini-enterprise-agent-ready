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

### Necesita práctica o ampliación

- [ ] Ejecutar agentes desde scripts Python en un proyecto con varios directorios.
- [x] Usar un esquema Pydantic dentro de un agente ejecutable.
- [x] Observar la salida estructurada y comprobar que cumple el esquema.
- [ ] Inspeccionar desde un script Python el estado de sesión y el valor almacenado por `output_key` (práctica complementaria, no bloqueante).
- [ ] Probar explícitamente un intento de transferencia prohibida y observar el comportamiento del framework.
- [ ] Configurar la autenticación de Google Cloud para ADK.
- [ ] Integrar y probar Google Search en el entorno de Google Cloud.
- [ ] Implementar el flujo específico de crítica y revisión utilizado por el laboratorio.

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
- [x] Restricciones de transferencia configuradas y probadas en el flujo normal.
- [ ] Prueba negativa explícita de transferencias prohibidas.
- [ ] Ejercicio integrador con agentes de crítica y revisión.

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

Se probaron tres consultas:

| Consulta | Respuesta observada | Comportamiento |
|---|---|---|
| ¿Cuál es la capital de Japón? | `country_agent` | Delegación al subagente correspondiente. |
| ¿Cuál es la población de Japón? | `geography_agent` | Delegación al otro subagente. |
| Dame información general sobre Japón. | `geo_assistant` | El padre resuelve directamente la consulta. |

**Resultado:** se comprobó que el agente principal puede seleccionar un subagente según la solicitud o responder por sí mismo, sin ejecutar necesariamente todos los agentes disponibles.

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

**Transferencia de control:**

Se estudió la diferencia entre entregar información y transferir el control de ejecución.

La transferencia permite que otro agente asuma la tarea delegada. No significa simplemente pasarle un dato ni equivale a que un agente termine normalmente su ejecución.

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

Se comprobó que estas restricciones no impiden que el padre invoque a los subagentes ni que estos completen sus tareas y devuelvan resultados.

Es importante distinguir entre restringir una transferencia explícita y finalizar normalmente la ejecución de un subagente. Las restricciones no equivalen a impedir toda devolución de resultados.

**Prueba pendiente:** provocar una situación en la que un subagente intente transferir explícitamente el control a su padre o a un hermano y comprobar cómo responde ADK. Hasta ahora validamos el funcionamiento normal de la jerarquía con las restricciones configuradas, no el rechazo de un intento prohibido.

**Ejercicio integrador pendiente:**

Construir una versión pequeña del flujo que utiliza GSP540:

```text
llm_auditor (agente principal)
    ├── critic_agent
    │       └── Verifica las afirmaciones
    │           y registra los hallazgos
    │
    └── reviser_agent
            └── Lee los hallazgos
                y corrige el texto
```

El ejercicio deberá permitir observar:

- Cómo el agente principal decide delegar.
- Cómo el agente de crítica produce sus hallazgos.
- Cómo se comparten esos resultados.
- Cómo el agente revisor utiliza la información recibida.
- Qué clase de agente coordina el flujo.
- Qué transferencias están permitidas o restringidas.

La práctica geográfica ya permitió estudiar los mecanismos. Este ejercicio pendiente servirá para trasladarlos al caso de uso concreto del laboratorio.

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
| Delegación | Comprendemos cuándo se transfiere el control y cómo se comparten resultados. |
| Secuenciación | Distinguimos la delegación dinámica de un flujo secuencial determinístico. |
| Restricciones | Comprendemos qué transferencias se impiden y comprobamos su comportamiento. |
| Auditor | Ejecuta el flujo de crítica y revisión que requiere el laboratorio. |
| Entorno | Sabemos configurar y ejecutar el proyecto de Cloud Shell. |

**Criterio para comenzar GSP540:** completar estas pruebas y confirmar que el entorno de Cloud Shell está preparado. El laboratorio dura 90 minutos y no se puede pausar; conviene llegar con los conceptos y los procedimientos ya practicados.

## 3. Orden de trabajo

1. Google Search y grounding — conceptos y comportamiento básico completados; falta validar la búsqueda real en Google Cloud.
2. Salidas estructuradas — agente `capital_extractor` implementado y commit realizado.
3. Arquitectura multiagente — fundamentos, jerarquía, delegación dinámica, transferencia de control, intercambio de estado, ejecución secuencial y configuración de restricciones practicados. Pendientes: prueba negativa de transferencias y ejercicio integrador de crítica y revisión.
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

### Cursos, labs e instructivos

- [Comprende los agentes de Google Cloud](https://www.skills.google/course_templates/1504).
- [Crea tu primer agente con el Kit de desarrollo de agentes (ADK)](https://www.skills.google/paths/3545/course_templates/1563) — completado.
- *Crea agentes inteligentes con el Kit de desarrollo de agentes (ADK)* — recurso recomendado para profundización; revisar su temario antes de decidir si es necesario cursarlo completo.

---

**Principio de esta preparación:** aprender las piezas que faltan, integrarlas en ejercicios pequeños y recién después enfrentarnos al laboratorio. No se trata de memorizar la API completa, sino de entender qué responsabilidad cumple cada componente y cómo colaboran dentro del sistema.