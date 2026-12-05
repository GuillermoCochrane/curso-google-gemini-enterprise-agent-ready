# Roadmap de preparación para GSP540

> **Actualizado:** 5 de diciembre de 2026.

## Objetivo

Preparar los conocimientos y la práctica necesarios para completar el laboratorio de desafío **Ingeniería de agentes de IA con el Kit de desarrollo de agentes (ADK)** (GSP540), antes de iniciar su entorno cronometrado.

La preparación se organiza en cinco etapas. La prioridad es comprender cómo se combinan los componentes de ADK, practicar las piezas de arquitectura localmente y llegar al laboratorio con el procedimiento de Cloud Shell claro. No hace falta volver a estudiar desde cero los temas que ya fueron cubiertos.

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
- [x] Fundamentos de Google Cloud: proyecto, Project ID/Number, Console, Cloud Shell y `gcloud`.
- [x] Diferencia entre autenticación y autorización; principales, roles, permisos e IAM.
- [x] Diferencia entre identidad de usuario y cuenta de servicio.
- [x] Diferencia entre API Key y ADC; relación entre ADC y las bibliotecas de Google.
- [x] Diferencias entre entorno local y Cloud Shell.
- [x] Alcance de las variables de entorno: archivo `.env`, `export` de sesión y configuración persistente en `~/.bashrc`.
- [x] Conceptos de Agent Platform, proyecto, ubicación, APIs habilitadas y permisos necesarios.
- [x] Criterio inicial para separar errores de código, dependencias, autenticación, autorización, APIs, cuotas y configuración.

### Necesita práctica o ampliación

- [x] Ejecutar agentes desde scripts Python en un proyecto con varios directorios, utilizando `InMemoryRunner`.
- [x] Usar un esquema Pydantic dentro de un agente ejecutable.
- [x] Observar la salida estructurada y comprobar que cumple el esquema.
- [ ] Inspeccionar directamente desde un script Python el contenido completo del estado de sesión (práctica complementaria, no bloqueante). El flujo ya consumió el valor de `output_key` correctamente, aunque todavía no se imprimió el estado completo.
- [x] Consolidar a nivel operativo la diferencia entre delegación del padre, transferencia explícita de un subagente y retorno del control al padre. No se profundizará más en la implementación interna de las restricciones.
- [x] Comprender los fundamentos de autenticación de Google Cloud y la configuración de Agent Platform.
- [ ] Practicar el procedimiento específico de autenticación y preparación de Cloud Shell que pide GSP540.
- [ ] Integrar y probar Google Search en Agent Platform dentro del entorno del laboratorio.
- [ ] Ejecutar `geo_validator` programáticamente con el esquema y las restricciones que pide GSP540.
- [x] Implementar y probar localmente un flujo de crítica y revisión. La integración específica del proyecto `llm_auditor` de GSP540 todavía debe validarse en Cloud Shell.

**Criterio de estudio:** no es necesario volver a estudiar Pydantic, sesiones, configuración de modelos ni arquitectura multiagente desde cero. El objetivo es trasladar lo aprendido al proyecto real del laboratorio y verificar las integraciones de Google Cloud.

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

La evidencia observada apunta a una restricción de cuota/acceso del proyecto o del nivel gratuito utilizado; no demuestra por sí sola que el modelo sea incompatible ni que cambiar a un plan pago necesariamente lo resuelva. Tampoco debe confundirse este `429` con un `403` de permisos IAM. La validación pendiente debe hacerse con la configuración de Agent Platform que proporciona GSP540.

Por este motivo, se dejó temporalmente comentada su configuración:

```python
# from google.adk.tools import google_search
# tools=[google_search],
```

No se concluyó que el modelo fuera incompatible. La herramienta está contemplada en el procedimiento oficial de GSP540, que proporciona el identificador de modelo que debe utilizarse con Agent Platform. La integración queda pendiente de validación en ese entorno; no corresponde sustituir el modelo por uno elegido al azar ni trasladar a este caso la limitación de cuota de AI Studio.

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

**Relación con GSP540:** prepara la parte de salidas estructuradas de la tarea 4. En el laboratorio habrá que trabajar sobre `geo_validator`, definir `CountryCapital` con el campo `capital: str`, asignarlo a `output_schema`, configurar `disallow_transfer_to_parent=True` y `disallow_transfer_to_peers=True`, y ejecutar el archivo programáticamente (`python3 geo_validator/agent.py`). La práctica previa con `capital_extractor` cubre la idea de Pydantic y `output_schema`, pero todavía no sustituye esta comprobación específica. Las restricciones de transferencia ya se estudiaron a nivel operativo.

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

El manual del GSP540 describe `llm_auditor` como un sistema multiagente secuencial. La acción concreta que pide es restaurar la etapa de revisión: configurar el `.env`, descomentar la importación de `reviser_agent`, agregarlo a la lista `sub_agents` del flujo existente y validar el resultado con `adk web`.

No debemos imponer al proyecto del laboratorio la arquitectura del ejercicio local `llm_auditor`. Hay que inspeccionar el `agent.py` entregado, reconocer qué clase y composición ya están implementadas y realizar únicamente los cambios solicitados. En particular, no hay que reconstruir el auditor desde cero ni reemplazar su flujo por el `SequentialAgent` de nuestra práctica.

`SequentialAgent` sigue siendo útil como patrón de comparación: ejecuta sus subagentes en un orden definido por el flujo, en lugar de depender de la delegación dinámica de un agente LLM.

**Resultado esperado:** comprender quién decide la transferencia de control, cómo un agente recibe resultados de otro, qué garantías de orden ofrece cada patrón y cómo se limitan las transferencias.

**Relación con GSP540:** prepara las restricciones de la tarea 4 y, especialmente, la restauración del flujo multiagente existente en la tarea 5.

> **Nota de compatibilidad:** la documentación de ADK y el estado de sus APIs pueden variar según la versión. El laboratorio puede utilizar una versión o un patrón diferente al de la documentación vigente. Antes de implementar, hay que verificar la versión de ADK y seguir la estructura que proporciona el propio desafío. Para esta preparación no vamos a modernizar el proyecto ni cambiar su arquitectura sin necesidad.

### Etapa 4 — Fundamentos de Google Cloud y entorno de ejecución ADK

**Estado:**

- [x] Fundamentos conceptuales de Google Cloud estudiados.
- [x] Configuración de variables de entorno comprendida.
- [ ] Procedimiento completo de Cloud Shell ejecutado como ensayo.
- [ ] Proyecto `adk_project` preparado y probado en el entorno del laboratorio.

La teoría ya está cubierta. Lo pendiente no es seguir ampliando conceptos generales de Cloud: es practicar el procedimiento específico de GSP540 sin el temporizador corriendo.

#### Conceptos estudiados

- Proyecto de Google Cloud como unidad que agrupa recursos, APIs, IAM y configuración.
- Diferencia entre Project Name, Project ID y Project Number.
- Cloud Console como interfaz gráfica; Cloud Shell como entorno Linux remoto; `gcloud` como CLI para administrar recursos de Google Cloud.
- Consulta del proyecto configurado para la CLI con `gcloud config get-value project`. Ese valor no debe confundirse con `GOOGLE_CLOUD_PROJECT`, que es la variable que se pasa al proceso ADK; conviene comprobar que ambos apuntan al proyecto temporal correcto.
- Autenticación vs. autorización; principal, rol y permiso; IAM.
- Diferencia entre cuenta de usuario y cuenta de servicio.
- Diferencia entre API Key y ADC. ADC permite que las bibliotecas de Google encuentren credenciales; no es una API Key ni una contraseña.
- Diferencia entre autenticación de `gcloud` y credenciales ADC utilizadas por bibliotecas.
- Diferencias entre ejecutar en Windows local y en Cloud Shell Linux.
- Diferencia entre `.env`, `export` y `~/.bashrc`: el primero configura la aplicación/proyecto si ADK carga ese archivo; `export` afecta la sesión de shell actual; `~/.bashrc` contiene instrucciones que vuelven a definir variables al iniciar shells interactivos que lo cargan.
- Agent Platform necesita el proyecto, la ubicación y una identidad con permisos suficientes. La API correspondiente debe estar habilitada; si el laboratorio ya la habilitó, no hace falta repetir la operación. Para comprobar APIs habilitadas se puede consultar `gcloud services list --enabled --project="$GOOGLE_CLOUD_PROJECT"`; solo si el mensaje confirma que falta `aiplatform.googleapis.com` y la identidad tiene permiso para hacerlo, considerar `gcloud services enable aiplatform.googleapis.com --project="$GOOGLE_CLOUD_PROJECT"`. No agregar este paso por rutina si el lab ya aprovisionó el servicio.
- Diagnóstico por capas: código, dependencias, autenticación, permisos, API habilitada, cuota, modelo y región. La consola y el mensaje principal del error determinan qué revisar; no todos los mensajes secundarios tienen la misma importancia.

#### Variables del GSP540

El manual actual del laboratorio configura los agentes para usar Agent Platform, no una Gemini API Key. El archivo `.env` de cada agente relevante (`my_google_search_agent`, `geo_validator` y `llm_auditor`) debe contener los valores que proporciona el entorno:

```env
GOOGLE_GENAI_USE_ENTERPRISE=true
GOOGLE_CLOUD_PROJECT=<PROJECT_ID_DEL_LAB>
GOOGLE_CLOUD_LOCATION=global
MODEL=<MODELO_FLASH_INDICADO_POR_EL_LAB>
```

- `GOOGLE_GENAI_USE_ENTERPRISE`: selecciona la conexión de ADK con Agent Platform. La documentación actual indica que reemplaza al nombre anterior `GOOGLE_GENAI_USE_VERTEXAI`; para este laboratorio se debe respetar el nombre que pide el manual: `GOOGLE_GENAI_USE_ENTERPRISE`.
- `GOOGLE_CLOUD_PROJECT`: Project ID temporal asignado al laboratorio.
- `GOOGLE_CLOUD_LOCATION`: debe ser exactamente `global` para este GSP540.
- `MODEL`: el identificador de modelo Flash suministrado por la configuración del laboratorio. No inventarlo ni reemplazarlo por uno de los modelos usados en los ejercicios locales.

No hay que reutilizar `GOOGLE_API_KEY` del proyecto local de Gemini: el laboratorio indica expresamente que se use Agent Platform y no claves de API.

#### Autenticación: regla general y excepción del laboratorio

La documentación general de Google explica que Cloud Shell normalmente ya dispone de credenciales y que no suele ser necesario ejecutar `gcloud auth application-default login`. Sin embargo, el procedimiento específico publicado para GSP540 sí incluye ese comando y un flujo para autorizar la cuenta temporal del estudiante mediante el navegador y pegar el código de autorización en la terminal.

Por lo tanto, para este laboratorio se debe seguir la instrucción específica del GSP540 si aparece en la versión activa del manual. No generalizarla a cualquier sesión de Cloud Shell ni omitirla porque la documentación general diga que normalmente no hace falta. Usar siempre las credenciales temporales del laboratorio y nunca la cuenta personal de Google Cloud.

#### Procedimiento de Cloud Shell que falta ensayar

1. Iniciar el lab con la cuenta temporal y abrir la consola en una ventana privada/incógnito.
2. Abrir Cloud Shell y preparar el `PATH` para los ejecutables instalados en `~/.local/bin`.
3. Instalar `google-adk` con el procedimiento indicado por el laboratorio.
4. Ejecutar `gcloud auth application-default login` y completar el flujo de autorización que indique la terminal, si el manual activo de GSP540 lo solicita.
5. Descargar `adk_project.zip` desde el bucket del proyecto con `gcloud storage cp`, descomprimirlo y entrar en `adk_project`.
6. Instalar las dependencias del proyecto con `pip install -r requirements.txt`.
7. Verificar el proyecto activo y comprobar que se está trabajando desde la raíz correcta.
8. Configurar el `.env` correspondiente en cada directorio de agente, sin copiar secretos ni usar una API Key de Gemini. Para este laboratorio temporal, no hace falta persistir estas variables en `~/.bashrc`: seguir la ubicación y el alcance que pide el manual.

#### Comandos de ejecución que pide el desafío

- Desde la raíz del proyecto, iniciar la interfaz de desarrollo con `adk web --allow_origins "regex:https://.*\.cloudshell\.dev"`.
- Para la tarea de CLI, ejecutar `adk run my_google_search_agent` desde `adk_project`.
- Para la tarea estructurada, ejecutar `python3 geo_validator/agent.py` desde la raíz del proyecto.
- Para validar el auditor, volver a iniciar `adk web`, seleccionar `llm_auditor` y comprobar que intervengan el crítico y el revisor en el orden esperado.

**Criterio:** saber qué configura cada variable, dónde se guarda, qué identidad utiliza el proceso, desde qué directorio ejecutar cada comando y cómo distinguir errores de permisos, cuota, API, modelo o dependencias.

**Nota de versión:** la documentación actual de ADK denomina `GOOGLE_GENAI_USE_ENTERPRISE` a la variable que anteriormente se llamaba `GOOGLE_GENAI_USE_VERTEXAI`. El manual de GSP540 consultado utiliza `GOOGLE_GENAI_USE_ENTERPRISE`; respetar la versión y las instrucciones del laboratorio, no mezclar nombres por intuición.

### Etapa 5 — Ensayo general

Antes de iniciar el laboratorio cronometrado, deberíamos poder realizar lo siguiente sin consultar continuamente las instrucciones. Las prácticas de Google Cloud todavía no están marcadas como completadas: este es el checklist de salida.

| Prueba | Condición para darla por superada | Estado |
|---|---|---|
| Preparación del entorno | Entrar con la cuenta temporal, instalar ADK, autenticar ADC según el procedimiento del manual, descargar `adk_project` e instalar `requirements.txt`. | Pendiente |
| Configuración | Crear/verificar el `.env` de cada agente con `GOOGLE_GENAI_USE_ENTERPRISE`, Project ID, `global` y el modelo Flash indicado por el laboratorio. | Pendiente |
| Explorador | Habilitar `google_search`, ejecutar `adk web` y comprobar una búsqueda real con grounding en Agent Platform. | Pendiente |
| CLI | Ejecutar `adk run my_google_search_agent` y comprobar la respuesta sobre el tipo de cambio en Japón. | Pendiente |
| Verificador | Configurar `CountryCapital` con `capital: str`, `output_schema` y las dos restricciones de transferencia; ejecutar `python3 geo_validator/agent.py` y obtener JSON. | Pendiente |
| Jerarquía | Reconocer padre, subagentes y responsabilidades en el código proporcionado por GSP540. | Preparación conceptual completada; revisar el proyecto real |
| Delegación y restricciones | Comprender qué restringen los flags y explicar los destinos permitidos, sin volver a inspeccionar funciones privadas de ADK. | Completado a nivel conceptual/operativo |
| Secuenciación | Distinguir la delegación dinámica de un flujo secuencial determinístico. | Completado |
| Auditor local | Ejecutar crítica y revisión en secuencia desde `InMemoryRunner` con entradas manuales. | Completado |
| Auditor GSP540 | Configurar `.env`, descomentar la importación de `reviser_agent`, agregarlo a `sub_agents` del flujo existente y validar con `adk web`. | Pendiente |
| Diagnóstico | Distinguir un `429` de cuota, un `403` de permisos, una API deshabilitada, un error de autenticación y un problema de dependencias/modelo/región usando el mensaje real de consola. | Criterio estudiado; falta aplicarlo en el entorno del lab |

**Práctica complementaria no bloqueante:** inspeccionar desde un script el estado completo de la sesión después de utilizar `output_key`. El flujo ya consumió el valor correctamente; no hace falta detener el avance de GSP540 por esta inspección.

**Criterio para comenzar GSP540:** tener preparado el procedimiento de Cloud Shell, saber qué cambios realizar en cada uno de los tres agentes y poder diagnosticar los errores más probables. El laboratorio dura 90 minutos y no se puede pausar; conviene llegar con los conceptos y el runbook ya practicados.

## 3. Orden de trabajo

1. **Fundamentos de Google Cloud:** teoría completada. Falta practicar el procedimiento específico de Cloud Shell del laboratorio.
2. **Google Search y grounding:** conceptos y agente explorador local estudiados; falta habilitar la herramienta y verificar una búsqueda real en Agent Platform.
3. **Salidas estructuradas:** `capital_extractor` implementado localmente y commit realizado. Falta ejecutar el `geo_validator` real del laboratorio con su esquema, flags y ejecución programática.
4. **Arquitectura multiagente:** fundamentos, jerarquía, delegación dinámica, ejecución secuencial e intercambio de estado practicados. Se completó `llm_auditor` local con `critic_agent` y `reviser_agent`, y se probaron dos entradas manuales mediante `InMemoryRunner`. Las restricciones quedan comprendidas a nivel operativo y se tratarán como caja negra. Falta aplicar el cambio puntual al proyecto `llm_auditor` entregado por GSP540.
5. **Ensayo general:** ejecutar en Cloud Shell el flujo completo con los archivos proporcionados por el desafío.
6. **Laboratorio GSP540:** desafío cronometrado de 90 minutos.

## 4. Recursos complementarios

El PDF de materiales relacionados recomienda revisar estos recursos para preparar el laboratorio:

### Documentación en línea

- [Lab de desafío GSP540 — instrucciones oficiales](https://www.skills.google/focuses/145032?locale=es&parent=catalog).
- [Conexión de ADK con Google Cloud y Agent Platform](https://adk.dev/get-started/google-cloud/).
- [Configurar ADC para un entorno de desarrollo local / Cloud Shell](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=es-419).
- [Kit de desarrollo de agentes (ADK)](https://adk.dev/).
- [Herramienta de Búsqueda de Google para ADK](https://adk.dev/integrations/google-search/) — referencia para la integración; para el desafío, seguir la configuración de Agent Platform del manual GSP540.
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

**Regla de trabajo para el lab:** el ejercicio local sirve para comprender la pieza; el código y las instrucciones del proyecto GSP540 determinan el cambio concreto. No trasladar automáticamente la arquitectura local, no reemplazar el modelo indicado por el laboratorio y no diagnosticar por intuición: leer el mensaje relevante de la consola y ubicar la capa que falla.