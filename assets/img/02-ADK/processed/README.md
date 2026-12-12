# Registro de procesamiento — Ruta 02 ADK

Todas las fuentes originales medían 1680×1050 px. Los recortes conservan la escala de píxel original: no se redimensionaron ni ampliaron. Las exportaciones se realizaron como JPG con FFmpeg, calidad `-q:v 2` y formato `yuvj444p` para conservar coordenadas y alturas impares exactas.

| Original(es) | Derivado | Dimensiones originales | Dimensiones finales | Recorte / unión y contenido conservado |
|---|---|---:|---:|---|
| `home.jpg` | `home-crop.jpg` | 1680×1050 | 770×848 | Recorte x=480, y=115, w=770, h=848. Conserva título de la ruta, administrador Google Cloud, seis actividades, progreso completo, estado Completado y las seis tarjetas con checks. Excluye navegación global, avatar, scrollbar y pie. |
| `curso-01.jpg` | `curso-01-crop.jpg` | 1680×1050 | 920×770 | Recorte x=410, y=55, w=920, h=770. Conserva título, estado Completado, progreso, descripción, lección de bienvenida completada y encuesta con «Comenzar la encuesta». Excluye navegación lateral, barras fijas y pie. |
| `curso-02.jpg` + `curso-02a.jpg` | `curso-02-merged.jpg` | 1680×1050 cada una | 770×1715 | Composición piloto existente, conservada sin cambios. Primer tramo: x=480, y=42, w=770, h=934. Segundo tramo: x=480, y=269, w=770, h=781. La fila «Define la identidad de tu agente» / «Manos a la obra: Transforma a tu agente» / «Cuestionario» aparece en ambas capturas; se conserva desde la primera y la segunda empieza después de esa fila. |
| `curso-03.jpg` | `curso-03-crop.jpg` | 1680×1050 | 995×680 | Recorte x=255, y=130, w=995, h=680. Conserva título, estado/progreso, descripción y las tres tarjetas: lección, lab obligatorio e insignia de habilidad completada. Excluye navegación global, scrollbar y pie. La descripción de la tarjeta de insignia ya aparece truncada con puntos suspensivos en la captura fuente. |
| `curso-04.jpg` + `curso-04a.jpg` | `curso-04-merged.jpg` | 1680×1050 cada una | 770×1705 | Tramo 1: x=480, y=80, w=770, h=902. Tramo 2: x=480, y=80, w=770, h=803. La fila de tres tarjetas que empieza con «Cuestionario», «El problema: No hay una solución universal» y «La solución: Configuración estratégica del modelo» aparece parcialmente al final de la primera y completa al inicio de la segunda; se descarta el fragmento y se conserva la fila completa desde la segunda. Se mantienen las filas posteriores, finalización y encuesta pendiente. |
| `curso-05.jpg` + `curso-05a.jpg` | `curso-05-merged.jpg` | 1680×1050 cada una | 770×1496 | Tramo 1: x=480, y=120, w=770, h=900. Tramo 2: x=480, y=170, w=770, h=596. La fila «Cuestionario» / «Cómo usan los agentes los valores de estado…» / «Plantillado de estado con {key}» aparece en ambas; se conserva desde la primera y la segunda empieza en la fila siguiente. Se mantienen las actividades finales, finalización y encuesta pendiente. |
| `curso-06.jpg` | `curso-06-crop.jpg` | 1680×1050 | 780×610 | Recorte x=480, y=130, w=780, h=610. Conserva título, estado Completado, progreso, conclusión completada y encuesta con «Comenzar la encuesta». Excluye navegación global, scrollbar, botón secundario y pie. |
| `badge-02.jpg` | `badge-02-crop.jpg` | 1680×1050 | 885×300 | Recorte x=445, y=210, w=885, h=300. Conserva «Tus próximos pasos», mensaje de finalización que identifica el curso y la Completion Badge completa «Build Your First Agent with Agent Development Kit (ADK)». El encuadre excluye barras globales y el aviso incidental de pantalla completa de Chrome. |
| `badge-03.jpg` | `badge-03-crop.jpg` | 1680×1050 | 885×670 | Recorte x=445, y=210, w=885, h=670. Conserva mensaje de finalización, Skill Badge «Engineer AI Agents with Agent Development Kit (ADK)», botón «Ver insignia en Credly» y aviso «Nuevo en las insignias» que invita a reclamarla. Excluye barras globales y el aviso de Chrome. |
| `badge-04.jpg` | `badge-04-crop.jpg` | 1680×1050 | 885×300 | Recorte x=445, y=210, w=885, h=300. Conserva mensaje de finalización que identifica «Optimiza el comportamiento de los agentes» y la Completion Badge «Optimize Agent Behavior» completa. Excluye barras globales y el aviso de Chrome. |
| `badge-05.jpg` | `badge-05-crop.jpg` | 1680×1050 | 885×300 | Recorte x=445, y=210, w=885, h=300. Conserva mensaje de finalización que identifica «Controla la memoria y el estado de los agentes» y la Completion Badge «Manage Agent Memory and State» completa. Excluye barras globales y el aviso de Chrome. |

## Composiciones

El orden de lectura es vertical: primero la captura principal con título y contexto del curso; después, la continuación de actividades. Para los cursos 04 y 05, el solapamiento se identificó comparando los nombres y la posición de las tarjetas en ambas fuentes, no mediante una altura fija reutilizada del curso 02.

En el curso 04, la segunda captura comienza con una repetición de la fila que queda parcialmente visible al final de la primera. La composición corta antes de esa fila en el primer tramo y la conserva completa desde el segundo. En el curso 05, la fila repetida queda completa en la primera fuente y parcialmente visible al inicio de la segunda; por eso la segunda comienza después de esa fila.

## Validación y alcance

Se inspeccionaron visualmente los once resultados, incluidas las tres composiciones. Las tarjetas aparecen en orden, sin duplicaciones; las uniones no atraviesan tarjetas y los estados visibles permanecen legibles. Las insignias están completas. El aviso superpuesto de Chrome no aparece en los recortes de credenciales.

Los originales y `assets/img/02-ADK/curso-02-merged.jpg` (composición experimental en la raíz) se usaron solo como fuentes de lectura y permanecieron intactos. No se generaron copias individuales de `curso-02a.jpg`, `curso-04a.jpg` ni `curso-05a.jpg`.

