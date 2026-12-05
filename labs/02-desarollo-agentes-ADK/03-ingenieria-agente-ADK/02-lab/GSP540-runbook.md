# Runbook de ejecución — GSP540

**Laboratorio:** Ingeniería de agentes de IA con el Kit de desarrollo de agentes (ADK)  
**ID:** GSP540  
**Proyecto:** Cymbal Travel  
**Tiempo disponible indicado en la guía:** 90 minutos  
**Objetivo:** reparar los tres agentes del proyecto `adk_project` y completar los cuatro puntos de verificación.

> Este runbook reorganiza el orden de ejecución para dejar Google Search al final, como estrategia de gestión del riesgo. Los nombres «Tarea 1» a «Tarea 5» conservan la numeración oficial del laboratorio.

Fuente contrastada con la pestaña abierta de Google Skills:  
<https://www.skills.google/paths/3545/course_templates/1596/labs/647534>

---

## 1. Estrategia y presupuesto de tiempo

La preparación conceptual y los ejercicios locales ya están hechos. Durante el lab, el trabajo consiste en trasladar los cambios al proyecto que entrega Google y validar cada resultado.

| Orden de ejecución | Tarea oficial | Trabajo | Presupuesto |
|---:|---:|---|---:|
| 1 | Tarea 1 | Preparar Cloud Shell, instalar ADK y descargar el proyecto | 15 min |
| 2 | Tarea 4 | Configurar `geo_validator` y ejecutar la salida estructurada | 10 min |
| 3 | Tarea 5 | Restaurar `reviser_agent` y validar `llm_auditor` | 12 min |
| 4 | Tarea 2 | Habilitar Google Search y validar el explorador en ADK Web | 20 min |
| 5 | Tarea 3 | Probar el explorador mediante la CLI | 5 min |
| — | — | Transiciones, verificaciones y correcciones pequeñas | 8 min |
| — | — | **Reserva para imprevistos** | **20 min** |
| | | **Total** | **90 min** |

**Regla de prioridad:** completar primero las tareas que ya practicamos y dejar Search para el final. No permitir que una incidencia de Search consuma el tiempo reservado para `geo_validator` o `llm_auditor`.

---

## 2. Reglas del entorno

- Iniciar el laboratorio con las credenciales temporales que proporciona Google Skills.
- Usar una ventana privada/incógnito para evitar mezclar la cuenta del lab con la cuenta personal.
- Trabajar exclusivamente con el proyecto temporal del laboratorio.
- No crear ni utilizar una Gemini API Key. El lab pide Agent Platform.
- No reutilizar el proyecto personal `Curso-ADK`, su Project ID ni su `GOOGLE_API_KEY`.
- No crear un entorno virtual adicional salvo que las instrucciones activas del laboratorio lo pidan. La guía indica instalar ADK y luego las dependencias del proyecto.
- No cambiar la arquitectura existente por la de nuestros ejercicios locales. Inspeccionar los archivos entregados y realizar los cambios puntuales que pide el desafío.
- Leer el mensaje principal de la consola antes de diagnosticar. No habilitar APIs ni cambiar modelos por intuición.

### Datos que hay que obtener al iniciar

| Dato | De dónde sale |
|---|---|
| Cuenta temporal | Panel de inicio del lab |
| `PROJECT_ID` | Proyecto asignado por el lab |
| `MODEL` | Identificador Flash indicado por la configuración del lab |
| Bucket del proyecto | Se forma con el Project ID temporal y el sufijo `-bucket` |

No completar estos valores con datos de la cuenta personal.

---

## 3. Tarea oficial 1 — Preparar Cloud Shell

### 3.1 Iniciar y autenticar

1. Iniciar el lab.
2. Abrir la consola en modo privado/incógnito.
3. Iniciar sesión con las credenciales temporales del lab.
4. Abrir Cloud Shell.

En Cloud Shell:

```bash
export PATH=$PATH:"/home/${USER}/.local/bin"
python3 -m pip install google-adk
```

Ejecutar el flujo de ADC específico que pide este laboratorio:

```bash
gcloud auth application-default login
```

Completar la autorización con la cuenta temporal siguiendo el vínculo que muestra la terminal y pegar el código de verificación cuando lo solicite.

### 3.2 Descargar el proyecto

El texto visible de la guía puede mostrar el bucket como `gs://-bucket` porque el Project ID es una variable dinámica. **No ejecutar esa forma incompleta.** El comando debe incluir el Project ID temporal real:

```bash
gcloud storage cp gs://<PROJECT_ID_DEL_LAB>-bucket/adk_project.zip .
unzip adk_project.zip
cd adk_project
pip install -r requirements.txt
```

Comprobar que la CLI apunta al proyecto temporal:

```bash
gcloud config get-value project
```

El valor debe corresponder al `PROJECT_ID` del laboratorio, no al proyecto personal.

---

## 4. Configuración común de Agent Platform

Cada uno de los tres agentes tiene su propio archivo `.env`. Crear o revisar el archivo en estos directorios:

```text
adk_project/
├── my_google_search_agent/.env
├── geo_validator/.env
└── llm_auditor/.env
```

Contenido requerido por el laboratorio:

```env
GOOGLE_GENAI_USE_ENTERPRISE=true
GOOGLE_CLOUD_PROJECT=<PROJECT_ID_DEL_LAB>
GOOGLE_CLOUD_LOCATION=global
MODEL=<MODEL_FLASH_INDICADO_POR_EL_LAB>
```

Reemplazar los dos valores entre `<...>` por los valores reales del entorno temporal.

**Importante:**
- `GOOGLE_CLOUD_LOCATION` debe ser exactamente `global`.
- Utilizar el nombre de variable `GOOGLE_GENAI_USE_ENTERPRISE` que aparece en este lab.
- Utilizar el modelo Flash que indica el laboratorio; no sustituirlo por `gemini-3.5-flash-lite` ni por otro modelo de las prácticas locales.
- No colocar estos valores en `~/.bashrc` por comodidad. Configurar los `.env` donde los pide el proyecto.

---

## 5. Primera ejecución: Tarea oficial 4 — `geo_validator`

Esta tarea se realiza antes de Search porque sus cambios son concretos y ya practicamos Pydantic y `output_schema`.

### 5.1 Configurar el agente

Abrir:

```text
adk_project/geo_validator/agent.py
```

En la definición existente:

1. Definir el modelo Pydantic `CountryCapital`, heredado de `BaseModel`.
2. Declarar únicamente el campo `capital: str`.
3. Pasar `CountryCapital` como `output_schema`.
4. Configurar:
   - `disallow_transfer_to_parent=True`
   - `disallow_transfer_to_peers=True`
5. Utilizar el modelo Flash indicado por el lab, según la configuración del proyecto.

Esquema mínimo esperado:

```python
from pydantic import BaseModel

class CountryCapital(BaseModel):
    capital: str
```

No reconstruir el agente desde cero si el archivo ya contiene la estructura necesaria. Integrar el esquema y las dos restricciones en la definición entregada.

### 5.2 Ejecutar y verificar

Desde la raíz de `adk_project`:

```bash
python3 geo_validator/agent.py
```

**Resultado esperado:** un objeto JSON que contenga la capital, por ejemplo:

```json
{"capital": "Paris"}
```

No debe devolver una oración explicativa en texto libre.

Cuando el resultado sea correcto, pulsar **Revisar mi progreso** en el objetivo de la Tarea 4.

---

## 6. Segunda ejecución: Tarea oficial 5 — `llm_auditor`

### 6.1 Configurar el entorno

Abrir:

```text
adk_project/llm_auditor/.env
```

Verificar que contiene las cuatro variables de Agent Platform indicadas en la sección 4.

### 6.2 Restaurar el agente revisor

Abrir:

```text
adk_project/llm_auditor/agent.py
```

La guía indica dos cambios puntuales:

1. Quitar el comentario de la importación de `reviser_agent`.
2. Agregar `reviser_agent` a la lista `sub_agents` del flujo existente.

Antes de modificar, inspeccionar cómo está compuesto el agente entregado. **No reemplazarlo por el `SequentialAgent` del ejercicio local ni reconstruir la arquitectura.** El proyecto del laboratorio determina la implementación concreta.

### 6.3 Validar el flujo

Desde la raíz del proyecto:

```bash
cd ~/adk_project
adk web --allow_origins "regex:https://.*\.cloudshell\.dev"
```

Abrir el vínculo de ADK Web, seleccionar `llm_auditor` y enviar una afirmación falsa, clara y verificable.

La copia del instructivo disponible no muestra una afirmación concreta en ese punto: aparece el nombre `llm_auditor`. Como entrada de prueba puede utilizarse:

> El monte Fuji está en Corea del Sur.

**Resultado esperado:**
1. `critic_agent` analiza y refuta la afirmación.
2. `reviser_agent` utiliza los hallazgos y redacta la versión corregida.

Si aparece un error, probar una sesión nueva, como indica la guía.

Detener el servidor con `Ctrl + C` y pulsar **Revisar mi progreso** en el objetivo de la Tarea 5.

---

## 7. Search al final: Tareas oficiales 2 y 3

Estas tareas se dejan para el último tramo porque la integración real con Agent Platform y Google Search todavía no se pudo probar con credenciales del lab. El concepto, el uso de herramientas y el comportamiento de grounding ya se estudiaron.

### 7.1 Tarea oficial 2 — Habilitar Google Search

Abrir:

```text
adk_project/my_google_search_agent/.env
```

Verificar las cuatro variables de Agent Platform de la sección 4.

Abrir:

```text
adk_project/my_google_search_agent/agent.py
```

Habilitar la herramienta de búsqueda siguiendo la indicación de la guía:

```python
from google.adk.tools import google_search
```

Y en la definición del agente:

```python
tools=[google_search]
```

Integrar esos cambios en la definición existente. No reemplazar instrucciones, modelo ni estructura que ya estén correctamente configurados.

La instrucción del agente debe conseguir dos cosas:
- Que interprete los resultados obtenidos y fundamente su respuesta.
- Que realice efectivamente una búsqueda cuando la consulta requiera información actualizada.

Desde la raíz del proyecto:

```bash
cd ~/adk_project
adk web --allow_origins "regex:https://.*\.cloudshell\.dev"
```

En ADK Web:
1. Seleccionar `my_google_search_agent`.
2. Consultar por próximos eventos en un destino concreto, por ejemplo Tokio.
3. Comprobar que la respuesta utiliza resultados de Google Search y no solamente conocimiento previo del modelo.
4. Si falla, abrir **+ Nueva sesión** y probar una vez más.

**Resultado esperado:** respuesta basada en una búsqueda real y actualizada. Pulsar **Revisar mi progreso** para el objetivo de la Tarea 2.

Detener el servidor con `Ctrl + C`.

### 7.2 Tarea oficial 3 — Probar mediante la CLI

Desde la raíz de `adk_project`:

```bash
adk run my_google_search_agent
```

Consultar el tipo de cambio actual de la moneda de Japón.

**Resultado esperado:** el agente responde utilizando la herramienta de búsqueda y datos actuales.

Detener la CLI con `Ctrl + C` y pulsar **Revisar mi progreso** para el objetivo de la Tarea 3.

---

## 8. Diagnóstico rápido

| Señal observada | Qué revisar primero |
|---|---|
| `401` o credenciales ausentes | Autenticación ADC y cuenta temporal activa |
| `403` | Permisos de la identidad temporal sobre el recurso |
| `404` | Recurso, proyecto, ruta o ubicación indicada |
| `429` / `RESOURCE_EXHAUSTED` | Cuota o límite del servicio; no tratarlo automáticamente como IAM |
| API deshabilitada | Confirmar que el mensaje menciona la API requerida; no habilitar servicios por rutina |
| Error de importación | Dependencias y entorno Python |
| Modelo no encontrado o no disponible | Valor exacto de `MODEL`, proyecto y ubicación `global` |
| Agente no busca | Importación, `tools=[google_search]`, instrucción y ejecución real de la herramienta |
| `llm_auditor` solo critica | Importación de `reviser_agent` y presencia en `sub_agents` |
| `geo_validator` devuelve prosa | `output_schema` aplicado a la definición correcta y ejecución del archivo indicado |

**Regla de diagnóstico:** leer primero el error principal y revisar la capa correspondiente. No cambiar varias cosas a la vez. No habilitar `aiplatform.googleapis.com` salvo que el error confirme que falta esa API y la identidad tenga permiso para habilitarla.

---

## 9. Checklist final

- [ ] Lab iniciado con la cuenta temporal.
- [ ] ADK instalado y ADC autorizado según el instructivo.
- [ ] Proyecto `adk_project` descargado y dependencias instaladas.
- [ ] Proyecto activo de `gcloud` corresponde al Project ID temporal.
- [ ] `.env` correcto en `geo_validator`.
- [ ] `geo_validator` devuelve JSON con `capital`.
- [ ] Objetivo de Tarea 4 verificado.
- [ ] `.env` correcto en `llm_auditor`.
- [ ] `reviser_agent` importado y agregado a `sub_agents`.
- [ ] `llm_auditor` ejecuta crítica y revisión.
- [ ] Objetivo de Tarea 5 verificado.
- [ ] `.env` correcto en `my_google_search_agent`.
- [ ] `google_search` incorporado a `tools`.
- [ ] ADK Web confirma una búsqueda real de próximos eventos.
- [ ] Objetivo de Tarea 2 verificado.
- [ ] `adk run my_google_search_agent` responde sobre el tipo de cambio en Japón.
- [ ] Objetivo de Tarea 3 verificado.

---

## 10. Límites de esta preparación

- La integración con Agent Platform y Google Search solo puede confirmarse en el proyecto temporal del laboratorio.
- El `geo_validator` local `capital_extractor` permitió practicar Pydantic y `output_schema`; en el lab hay que aplicar el esquema específico `CountryCapital`.
- El ejercicio local `llm_auditor` permitió practicar la secuencia crítica/revisión; en el lab hay que restaurar el revisor en el flujo que Google ya proporciona.
- No se debe copiar la arquitectura local sobre el proyecto del desafío.
- La inspección completa del estado de sesión queda fuera del camino crítico: el uso de `output_key` ya se practicó y no es un requisito del desafío.

**Criterio de cierre:** no agregar más teoría ni ejercicios antes de iniciar GSP540. Seguir este runbook, respetar el orden de prioridades y conservar la reserva de tiempo para incidencias.
