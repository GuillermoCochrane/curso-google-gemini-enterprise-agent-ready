# Registro de evidencias y procesamiento — Ruta 03

Ruta de Google Skills: **Implementa agentes listos para producción** (Path ID 3802).

## Inventario RAW

Se inspeccionaron visualmente todos los archivos de la carpeta `assets/img/03-Produccion/`. Los diez originales son JPG de 1680×1050 píxeles. Los archivos RAW no se modificaron ni se movieron.

| Archivo RAW | Tamaño | Curso o actividad | Contenido y estado visibles | Alcance y limitaciones |
|---|---:|---|---|---|
| `home.jpg` | 213350 bytes | Ruta 03 | Título completo; Google Cloud como administrador; cinco actividades; etiqueta «Completado», barra completa y marcas en las cinco tarjetas. | Evidencia directa de estado completado de la ruta y del resumen de sus actividades. No muestra una insignia general de ruta. La captura incluye avatar, puntos y racha de la cuenta en la cabecera; el derivado los excluye. |
| `curso-01.jpg` | 145097 bytes | Bienvenida: Implementa agentes listos para producción | Curso con estado «Completado» y barra completa; lección «Te damos la bienvenida» marcada; encuesta con «Comenzar la encuesta». | La encuesta pendiente no contradice el estado de curso completado. |
| `curso-02.jpg` | 166032 bytes | Crea e implementa agentes en producción | Dos lecciones y cuestionario obligatorio con marcas; tarjeta «Finalización» con «Completada»; encuesta con «Comenzar la encuesta»; barra completa. | La captura muestra el estado del curso y de sus actividades, no una credencial externa. |
| `curso-03.jpg` | 157352 bytes | Implementa tu primer agente | Encabezado con estado «Finalización» y barra completa; módulos 1 y 2 visibles con lecciones y cuestionarios marcados; parte del módulo 3. | La vista es parcial y requiere `curso-03a.jpg` para el resto de módulos, la lista de lectura, finalización y encuesta. |
| `curso-03a.jpg` | 122643 bytes | Implementa tu primer agente, continuación desplazada | Módulos 3 y 4 con lecciones y cuestionarios marcados; «Lista de lectura» marcada; «Finalización» completada; encuesta con «Comenzar la encuesta». | Vista complementaria de `curso-03.jpg`; contiene área repetida por el desplazamiento. La composición omite las repeticiones y conserva las tarjetas completas. |
| `curso-04.jpg` | 196734 bytes | Implementa arquitecturas de múltiples agentes | Estado «Finalización» y barra completa. «Crea sistemas multiagente con el ADK» y «Conéctate a agentes remotos con el ADK y el SDK de Agent2Agent (A2A)» tienen marca. La tarjeta MCP muestra flecha, no marca visible. El lab obligatorio «Deploy an Agent with Agent Development Kit (ADK): Challenge Lab» y la tarjeta «Insignia de habilidad» aparecen completados. | Discrepancia visible: MCP no muestra marca de completado, aunque la finalización general y la tarjeta de insignia sí aparecen completadas. La descripción MCP está truncada en la propia captura. No se infiere una causa. |
| `curso-05.jpg` | 141873 bytes | Cierre: Implementa agentes listos para producción | Curso con estado «Completado» y barra completa; lección «Conclusión» marcada; encuesta con «Comenzar la encuesta». | La encuesta pendiente no contradice el estado del curso. |
| `badge-02.jpg` | 129753 bytes | Credencial de Crea e implementa agentes en producción | Mensaje «¡Completaste Crea e implementa agentes en producción!» y credencial «Build and Deploy Agents in Production», rotulada «Completion Badge». | Identifica una Completion Badge asociada a un curso. No es la Skill Badge del curso de arquitecturas ni una insignia general de ruta. |
| `badge-03.jpg` | 123625 bytes | Credencial de Implementa tu primer agente | Mensaje «¡Completaste Implementa tu primer agente!» y credencial «Deploy Your First Agent», rotulada «Completion Badge». | Identifica una Completion Badge asociada a un curso. No es la Skill Badge del curso de arquitecturas ni una insignia general de ruta. |
| `badge-04.jpg` | 204311 bytes | Credencial de Implementa arquitecturas de múltiples agentes | Mensaje de finalización «Deploy Multi-Agent Architectures»; credencial del mismo nombre, área «Artificial Intelligence», tipo «Skill Badge · Advanced»; botón «Ver insignia en Credly» y aviso que invita a reclamarla. | Identifica la Skill Badge y la opción de verla/reclamarla. No demuestra que se haya reclamado, publicado o verificado en Credly. |

### Observaciones transversales

- Las capturas de curso 01 y 05 muestran encuestas de Google Skills con el botón «Comenzar la encuesta». No son encuestas de Moodle.
- `home.jpg` muestra las cinco tarjetas marcadas y el estado general de la ruta. Las capturas de insignias 02 y 03 identifican Completion Badges de cursos individuales; `badge-04.jpg` identifica una Skill Badge Advanced de un curso individual. Ninguna muestra una credencial general de finalización de la ruta.
- El material de esta carpeta no incluye una captura de Moodle. Por tanto, no demuestra el envío ni el estado de la tarea Moodle 10415, ni los datos de la encuesta Moodle 10416. Los identificadores y fechas de Moodle se proporcionaron como contexto de la tarea y no se verificaron en estas imágenes.
- Las capturas RAW contienen elementos de cuenta en sus cabeceras, incluido avatar, puntos y racha. Los recortes procesados excluyen esas cabeceras.

## Registro de derivados

Los recortes se realizaron con FFmpeg mediante filtro `crop`, sin reescalar ni dibujar elementos. Las composiciones se generaron con `vstack`. Los derivados se codificaron como JPEG con `-q:v 2` y `yuvj444p`, según la metodología documentada para la Ruta 02. Las coordenadas son `x, y, ancho, alto`, en píxeles del RAW; origen `(0,0)` arriba a la izquierda. El orden de unión es de arriba hacia abajo. No se aplicaron rellenos ni anotaciones.

| Derivado | RAW fuente y recorte(s) | Dimensiones finales | Propósito documental / elementos conservados |
|---|---|---:|---|
| `home-crop.jpg` | `home.jpg`: `(480,75,780,900)` | 780×900 | Evidencia principal: nombre de ruta, administración Google Cloud, cinco actividades, progreso completo, «Completado» y las cinco tarjetas marcadas. Excluye navegación global, avatar y pie. |
| `curso-01-crop.jpg` | `curso-01.jpg`: `(480,120,780,630)` | 780×630 | Curso 01: nombre, estado y progreso, lección marcada y encuesta con «Comenzar la encuesta». |
| `curso-02-crop.jpg` | `curso-02.jpg`: `(480,80,770,880)` | 770×880 | Curso 02: título, progreso, dos lecciones, cuestionario obligatorio, finalización completada y encuesta disponible. |
| `curso-03-merged.jpg` | `curso-03.jpg`: `(480,80,770,810)`; seguido por `curso-03a.jpg`: `(480,170,770,606)` | 770×1416 | Curso 03: encabezado y módulos 1–2 desde la primera vista; módulos 3–4, lista de lectura, finalización y encuesta desde la segunda. Las vistas RAW se solapan por el desplazamiento: se termina la primera selección bajo la fila del módulo 2 y la segunda comienza en la fila siguiente (módulo 3), descartando la fila repetida y el fragmento de módulo 3 que asoma en la primera vista. No se duplican tarjetas. |
| `curso-04-crop.jpg` | `curso-04.jpg`: `(480,40,780,840)` | 780×840 | Curso 04: estado y progreso general, las tres tarjetas de labs incluidas MCP, lab obligatorio y tarjeta de Skill Badge. Conserva visible la discrepancia MCP sin marca / finalización y badge completadas. |
| `curso-05-crop.jpg` | `curso-05.jpg`: `(480,110,770,650)` | 770×650 | Curso 05: nombre, estado y progreso, conclusión marcada y encuesta disponible. |
| `badge-02-crop.jpg` | `badge-02.jpg`: `(440,190,900,330)` | 900×330 | Evidencia de la Completion Badge «Build and Deploy Agents in Production» y el mensaje que identifica el curso finalizado. |
| `badge-03-crop.jpg` | `badge-03.jpg`: `(440,190,900,330)` | 900×330 | Evidencia de la Completion Badge «Deploy Your First Agent» y el mensaje que identifica el curso finalizado. |
| `badge-04-crop.jpg` | `badge-04.jpg`: `(440,190,900,680)` | 900×680 | Identificación de la Skill Badge «Deploy Multi-Agent Architectures», tipo Advanced, botón de Credly y aviso de reclamo. El estado externo no se altera ni se atribuye como reclamado. |

## Selección sugerida para el futuro comprobante PDF

Según la guía del proyecto, las tres evidencias más pertinentes son:

1. `home-crop.jpg`: evidencia principal del estado completado de la Ruta 03.
2. `curso-04-crop.jpg`: relaciona la Skill Badge con su curso y deja visible la discrepancia MCP que debe explicarse sin ocultarla.
3. `badge-04-crop.jpg`: identifica el nombre y tipo de Skill Badge y el estado visible de invitación a Credly.

La combinación puede distribuirse en dos páginas A4 si el tamaño de las capturas conserva lectura; usar una tercera página si fuera necesario. Las Completion Badges `badge-02-crop.jpg` y `badge-03-crop.jpg`, el resto del recorrido detallado y las encuestas pendientes son material de respaldo para la documentación web, no elementos necesarios por defecto en el comprobante sintético. No se generó el PDF.

## Alcance

Este README registra únicamente la inspección y preparación de derivados de imagen. No se modificaron páginas HTML, PDF, CSS ni archivos de las rutas 01 y 02; no se enviaron actividades en Moodle; no se prepararon archivos para staging ni se realizaron commits o push.
