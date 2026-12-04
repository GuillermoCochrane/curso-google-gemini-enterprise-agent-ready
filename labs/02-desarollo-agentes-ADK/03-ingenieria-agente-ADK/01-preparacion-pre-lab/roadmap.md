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

### Necesita práctica o ampliación

- [ ] Ejecutar agentes desde scripts Python en un proyecto con varios directorios.
- [ ] Usar un esquema Pydantic dentro de un agente ejecutable.
- [ ] Leer resultados estructurados y comprobarlos.
- [ ] Configurar la autenticación de Google Cloud para ADK.
- [ ] Integrar y probar Google Search en el entorno de Google Cloud.

### Todavía no estudiado en profundidad

- [ ] Jerarquía y coordinación de agentes.
- [ ] `SequentialAgent` y orden de ejecución.
- [ ] Transferencias entre agentes: `disallow_transfer_to_parent` y `disallow_transfer_to_peers`.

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

### Etapa 2 — Salidas estructuradas y restricciones de transferencia

**Estado:**

- [ ] Concepto conocido.
- [ ] Falta integrar y practicar.

**Objetivo:** construir el agente `geo_validator`.

**Material principal:** [Estructuración de datos con ADK](https://adk.dev/agents/llm-agents/#structuring-data-input_schema-output_schema-output_key).

**Temas que vamos a repasar:**

- Declarar un modelo Pydantic con `BaseModel`.
- Definir campos y tipos.
- Aplicar el modelo mediante `output_schema`.
- Diferenciar una respuesta JSON válida de una respuesta en texto libre.
- Entender las restricciones de transferencia entre agentes.

Las dos propiedades que tenemos que entender:

| Parámetro | Qué restringe |
|---|---|
| `disallow_transfer_to_parent=True` | Que el agente transfiera el control a su agente padre. |
| `disallow_transfer_to_peers=True` | Que transfiera el control a agentes hermanos. |

La documentación de ADK define ambas restricciones como controles sobre la transferencia de control gestionada por el LLM.

**Ejercicio en VS Code:** crear un agente que reciba un país y devuelva exclusivamente un objeto estructurado con su capital, aplicando ambas restricciones.

**Resultado esperado:** un `geo_validator` funcional, ejecutable desde Python y capaz de devolver el JSON solicitado.

**Relación con GSP540:** prepara la tarea 4.

### Etapa 3 — Arquitectura multiagente y ejecución secuencial

**Estado:**

- [ ] Pendiente · Prioridad alta.

Este es el bloque conceptual más importante que queda por estudiar.

**Material principal:**

- [Sequential workflow](https://adk.dev/agents/workflow-agents/sequential-agents/).
- [Jerarquías y coordinación multiagente](https://adk.dev/agents/custom-agents/).
- Curso *Comprende los agentes de Google Cloud*, especialmente las lecciones «Organización de varios agentes con ADK» y «Caso de uso: Habilita acciones de agentes con ADK».

**Temas que vamos a estudiar:**

1. Qué es un agente padre y qué es un subagente.
2. Cómo se registra la jerarquía mediante `sub_agents`.
3. Qué responsabilidad tiene cada agente.
4. Qué diferencia existe entre delegación dinámica y ejecución secuencial.
5. Cómo funciona la coordinación dinámica de subagentes y cómo se diferencia de `SequentialAgent`.
6. Cómo funciona `SequentialAgent` como patrón de ejecución secuencial determinística.
7. Cómo comparten resultados los agentes mediante estado y `output_key`.

El GSP540 pide incorporar `reviser_agent` a `sub_agents` de `llm_auditor`. Eso confirma que tenemos que estudiar la relación padre-subagentes, la transferencia de control y el intercambio de resultados. **No debemos asumir que `llm_auditor` sea un `SequentialAgent`:** la coordinación puede estar a cargo de un `LlmAgent` principal que delega en sus subagentes siguiendo sus instrucciones. Verificaremos la clase y el flujo exactos en el código que proporciona el laboratorio.

**Esquema conceptual de la jerarquía que debemos reconocer:**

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

`SequentialAgent` también merece estudiarse, pero como patrón alternativo: ejecuta sus subagentes en un orden definido por el flujo, en lugar de depender de la delegación dinámica de un agente LLM. La práctica nos permitirá distinguir ambos enfoques y aplicar el que realmente usa GSP540.

**Ejercicio en VS Code:** construir una versión pequeña con un agente principal y dos subagentes: uno identifica errores en una afirmación y el otro reescribe el texto utilizando los hallazgos del primero. Luego comparar ese comportamiento con una implementación usando `SequentialAgent`.

**Resultado esperado:** comprender quién decide la transferencia de control, cómo el segundo agente recibe los resultados del primero y qué garantías de orden ofrece cada patrón.

**Relación con GSP540:** prepara la tarea 5.

> **Nota de compatibilidad:** la documentación vigente de ADK puede marcar `SequentialAgent`, `ParallelAgent` y `LoopAgent` como obsoletos en determinadas versiones de Python y TypeScript, en favor de workflows basados en grafos. El laboratorio puede utilizar una versión o un patrón anterior. Antes de implementar, hay que verificar la versión de ADK y seguir la estructura que proporciona el propio desafío. Para este práctico no vamos a modernizar el proyecto ni cambiar su arquitectura sin necesidad.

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
| Restricciones | Comprendemos qué transferencias se impiden y por qué. |
| Auditor | Ejecuta primero la crítica y después la revisión. |
| Entorno | Sabemos configurar y ejecutar el proyecto de Cloud Shell. |

**Criterio para comenzar GSP540:** completar estas pruebas y confirmar que el entorno de Cloud Shell está preparado. El laboratorio dura 90 minutos y no se puede pausar; conviene llegar con los conceptos y los procedimientos ya practicados.

## 3. Orden de trabajo

1. Google Search y grounding — conceptos y comportamiento estudiados; falta validar la búsqueda real en Cloud.
2. Salidas estructuradas y restricciones de transferencia.
3. Arquitectura multiagente y ejecución secuencial.
4. Entorno de Google Cloud.
5. Ensayo general.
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