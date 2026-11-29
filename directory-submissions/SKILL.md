# Envíos a directorios

## Cuándo usar esta skill

- Odismar (o tú, al planear por él) quiere enviar su producto a directorios de startups, SaaS, IA o reseñas para conseguir enlaces, autoridad de dominio y descubrimiento: "enviar a directorios", "listar mi producto", "Product Hunt", "BetaList", "G2", "Capterra", "AlternativeTo", "directorios de IA", "backlinks de directorios", "lanzar en directorios".
- Para el momento más amplio del lanzamiento, usa la skill de lanzamiento. Para las páginas de destino que deben existir detrás de estos enlaces (alternativas, casos de uso, plantillas), usa la skill de SEO programático.

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Pregunta (solo si no lo sabes): ¿qué lanzas? ¿Cuándo es el día de lanzamiento? ¿Existen las páginas de destino? ¿Hay usuarios beta que puedan dejar reseñas? ¿Hay ángulo de IA o agente? ¿Integraciones actuales? ¿Tamaño de la lista de correo? ¿Autoridad de dominio y dominios de referencia actuales?

## Filosofía central

Los directorios son la **capa base** de la distribución, nunca toda la estrategia. Hacen tres cosas bien:

1. **Pasan backlinks dofollow** de sitios con alta autoridad de dominio hacia tus páginas. Esto sube tu DR y hace que todo tu sitio posicione mejor.
2. **Crean superficie de descubrimiento:** la gente que navega directorios de IA o SaaS ya está buscando comprar.
3. **Te citan los motores de IA:** ChatGPT, Claude, Perplexity y Google AI Overviews extraen mucho de directorios de alta autoridad al responder "¿cuáles son las mejores herramientas de [categoría]?". El tráfico referido por IA convierte **6-27 veces más** que el de búsqueda tradicional.

Pero los directorios solos no generarán leads significativos. Existen para pasar autoridad de enlace hacia las páginas que SÍ generan leads: galerías de plantillas, páginas de comparación, páginas de alternativas, artículos. **Construye primero las páginas de destino y luego envía a los directorios, para que la autoridad tenga dónde aterrizar.**

## Las tres reglas duras

### Regla 1: Base antes del envío

Nunca envíes a un directorio hasta que la página a la que enlazará esté viva, indexada y tenga:

- Un solo `<h1>` y jerarquía de encabezados secuencial (las páginas con jerarquía limpia tienen **2.8 veces más tasa de citación por IA**).
- Una página de precios real (incluso "gratis mientras esté en beta" cuenta; la mayoría de los directorios de nivel 1 la exige).
- Política de privacidad + términos.
- Logo en PNG + SVG + cuadrado 1024×1024 + favicon.
- 5-8 capturas reales del producto a 1920×1080 (no mockups de marketing).
- Un video demo de 60-90 segundos (los productos con video en Product Hunt reciben **2.7 veces más votos**).
- Marcado de esquema FAQ (los motores de IA ponderan mucho el JSON-LD de `FAQPage`).
- Datos estructurados: `Organization`, `Product`, `SoftwareApplication`.

### Regla 2: Páginas de destino antes que directorios

Mínimo de destinos antes de enviar nada:

- 3-5 páginas de alternativas de competidores (`/alternatives/[competitor]`), para "[competitor] alternative". Las páginas de comparación convierten al **5-15%** frente al 0.5-2% del contenido genérico.
- 3-5 páginas de casos de uso (`/for/[audiencia]` o `/use-cases/[caso]`).
- Galería de plantillas con 20+ entradas (si aplica; fue el mayor motor de crecimiento SEO de Typeform: 30,000 registros orgánicos y $3M/año de LTV).
- 1 artículo "mejores de" escrito por ti sobre tu propia categoría, con cobertura honesta de competidores.

### Regla 3: El posicionamiento varía por tipo de directorio

Nunca copies y pegues la misma descripción en todas partes. Los motores de IA penalizan el contenido duplicado y cada audiencia responde a un enfoque distinto. Consulta `references/positioning-variations.md`.

| Superficie | Lidera con | Por qué |
|---|---|---|
| Directorios de startups | **El resultado** | La audiencia son otros fundadores; les importa qué hace. |
| Directorios SaaS | **Enfoque de alternativa** | La gente busca "[competidor] alternative"; respóndeles ahí. |
| Directorios de IA | **Arquitectura IA primero** | Las audiencias de TAAFT/Futurepedia quieren herramientas de IA. |
| Directorios de agentes/MCP | **Ángulo agente/MCP** | Nicho pero de alta intención. Un foso real. |
| Directorios no-code | **Facilidad + potencia** | La audiencia valora construir rápido. |
| Directorios dev | **Profundidad técnica** | Las audiencias dev premian la sustancia técnica. |
| Sitios de reseñas B2B | **ROI + caso de uso** | Los compradores quieren resultados y casos. |

## Flujo de trabajo

### Paso 1: Evaluación de preparación (Fase 0)

Haz estas 9 preguntas. Si alguna es "no", no está listo: ayuda a construir la pieza que falta primero.

1. ¿El producto es accesible públicamente (sin muro de contraseña)?
2. ¿Hay página de precios (incluso "gratis en beta")?
3. ¿Privacidad + términos en vivo?
4. ¿Logo en PNG + SVG + cuadrado + favicon?
5. ¿5-8 capturas reales + video demo de 60-90 s?
6. ¿Páginas listas para GEO (un H1, jerarquía secuencial, esquema FAQ, datos estructurados)?
7. ¿Al menos 3 páginas de alternativas y 3 de casos de uso vivas e indexadas?
8. ¿Galería de plantillas o lead magnet (si aplica a la categoría)?
9. ¿Al menos 20 usuarios beta que puedan dejar una reseña en G2?

Un "no" en 1-7 es un bloqueo duro. Un "no" en 8-9 es un bloqueo blando: puedes lanzar, pero perderás valor de reseñas.

### Paso 2: Elige los niveles

| Nivel | Cuándo | Ejemplos | Cantidad típica |
|---|---|---|---|
| **1 — Lanzamiento insignia** | Solo la semana de lanzamiento | Product Hunt (ancla), BetaList, HN Show HN, Fazier, DevHunt | ~15 |
| **2 — Startup / SaaS** | Semana 1 + continuo | AlternativeTo, SaaSHub, G2, Capterra, F6S, SourceForge | ~50 |
| **3 — Directorios de IA** | Semanas 1-3 | TAAFT, Futurepedia, Toolify, Future Tools, AIStage | ~40 |
| **4 — Registros de agente/MCP** | Semanas 1-3 (si hay MCP) | Glama, APITracker, LF MCP Registry, AI Agents List | ~10 |
| **5 — Directorios no-code** | Semanas 1-3 (si es no-code) | NoCodeFinder, No Code MBA, MakerPad | ~8 |
| **6 — Listados "mejores de"** | Contacto continuo | Contacto en frío a artículos con DR 40+ | ~10 inclusiones |
| **7 — Marketplaces de integración** | Cuando salgan integraciones | Zapier, HubSpot, Slack, Notion | ~5 |
| **8 — Plataformas de perfil y contenido** | Continuo | GitHub, Dev.to, Substack, Behance | ~50 |
| **9 — Directorios de negocio local** | Continuo (si aplica) | Manta, Hotfrog, Locanto, MerchantCircle | ~20 |
| **10 — Foros y comunidades** | Continuo (participa primero) | Indie Hackers, GrowthHackers, Designer News | ~13 |
| **11 — Notas de prensa y artículos** | Lanzamiento + hitos | PRLog, PR.com, Feedspot | ~25 |
| **12 — Marcadores sociales** | Continuo | Scoop.it, Diigo, Pearltrees | ~5 |
| **13 — Directorios verticales de nicho** | Cuando el vertical encaje | Justia (legal), Porch (hogar), etc. | ~20 |

**Regla de triaje:** solo envía donde el producto encaje de verdad. Forzar un listado en la categoría incorrecta quema la ventaja del primer envío y los moderadores lo rechazan.

### Paso 3: Prepara variantes de activos

Para cada nivel, prepara una variante de descripción distinta:

- **Tagline** de menos de 10 palabras.
- **Descripción corta** de 60 caracteres.
- **Descripción larga** de 150 palabras.
- **5-8 etiquetas de categoría.**
- **Logo** y **capturas** + URL del video demo.
- **Historia del fundador** (2-3 frases).

No copies la misma descripción larga en cada directorio: varía la primera frase, el énfasis de funciones y el enfoque de audiencia por nivel.

### Paso 4: Envía por lotes

Lleva un registro en una hoja de cálculo (Google Sheets): fecha, URL del listado, estado, notas del moderador. Trabaja por lotes; 2-3 horas por lote es realista.

Por envío: copia la variante de posicionamiento del nivel, rellena el formulario, sube los activos, envía, registra y, una vez en vivo, verifica que el backlink exista y sea dofollow.

## Product Hunt a fondo (el evento ancla)

Product Hunt es el envío de mayor impacto y también el más fácil de desperdiciar. El algoritmo de 2026 pondera **la calidad de los comentarios** más que los votos: una publicación con 50 votos + 30 comentarios genuinos supera a una con 200 votos + 5 comentarios. **El 80% de los lanzamientos fallidos** fallan por lanzar sin audiencia cálida o por pedir votos en lugar de comentarios.

### Cronograma de preparación de 3 semanas

- **Día -21 a -14:** calienta la cuenta: vota y comenta con criterio en 3 lanzamientos al día; sigue a más de 100 makers activos.
- **Día -14:** crea la página "Upcoming" en PH y recoge suscriptores de "avísame en el lanzamiento".
- **Día -10:** (opcional) reserva un hunter. No pagues en efectivo: intercambia una función, una mención o una intro.
- **Día -7:** prepara los activos del día de lanzamiento (imágenes 1270×760, tagline, descripción de 260 caracteres, primer comentario tuyo y de un cliente).
- **Día -3:** calienta la lista de correo ("Lanzamos el martes. Esto es lo que pasará. Responde si quieres un aviso").
- **Día -1:** verificación final: el producto funciona en incógnito, el video se reproduce, el CTA lleva al registro, la vista previa se ve bien.

### Ejecución el día del lanzamiento

- **Lanza a las 12:01 AM hora del Pacífico.** Solo martes, miércoles o jueves: los lanzamientos de fin de semana reciben 60-70% menos tráfico.
- **Las primeras 2 horas lo son todo:** necesitas 50+ apoyos en las primeras 2 horas para activar la distribución algorítmica.
- **Publica tú el primer comentario** con la historia: por qué lo construiste, qué es distinto, qué probar primero.
- **Responde a cada comentario** en menos de 30 minutos.
- **Comparte el enlace en:** X, LinkedIn, comunidades, lista de correo, Indie Hackers, mensajes a usuarios avanzados.
- **Nunca pidas votos.** Pide **comentarios**: "Me encantaría tu opinión honesta sobre el posicionamiento" convierte 3 veces mejor y no activa los filtros anti-manipulación.
- **No escribas a desconocidos:** la comunidad lo marca y los moderadores ocultan la publicación.

### Post-lanzamiento

- Escribe un artículo de recapitulación con números y lecciones (honesto, no presumido) el día 2.
- Publícalo en Indie Hackers y r/SaaS (donde la promoción está permitida).
- Solo envía a Show HN si tienes un ángulo técnico que compartir.

## Manual de reseñas (G2 / Capterra / TrustRadius)

Los listados de G2 y Capterra **no valen nada sin reseñas**. 10 reseñas es el umbral mágico para aparecer en el Grid. Ejecuta el protocolo 10-en-30 durante el mes de lanzamiento:

1. **Día 1:** identifica 20 usuarios que hayan completado una acción significativa con el producto.
2. **Envía a cada uno un correo personal** con la URL directa de la reseña (reduce la fricción ~70%).
3. **Ofrece un agradecimiento modesto.** G2 y TrustRadius permiten incentivos pequeños como una tarjeta de regalo de $25.
4. **Haz un solo seguimiento** a los 5 días. No más: se vuelve molesto.
5. **Objetivo:** 50% de conversión → 10 reseñas de 20 peticiones.

### Plazos críticos

- **Informes de verano de G2:** corte ~28 de abril. Planifica las reseñas para antes.
- **Informes de otoño de G2:** corte ~28 de julio.

### Insignias y planes de pago

- La insignia **"Users Love Us"** sigue siendo gratis: requiere 20 reseñas con media de 4.0+.
- Los badges de Grid, Momentum e Index requieren un plan de pago de G2 ($2,999+/año). **No gastes en G2 de pago en el primer año.**

## Estrategia de páginas de destino

### 1. Páginas de alternativas (mayor ROI)

Una página por competidor principal (`/alternatives/[competidor]`): tabla honesta de comparación, "cuándo elegir X antes que nosotros", "cuándo elegirnos antes que X", comparación de precios, 3-5 ejemplos de casos de uso, FAQ con esquema. **Sé honesto:** los motores de IA cruzan las afirmaciones y degradan las páginas que mienten.

### 2. Páginas de casos de uso

Una página por cada perfil de cliente (`/for/[audiencia]`, `/use-cases/[caso]`).

### 3. Galería de plantillas (si aplica)

Una página indexable por plantilla en `/templates/[slug]`: H1 con la palabra clave, descripción de 150+ palabras, captura, "cuándo usarla", CTA. Objetivo realista: 100 plantillas al día 30, 300 al día 90.

### 4. Listados "mejores de" escritos por ti

Escribe roundups honestos de tu categoría (`/blog/best-[category]-tools-2026`) con tu producto + 10 competidores con reseñas reales. Posicionan para consultas de categoría y sirven como referencias canónicas que citan los motores de IA.

### 5. Páginas de integración

Cada integración = una página en `/integrations/[socio]`. Zapier obtiene ~2.6M de visitas orgánicas mensuales de páginas de integración (~15% de su tráfico orgánico total).

## GEO (optimización para motores generativos)

En 2026, el 30-50% de las consultas "investiga una herramienta" ocurren dentro de ChatGPT, Claude, Perplexity o Google AI Overviews sin tocar una página de búsqueda tradicional.

### Tácticas para que te citen

1. Un H1 por página, jerarquía secuencial (2.8 veces más tasa de citación).
2. Contenido denso y factual con estadísticas citables.
3. Esquema FAQ en cada página de llegada.
4. Tablas de comparación (extraíbles y estructuradas).
5. Párrafo explícito de "qué es" en las primeras 100 palabras.
6. Menciones genuinas en Reddit y Hacker News (Claude y Perplexity los indexan mucho).
7. Publica investigación original ("Analizamos 10,000 [cosas] y encontramos X").
8. Reclama Crunchbase, la página de empresa en LinkedIn y la entrada de Wikidata.
9. Si aplica, listados en registros MCP con buenas calificaciones (Glama en particular).

### Medición

Comprueba cada mes manualmente: pregunta a ChatGPT, Claude y Perplexity "¿cuáles son las mejores herramientas de [categoría]?" y registra dónde aparece el producto.

## Comunidad y distribución continua

### Reddit (regla 90/10)

El 90% de la actividad debe ser genuinamente útil; solo el 10% promocional. Violarla te hace shadowban.

**Subs de valor:** r/SideProject (anuncios de lanzamiento bienvenidos), r/SaaS (hilos "Share Your SaaS"), r/startups (Feedback Friday), r/Entrepreneur (hilo semanal de promo), r/nocode, r/IndieHackers, r/alphaandbetausers.

**Qué funciona:** números reales, capturas, estructura "qué probé / qué pasó / qué haría distinto". **Qué falla:** hype, afirmaciones vagas, "miren mi herramienta", pedir votos.

### LinkedIn (canal principal B2B)

El 80% de los leads sociales B2B vienen de LinkedIn. Cadencia: **3-5 publicaciones por semana**. Mejor rendimiento: historias personales con lección de negocio, datos originales, posturas contrarias, carruseles de 8-12 diapositivas.

### X / Twitter, Indie Hackers, Dev.to

Hilos de construcción en público, actualizaciones semanales honestas (incluso con cero ingresos), comentar 10 veces más de lo que publicas, y cada artículo técnico sustancial = backlink dofollow + alcance dev.

## KPIs y seguimiento

| Métrica | Día 0 | Objetivo día 30 | Objetivo día 90 |
|---|---|---|---|
| Domain Rating (DR) | 0 | 20 | 30+ |
| Dominios de referencia | 0 | 30 | 80+ |
| Páginas indexadas | — | 50 | 200+ |
| Clics orgánicos/día | 0 | 30 | 200+ |
| Listados en directorios en vivo | 0 | 50 | 70+ |
| Reseñas G2 | 0 | 10 | 25 |
| Reseñas Capterra | 0 | 5 | 15 |
| Citaciones por IA (revisión manual) | 0 | 3 | 15+ |
| Registros por referidos de directorios | 0 | 50 | 300 |
| Registros por páginas de alternativas | 0 | 20 | 300 |

## Qué NO hacer

1. **No pagues servicios de envío a directorios** ($60-200). Son gratis: es una tarde de copiar y pegar.
2. **No envíes a directorios spam** (DR menor de 10, sin tráfico, sin calidad editorial). Diluyen tu perfil de enlaces y Google puede penalizarte.
3. **No envíes con el posicionamiento incorrecto.** Relee la tabla por nivel.
4. **No trates los directorios como todo tu GTM.** Son la base; el contenido, la comunidad y las reseñas son lo que convierte.
5. **No omitas las reseñas en G2/Capterra.** Los listados sin reseñas están muertos.
6. **No pidas votos en Product Hunt.** El algoritmo de 2026 lo penaliza. Pide **comentarios**.
7. **No modifiques listados viejos cada semana.** Envía una vez, revisa cada trimestre.
8. **No envíes antes de que exista la página de destino.**
9. **No dupliques descripciones entre directorios.**
10. **No mientas en las páginas de comparación.**
11. **No te obsesiones con el pico del día de lanzamiento.** El flywheel son plantillas + alternativas + reseñas + contenido continuo.
12. **No olvides Crunchbase, LinkedIn y Wikidata.** Alimentan los corpus de entrenamiento de IA.

## Formato de entrega

Cuando te pidan un plan de directorios, entrega:

1. **Evaluación de preparación:** qué falta de la Fase 0 y qué bloquea el envío.
2. **Selección de niveles:** qué niveles aplican, cuáles se omiten y por qué.
3. **Orden de envío:** lotes de semana 1, 2 y 3.
4. **Lista de páginas de destino:** qué construir primero si falta.
5. **Variantes de posicionamiento:** el texto real por nivel.
6. **Cronograma de preparación de Product Hunt** (3 semanas, con fechas si se conoce el día de lanzamiento).
7. **Plan de reseñas 10-en-30:** a quién preguntar, cuándo, cómo.
8. **Objetivos semanales:** directorios enviados, reseñas, movimiento de DR.
9. **Registro:** hoja de cálculo de seguimiento.

## Aplicación al proyecto de Odismar

- **Tinta IA es el producto que encaja aquí:** una app web de tatuajes con IA puede listarse en directorios de herramientas de IA (TAAFT, Futurepedia, Toolify), directorios de apps y Product Hunt. "El Peso Rinde Más" es un proyecto de contenido en redes, no un producto de software: no tiene sentido enviarlo a directorios de SaaS.
- **Antes de enviar Tinta IA:** verifica la Fase 0 (página pública, precios o "gratis en beta", privacidad y términos, capturas reales, video demo). Si falta, constrúyelo primero con Muse.
- **Negocios locales (herrería y tatuaje en Tapachula):** el nivel 9 (directorios de negocio local) y Google Business Profile son más útiles que Product Hunt. Verifica la ficha de Google Business con Odismar antes de enviar a directorios locales.
- Nada se publica ni se envía sin su aprobación; no pagues servicios de envío ni planes de pago de directorios sin que él lo apruebe.

## Límites honestos

- Muse no puede enviar formularios de directorios por ti: cada envío requiere rellenar formularios en sitios con inicio de sesión, captchas y cuentas del usuario. Muse prepara el plan, los textos y el registro; Odismar (o el agente con navegador) ejecuta los envíos.
- Los nombres de directorios y sus reglas cambian: verifica cada directorio con `browser.search` antes de enviar, no confíes solo en esta lista.

Adaptado de la skill 'directory-submissions' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
