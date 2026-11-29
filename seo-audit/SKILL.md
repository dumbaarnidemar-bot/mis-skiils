# Auditoría SEO de un sitio

## Cuándo usar esta skill

- Odismar te pide auditar, revisar o diagnosticar el SEO de un sitio web.
- Menciona "auditoría SEO", "SEO técnico", "por qué no posiciono", "problemas de SEO", "revisar meta tags", "cayó el tráfico", "perdí posiciones", "no aparezco en Google", "velocidad de la página", "Core Web Vitals", "errores de rastreo" o "problemas de indexación".
- Dice algo vago como "mi SEO está mal" o "ayúdame con el SEO": empieza con una auditoría antes de proponer cambios.
- No la uses para crear páginas a escala (eso es programmatic-seo), para datos estructurados (schema) ni para buscadores de IA (ai-seo).

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte para esta tarea.
- Pregunta: ¿qué tipo de sitio es (blog, tienda, negocio local, web de app)?, ¿cuál es el objetivo (ventas, tráfico, contactos)?, ¿qué páginas o palabras clave importan más?, ¿hubo cambios o migraciones recientes?
- Si el sitio es de Odismar, recuerda: "El Peso Rinde Más" es educación financiera general en español, sin rostro, y nada se publica sin su aprobación. No inventes cifras ni prometas posiciones en Google.

## Límites honestos de Muse

- Muse puede leer páginas reales con `browser.open`, verificar títulos, meta descripciones, encabezados, enlaces y contenido visible, y buscar en la web con `browser.search`.
- Muse NO tiene acceso a Google Search Console, Google Analytics ni a crawlers de pago (Screaming Frog, Ahrefs, Semrush). No inventes datos de tráfico, posiciones ni errores de rastreo: si no puedes verificarlo, dilo y pide a Odismar que te pase una captura o un export.
- Las herramientas de pago solo se usan si Odismar aprueba el costo antes. Los chequeos gratuitos (PageSpeed Insights, Rich Results Test, validador de schema.org) los puedes consultar en el navegador, pero no puedes rellenar formularios por él sin su aprobación.
- Ojo con el schema: `browser.open` no ve el JSON-LD inyectado por JavaScript (muchos plugins lo cargan así). No digas "no hay schema" solo porque no lo viste en el texto: verifica con la Rich Results Test de Google (https://search.google.com/test/rich-results) o pide una captura del código fuente.

## Orden de prioridades

Audita en este orden, de lo que bloquea a lo que mejora:

1. **Rastreabilidad e indexación**: ¿Google puede encontrar e indexar las páginas?
2. **Bases técnicas**: ¿el sitio es rápido y funciona en móvil?
3. **SEO on-page**: ¿títulos, metas y encabezados están optimizados?
4. **Calidad del contenido**: ¿merece posicionar?
5. **Autoridad y enlaces**: ¿tiene credibilidad?

## Auditoría técnica

### Rastreabilidad

- **robots.txt**: busca bloqueos accidentales de páginas importantes y verifica que referencie el sitemap.
- **Sitemap XML**: debe existir, ser accesible, contener solo URLs canónicas e indexables y actualizarse con regularidad.
- **Arquitectura**: las páginas importantes deben estar a 3 clics o menos de la página principal; no debe haber páginas huérfanas (sin ningún enlace interno).
- **Presupuesto de rastreo** (sitios grandes): controla URLs con parámetros, navegación por facetas, scroll infinito sin paginación y sesiones en la URL.

### Indexación

- Comprueba con `browser.search` una búsqueda `site:dominio.com` para ver qué páginas aparecen indexadas y compárala con las que deberían estarlo.
- Busca: etiquetas `noindex` en páginas importantes, canónicos que apuntan en dirección equivocada, cadenas o bucles de redirección, soft 404 y contenido duplicado sin canónico.
- **Canonicalización**: cada página debe tener su canónico autorreferencial; HTTPS consistente; www o sin www consistente; misma política de barra final en todo el sitio.

### Velocidad y Core Web Vitals

- Umbrales de Google: LCP (carga del contenido principal) menor de 2,5 s; INP (respuesta a la interacción) menor de 200 ms; CLS (estabilidad visual) menor de 0,1.
- Revisa: tiempo de respuesta del servidor, optimización de imágenes (tamaño, formato WebP, lazy loading), JavaScript y CSS, caché, CDN y carga de fuentes.
- Herramientas gratuitas: PageSpeed Insights y WebPageTest.

### Móvil, seguridad y URLs

- Diseño responsive (no un sitio `m.` separado), botones con tamaño táctil suficiente, viewport configurado, sin desplazamiento horizontal y el mismo contenido que en escritorio.
- HTTPS en todo el sitio, certificado válido, sin contenido mixto y redirección de HTTP a HTTPS.
- URLs legibles y descriptivas, con la palabra clave donde suene natural, en minúsculas y separadas por guiones, sin parámetros innecesarios.

## SEO internacional (solo si aplica)

- **Hreflang**: cada página debe incluirse a sí misma en el conjunto; los enlaces deben ser recíprocos (si A apunta a B, B debe apuntar a A); códigos válidos ISO 639-1 + ISO 3166-1 (por ejemplo `es-MX`, nunca `es-MX` mal escrito ni `en-UK`, que es `en-GB`); incluye `x-default` como alternativa de reserva.
- **Canónicos multilingües**: cada idioma se autocanonicaliza; nunca hagas que una versión en español apunte con canónico a la versión en inglés, porque eso suprime la versión en español.
- **Estructura de URL**: prefiere subdirectorios (`/es/`, `/en/`); evita parámetros (`?lang=es`) y redirecciones por IP o idioma del navegador (Googlebot no envía `Accept-Language`).
- **Contenido por idioma**: traduce todo el contenido principal, no solo el menú; no crees versiones de idioma que no puedas hacer realmente útiles, porque las páginas pobres bajan la calidad de todo el sitio.

## Auditoría on-page

### Títulos y meta descripciones

- Título único por página, palabra clave principal cerca del inicio, 50-60 caracteres, atractivo y con la marca al final.
- Meta descripción única, 150-160 caracteres, con la palabra clave, una propuesta de valor clara y una llamada a la acción.
- Problemas habituales: duplicados, demasiado largos (se cortan en la SERP), demasiado cortos, relleno de palabras clave o ausencia total.

### Encabezados y contenido

- Un solo H1 por página, con la palabra clave principal; jerarquía lógica H1 → H2 → H3, sin saltar niveles ni usar encabezados solo para dar estilo.
- Palabra clave en las primeras 100 palabras, términos relacionados de forma natural, profundidad suficiente para el tema y respuesta a la intención de búsqueda.
- Contenido pobre: páginas con poco contenido único, páginas de etiquetas o categorías sin valor, páginas puerta y duplicados.

### Imágenes y enlaces internos

- Nombres de archivo descriptivos, texto `alt` en todas las imágenes, archivos comprimidos, formatos modernos (WebP), lazy loading e imágenes responsive.
- Páginas importantes bien enlazadas, texto de anclaje descriptivo ("nuestra guía de presupuesto" y no "haz clic aquí"), sin enlaces internos rotos y sin páginas huérfanas.

### Palabras clave y canibalización

- Una palabra clave principal por página, con título, H1 y URL alineados; el contenido debe satisfacer la intención de búsqueda.
- Revisa que dos páginas no compitan por la misma palabra clave (canibalización) y que no haya huecos grandes de cobertura en los temas clave.

## Calidad del contenido (E-E-A-T)

- **Experiencia**: experiencia de primera mano, ejemplos reales, datos propios.
- **Pericia**: autor visible con credenciales, información precisa y con fuentes.
- **Autoridad**: reconocimiento en el tema, citas de otros.
- **Confianza**: información precisa, datos de contacto visibles, política de privacidad y HTTPS.
- El contenido debe cubrir el tema a fondo, responder las preguntas siguientes que se hará el lector y estar actualizado. Para finanzas personales: educación general, nunca asesoría personal ni promesas de ganancias.

## Problemas habituales por tipo de sitio

- **Blog o contenido**: contenido desactualizado, canibalización de palabras clave, sin clusters temáticos, mal enlazado interno y sin páginas de autor.
- **Negocio local** (herrería o tatuaje en Tapachula): datos NAP (nombre, dirección, teléfono) inconsistentes, sin schema LocalBusiness, sin perfil de Google Business optimizado y sin páginas por ubicación o servicio.
- **Tienda**: categorías pobres, descripciones de producto duplicadas, sin schema de producto y navegación por facetas que genera duplicados.
- **SaaS o app web**: páginas de producto pobres, blog desconectado del producto, sin páginas de comparación y sin glosario educativo.

## Formato del informe

Entrega el informe así:

1. **Resumen ejecutivo**: salud general, los 3-5 problemas prioritarios y las victorias rápidas.
2. **Hallazgos técnicos, on-page y de contenido**: para cada uno, problema, impacto (alto/medio/bajo), evidencia (cómo lo encontraste, con la URL y lo que viste), solución concreta y prioridad.
3. **Plan de acción priorizado**: primero los bloqueos de indexación, luego las mejoras de alto impacto, luego las victorias rápidas y por último las recomendaciones a largo plazo.
4. **Qué no pudiste verificar**: lista lo que requiere Search Console, Analytics o una herramienta de pago, y qué necesita Odismar para dártelo.

## Estilo de escritura

- Evita los tics típicos de texto generado por IA: no abuses de la raya larga (—), ni de verbos como "aprovechar" o "profundizar" en cada frase. Escribe como habla Odismar: directo, claro y práctico.
- Cada recomendación debe ser concreta y comprobable ("acorta el título de X a menos de 60 caracteres" y no "mejora los títulos").

## Skills relacionadas

- **ai-seo**: optimizar para respuestas de IA y AI Overviews.
- **programmatic-seo**: crear páginas SEO a escala.
- **site-architecture**: jerarquía, navegación y URLs.
- **schema**: datos estructurados.

Adaptado de la skill 'seo-audit' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
