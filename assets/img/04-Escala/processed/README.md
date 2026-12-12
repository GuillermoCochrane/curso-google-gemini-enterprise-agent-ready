# Registro de evidencias y procesamiento — Ruta 04

Ruta Google Skills: **Escala agentes en toda la empresa** (Path ID 3980).

## Inventario RAW

Se revisaron visualmente todos los archivos disponibles en `assets/img/04-Escala/`. Hay diez originales JPG, todos de 1680×1050 píxeles. No se identificaron archivos duplicados. `curso-02.jpg` y `curso-02a.jpg` son vistas complementarias del mismo curso tomadas en posiciones de desplazamiento diferentes.

| Archivo RAW | Tamaño | Curso / actividad | Contenido visible y estados | Alcance / limitaciones |
|---|---:|---|---|---|
| `home.jpg` | 213784 bytes | Ruta 04 | «Escala agentes en toda la empresa», administrada por Google Cloud; cinco actividades; estado «Completado», barra completa y marcas en las cinco tarjetas. La descripción menciona marketing, venta minorista y fabricación, y equilibrar velocidad de máquinas con supervisión humana. | Evidencia directa de finalización de la ruta, no de una insignia general. La descripción también dice que el curso de flujos de trabajo otorga una insignia de Gemini Enterprise. La captura incluye avatar, puntos y racha de cuenta en la cabecera; el recorte los excluye. |
| `curso-01.jpg` | 138685 bytes | Bienvenida: Escala agentes en toda la empresa | Curso «Completado» y barra completa; lección «Te damos la bienvenida» marcada; encuesta «Comenzar la encuesta». | La encuesta de Google Skills está pendiente; el curso se muestra completado. |
| `curso-02.jpg` | 196277 bytes | Agentes de IA generativa: transforma tu organización | Estado «Finalización» y barra completa. Lecciones visibles marcadas; parte de los cuestionarios y recursos continúa fuera del encuadre. | Es la vista superior del curso y debe leerse junto con `curso-02a.jpg`. |
| `curso-02a.jpg` | 121851 bytes | Agentes de IA generativa: transforma tu organización, continuación desplazada | Cuestionario 1, recursos/lecciones de RAG, búsqueda, interacción con clientes, creación del agente, Gemini Enterprise, estrategia, Cuestionario 2 y guía de estudio marcados; «Finalización» con «Completada»; encuesta «Comenzar la encuesta». | Completa el listado no visible en `curso-02.jpg`. Las capturas se solapan por el desplazamiento; la composición descarta la repetición y conserva las filas enteras. |
| `curso-03.jpg` | 144074 bytes | IA centrada en los humanos | Curso en estado «Finalización» con barra completa; lección «Mantén a las personas al frente de la implementación de la IA generativa» marcada; cuestionario obligatorio marcado; tarjeta «Finalización» con «Completada»; encuesta «Comenzar la encuesta». | La encuesta pendiente no contradice la finalización del curso. |
| `curso-04.jpg` | 198961 bytes | Organiza flujos de trabajo de varios agentes con Gemini Enterprise | Curso con «Finalización» y barra completa; dos lecciones y cuestionario obligatorio marcados; tarjeta de finalización «Completada»; encuesta «Comenzar la encuesta». La descripción del curso y la tarjeta de la ruta la llaman insignia introductoria. | Evidencia de finalización del curso, no de reclamo externo de la insignia. La página del curso describe el nivel como introductorio; `badge-04.jpg` muestra «Advanced», discrepancia que debe conservarse. |
| `curso-05.jpg` | 191241 bytes | Resumen: Escala agentes en toda la empresa | Curso «Completado» y barra completa; lección «Conclusión» marcada; encuesta «Comenzar la encuesta». | La encuesta de Google Skills está pendiente; la actividad de resumen aparece completada. |
| `badge-02.jpg` | 131558 bytes | Credencial de Agentes de IA generativa: transforma tu organización | Mensaje de finalización del curso y credencial «Gen AI Agents: Transform Your Organization», explícitamente rotulada «Completion Badge». | Credencial asociada al curso 02; no es la Skill Badge de Gemini Enterprise ni una credencial general de ruta. |
| `badge-03.jpg` | 121608 bytes | Credencial de IA centrada en los humanos | Mensaje de finalización y credencial «Human-Centered AI», explícitamente rotulada «Completion Badge». | Credencial asociada al curso 03; no es la Skill Badge de Gemini Enterprise ni una credencial general de ruta. |
| `badge-04.jpg` | 211256 bytes | Credencial de Organiza flujos de trabajo de varios agentes con Gemini Enterprise | Mensaje «¡Completaste Orchestrate Multi-agent Workflows with Gemini Enterprise!»; credencial del mismo nombre; área Artificial Intelligence; rótulo «SKILL BADGE · ADVANCED»; botón «Ver insignia en Credly» y aviso «Nuevo en las insignias» que invita a reclamarla. | La imagen identifica una Skill Badge de nivel Advanced, aunque la página del curso/ruta la describe como introductoria. El botón y la invitación no prueban reclamo, publicación ni verificación externa. La captura no muestra un flujo de consentimiento de Credly. |

### Moodle y alcance probatorio

No hay una captura de Moodle entre los RAW encontrados; todos los archivos son vistas de Google Skills. Por eso, el identificador Moodle 10417 proporcionado como referencia no puede contrastarse con este material. Tampoco se puede informar si la tarea fue enviada. No se creó ni se buscó una captura alternativa.

Las encuestas visibles son de Google Skills («Comenzar la encuesta»), no acreditan ni contradicen el estado de una encuesta o entrega de Moodle. Ninguna insignia de curso mostrada constituye una insignia general de finalización de la ruta.

## Registro de derivados

Se usó FFmpeg con filtro `crop` para los recortes y `vstack` para la composición. No se reescalaron ni se añadieron anotaciones o elementos gráficos. Se exportó JPEG con `-q:v 2` y `yuvj444p`, siguiendo la metodología de la Ruta 02. Coordenadas `(x, y, ancho, alto)` en píxeles del RAW, desde la esquina superior izquierda. En composiciones, las fuentes se apilan en el orden indicado, de arriba hacia abajo.

| Derivado | RAW fuente y recorte(s) | Dimensiones finales | Propósito y contenido conservado |
|---|---|---:|---|
| `home-crop.jpg` | `home.jpg`: `(480,75,780,860)` | 780×860 | Evidencia principal de la ruta: título, administrador, descripción, cinco actividades, barra completa, estado «Completado» y las cinco tarjetas con marcas. Excluye cabecera global, avatar, navegación lateral y pie. |
| `curso-01-crop.jpg` | `curso-01.jpg`: `(480,120,780,630)` | 780×630 | Curso 01: título, estado y progreso, lección marcada y encuesta disponible. |
| `curso-02-merged.jpg` | `curso-02.jpg`: `(480,84,770,896)`; luego `curso-02a.jpg`: `(480,65,770,810)` | 770×1706 | Curso 02: encabezado y primeras filas desde la vista superior; cuestionarios, recursos, guía, finalización y encuesta desde la vista desplazada. Se excluye la línea de borde que aparece arriba en la primera captura. El solapamiento de la fila «Cuestionario 1 / RAG y herramientas / El poder de los agentes de búsqueda» se conserva una vez desde la segunda vista, sin cortar sus tarjetas. |
| `curso-03-crop.jpg` | `curso-03.jpg`: `(480,80,780,860)` | 780×860 | Curso 03: encabezado, lección, cuestionario obligatorio, finalización y encuesta pendiente. |
| `curso-04-crop.jpg` | `curso-04.jpg`: `(480,40,780,950)` | 780×950 | Curso 04: encabezado, descripción que identifica la insignia como introductoria, dos lecciones, cuestionario, finalización y encuesta. |
| `curso-05-crop.jpg` | `curso-05.jpg`: `(480,45,780,680)` | 780×680 | Curso 05: encabezado completo, estado y progreso, conclusión marcada y encuesta pendiente. El inicio del recorte se ajustó para no cortar la parte superior de la tarjeta del curso. |
| `badge-02-crop.jpg` | `badge-02.jpg`: `(440,190,900,330)` | 900×330 | Mensaje de finalización del curso 02 y Completion Badge completa «Gen AI Agents: Transform Your Organization». |
| `badge-03-crop.jpg` | `badge-03.jpg`: `(440,190,900,330)` | 900×330 | Mensaje de finalización del curso 03 y Completion Badge completa «Human-Centered AI». Excluye el aviso superpuesto de pantalla completa del RAW. |
| `badge-04-crop.jpg` | `badge-04.jpg`: `(440,190,900,680)` | 900×680 | Identifica nombre y nivel Advanced de la Skill Badge, botón de Credly y aviso de reclamo. El estado externo no se modifica ni se atribuye como reclamado. |

## Selección sugerida para el futuro PDF

De acuerdo con la guía del proyecto, las mejores evidencias para el comprobante sintético son:

1. `home-crop.jpg`: prueba directa de la finalización general de la Ruta 04.
2. `curso-04-crop.jpg`: evidencia del curso asociado a la Skill Badge, sus actividades, finalización y la descripción de nivel introductorio.
3. `badge-04-crop.jpg`: identificación visual de la credencial, cuyo propio rótulo indica Skill Badge Advanced, además del acceso a Credly y la invitación a reclamar.

El PDF debe señalar la discrepancia de nivel entre la descripción del curso/ruta (introductoria) y la página de la credencial (Advanced), en lugar de resolverla por inferencia. Las dos Completion Badges, el detalle de los demás cursos y las encuestas de Google Skills pueden permanecer en la documentación web. La selección puede ocupar dos páginas A4 si las capturas se leen con claridad; se permite una tercera si es necesaria. No se generó el PDF.

## Alcance

Este registro corresponde únicamente a la inspección y preparación de derivados. Los RAW permanecen intactos. No se modificaron páginas HTML, PDF, CSS ni documentación existente; no se completó ni envió ninguna actividad de Moodle; no se agregaron archivos al staging y no se realizaron commits ni push.
