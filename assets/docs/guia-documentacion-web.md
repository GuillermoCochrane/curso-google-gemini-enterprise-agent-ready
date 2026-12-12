# Guía de documentación web GEAR

## Propósito

Cada página de ruta es el registro documental ampliado. Reúne el recorrido formativo, las evidencias disponibles, los estados observados, las credenciales asociadas y las aclaraciones necesarias para interpretar el material. No se limita a repetir el comprobante PDF.

## Estructura documental común

Adaptar la cantidad de cursos, credenciales e imágenes a cada ruta, manteniendo esta estructura:

1. Identificación de Google Gemini Enterprise Agent Ready (GEAR) y de la ruta.
2. Presentación y estado general.
3. Resumen de finalización.
4. Recorrido de todos los cursos.
5. Insignias y credenciales asociadas a cursos individuales.
6. Lectura e interpretación de las evidencias.
7. Procedencia del material.
8. Cierre y navegación.

## Navegación obligatoria

Todas las páginas de ruta utilizan exactamente estas etiquetas, destinos y este orden:

1. Resumen → `#resumen`
2. Cursos → `#cursos`
3. Insignias → `#insignias`
4. Lectura de evidencias → `#lectura`
5. Procedencia → `#procedencia`

Conservar todas las entradas aunque una ruta tenga menos contenido en alguna sección. No variar nombres, orden o destinos entre rutas.

## Identidad visual

- Reutilizar `assets/css/gear.css` como hoja compartida y seguir su paleta, tipografía, espaciado y jerarquía editorial.
- Usar el favicon común existente.
- Reutilizar las tarjetas de curso, bloques de evidencia y estilos para Completion Badges y Skill Badges.
- Mantener diseño responsive y navegación accesible, incluido el foco de teclado.
- Antes de añadir componentes o estilos, consultar las rutas ya implementadas y reutilizar sus soluciones. Documentar cualquier excepción necesaria.

## Evidencias y contenido

- Las páginas públicas utilizan imágenes de las carpetas `processed/`; los originales RAW permanecen intactos.
- Dar a cada imagen un texto alternativo descriptivo y un pie que explique qué demuestra.
- Describir estados con fidelidad a las capturas. No inventar fechas, identificadores o estados de reclamo externo.
- Distinguir la finalización de la ruta, de cada curso, de sus actividades y de la disponibilidad o reclamo de una credencial.
- Las insignias de cursos individuales no son credenciales generales de finalización de una ruta.
- No inferir que una invitación a reclamar equivale a una credencial reclamada, publicada o verificada.
- Separar la descripción formativa del curso de lo que la evidencia permite acreditar.

## Navegación y rutas

- Usar rutas relativas para CSS e imágenes locales, comprobadas desde la ubicación del documento.
- Enlaces públicos de GitHub Pages a páginas documentales deben apuntar a URL limpias de directorio, con barra final y sin exponer `index.html`.
- Mantener enlaces a archivos concretos con su nombre de archivo.
- Comprobar enlaces, anclas e identificadores antes de entregar.

## Reutilización y revisión

Toda ruta nueva debe consultar esta guía y las páginas ya implementadas antes de tomar decisiones estructurales o visuales. No introducir variantes de navbar, encabezados, secciones o componentes sin una razón documentada. Validar contenido, estados, rutas, accesibilidad básica y adaptación responsive.
