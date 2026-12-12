# Guía de comprobantes PDF GEAR

## Propósito

El PDF es el comprobante formal de finalización destinado a Moodle: una síntesis probatoria, ordenada y fácil de evaluar. La documentación detallada permanece en la página web; el comprobante no debe convertirse en una versión reducida de toda la web.

## Estructura y extensión

Tomar como referencia la organización establecida en el comprobante de Ruta 01:

1. Página 1: identificación de la ruta y evidencia principal de finalización.
2. Página 2: evidencia complementaria del curso asociado a la Skill Badge.
3. Página 3, si hace falta: identificación de la Skill Badge y referencia a la documentación ampliada.

La extensión ideal es de dos páginas A4; se permite una tercera si la legibilidad lo requiere. No ampliar artificialmente el documento ni reducir excesivamente las evidencias para forzar una cantidad de páginas.

## Selección de evidencias

Como criterio general, incluir tres evidencias principales:

1. Captura general de la ruta (`home-crop.jpg`).
2. Captura del curso asociado a la Skill Badge.
3. Captura de la Skill Badge correspondiente.

Las demás capturas, el detalle de todos los cursos y las Completion Badges adicionales permanecen en la página web. No añadir por defecto todas las capturas ni un catálogo completo de credenciales. Si una particularidad de una ruta impide aplicar este esquema, adaptar el comprobante y documentar el motivo sin inventar evidencias.

## Contenido obligatorio

Cada comprobante debe incluir:

- Identificación de Google Gemini Enterprise Agent Ready (GEAR), número y nombre completo de la ruta.
- Breve explicación del propósito del documento y estado documentado de finalización.
- Captura principal con pie explicativo.
- Evidencia complementaria del curso asociado a la Skill Badge.
- Identificación de la credencial por curso asociado, nombre oficial y tipo.
- Descripción fiel del estado visible de la credencial, sin atribuir reclamos externos que la captura no demuestre.
- Enlace funcional y URL legible a la documentación web ampliada.

## Contenido que queda en la web

No incorporar por defecto el listado completo ni descripciones extensas de cursos, el detalle de todas las encuestas, todas las capturas, todas las Completion Badges, explicaciones ya desarrolladas en la web, datos personales innecesarios ni fechas o identificadores no verificados. Mencionar encuestas u otros estados solo cuando sean necesarios para interpretar una evidencia seleccionada. No añadir información sin respaldo documental.

## Distinción entre credenciales

Mantener la diferencia entre Completion Badge, Skill Badge y Skill Badge — Intermediate cuando corresponda. Si Google Skills muestra una invitación a reclamar una insignia, informar ese estado sin afirmar que está reclamada, publicada o verificada externamente. Las insignias vinculadas a cursos no son una insignia general de finalización de la ruta.

## Diseño e impresión

- A4 vertical, márgenes adecuados, fondo claro y tipografía legible.
- Jerarquía editorial coherente con el sitio.
- Imágenes proporcionadas sin deformación y pies próximos a su evidencia.
- Saltos de página controlados; evitar dividir imágenes y explicaciones de forma incómoda.
- Ocultar navegación y controles propios de la web en impresión.
- Conservar hipervínculos funcionales.
- Reutilizar `assets/css/gear.css` y `assets/css/gear-pdf.css` cuando corresponda.

La generación se realiza manualmente en Google Chrome → Imprimir → Guardar como PDF. No incorporar Playwright, Puppeteer ni automatización de impresión. Revisar la vista de impresión antes de dar por validada la paginación.
