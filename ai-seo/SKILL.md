# Optimización para buscadores de IA

## Cuándo usar esta skill

- Odismar quiere aparecer en respuestas de IA: AI Overviews de Google, ChatGPT, Perplexity, Claude, Gemini o Copilot.
- Menciona "AI SEO", "AEO", "GEO", "LLMO", "optimización para respuestas de IA", "que me cite ChatGPT", "aparecer en Perplexity", "AI Overviews", "citas de IA", "visibilidad en IA", "búsqueda sin clics", "llms.txt" o "contenido legible por agentes".
- Quiere que su contenido sea citado como fuente en respuestas generadas por IA.
- No la uses para una auditoría SEO tradicional (eso es seo-audit) ni para implementar schema paso a paso (schema).

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Pregunta: ¿en qué consultas clave quiere aparecer?, ¿sabe si su marca ya aparece en respuestas de IA?, ¿qué tipo de contenido produce (blog, guías, comparaciones, páginas de producto)?, ¿tiene datos estructurados?, ¿qué competidores ya aparecen citados donde él no?
- Para Odismar: su contenido es educación financiera en español y videos cortos en Facebook, Instagram y YouTube. La IA cita sobre todo texto web estructurado, así que el trabajo aquí es convertir lo que ya explica en video en páginas o guías escritas citables. Nada se publica sin su aprobación.

## Cómo funciona la búsqueda por IA

- **SEO tradicional te hace posicionar. AI SEO te hace ser citado.** Una página bien estructurada puede ser citada aunque esté en la página 2 o 3 de Google: la IA elige fuentes por calidad, estructura y relevancia, no solo por posición.
- Datos orientativos del estudio GEO de Princeton (KDD 2024): los AI Overviews aparecen en ~45% de las búsquedas de Google; las marcas tienen 6,5 veces más probabilidad de ser citadas a través de fuentes de terceros que desde su propio dominio; el contenido optimizado se cita unas 3 veces más.
- **Google dice** (guía oficial de optimización para funciones de IA): no se necesita marcado ni archivos especiales para AI Overviews o AI Mode; no escribas contenido aparte "para la IA" (eso arriesga la política de abuso de contenido a escala); el contenido útil, fiable y centrado en personas gana igual que en la búsqueda normal.
- **Otros motores (ChatGPT, Claude, Perplexity) sí premian** la estructura extraíble: bloques de respuesta, FAQs, tablas de comparación, `llms.txt` y archivos legibles por máquina. Esa estructura no perjudica a Google: es simplemente buena organización del contenido.
- **Fan-out de consultas**: Google no responde solo a la consulta escrita, genera varias consultas relacionadas por debajo y sintetiza entre todas. Cubre el tema completo (cluster temático) en lugar de una página por palabra clave.

## Auditoría de visibilidad en IA

### Paso 1: comprueba las respuestas de IA para tus consultas clave

Prueba 10-20 consultas importantes en Google (AI Overview), ChatGPT y Perplexity y registra en una tabla: consulta, ¿hay AI Overview?, ¿te citan?, ¿a qué competidores citan y con qué página?

Tipos de consulta a probar:

- "¿Qué es [tu categoría de producto]?"
- "Mejor [categoría] para [caso de uso]"
- "[Tu marca] vs [competidor]"
- "Cómo [problema que resuelves]"
- "Precios de [categoría]"

Muse puede hacer estas comprobaciones con `browser.search` y `browser.open` sobre las páginas citadas. No puede entrar a cuentas de ChatGPT o Perplexity: si hace falta, pide a Odismar que pegue la respuesta que ve o una captura.

### Paso 2: analiza por qué citan al competidor y no a ti

- **Estructura**: ¿su contenido es más extraíble (definiciones, tablas, pasos)?
- **Autoridad**: ¿tiene más citas, estadísticas o citas de expertos?
- **Frescura**: ¿su contenido está actualizado más recientemente?
- **Schema**: ¿tiene datos estructurados que tú no tienes?
- **Presencia de terceros**: ¿lo citan desde Wikipedia, Reddit o sitios de reseñas?

### Paso 3: revisa si tu contenido es extraíble

Para cada página prioritaria verifica: definición clara en el primer párrafo; bloques de respuesta autocontenidos (que funcionen sin el contexto que los rodea); estadísticas con fuente; tablas de comparación para consultas "X vs Y"; sección FAQ con preguntas en lenguaje natural; schema (FAQ, HowTo, Article, Product); autor con nombre y credenciales; fecha de última actualización visible (menos de 6 meses); encabezados que coinciden con cómo la gente formula la pregunta.

### Paso 4: verifica el acceso de los bots de IA

Revisa el `robots.txt` del sitio con `browser.open`. Estos bots deben estar permitidos si quieres que te citen:

- **GPTBot** y **ChatGPT-User**: OpenAI (ChatGPT)
- **PerplexityBot**: Perplexity
- **ClaudeBot** y **anthropic-ai**: Anthropic (Claude)
- **Google-Extended**: Gemini y AI Overviews
- **Bingbot**: Copilot (vía Bing)

Si están bloqueados, es una decisión de negocio: bloquear impide que entrenen con tu contenido, pero también impide que te citen. Un punto medio es bloquear solo crawlers de entrenamiento como **CCBot** (Common Crawl) y permitir los de búsqueda y cita.

## Estrategia: los tres pilares

### Pilar 1: estructura, que el contenido sea extraíble

La IA extrae pasajes, no páginas. Cada afirmación clave debe funcionar como una frase independiente.

- **Bloque de definición** para consultas "¿Qué es X?": una definición de 1 frase, luego 1-2 frases de contexto.
- **Bloque paso a paso** para "Cómo hacer X": lista numerada con pasos claros.
- **Tabla de comparación** para "X vs Y": las tablas superan a la prosa en comparaciones.
- **Bloques pros/contras, FAQ y estadísticas** con fuente citada.
- Reglas: responde directo al inicio de cada sección (no entierres la respuesta); pasajes clave de 40-60 palabras (óptimo para extraer); encabezados H2/H3 que coincidan con la forma en que la gente pregunta; un párrafo, una idea.

### Pilar 2: autoridad, que el contenido sea citable

El estudio GEO de Princeton ordenó los métodos por aumento de visibilidad:

| Método | Aumento | Cómo aplicarlo |
|--------|:-------:|---------------|
| Citar fuentes | +40% | Referencias con enlaces a fuentes autorizadas |
| Añadir estadísticas | +37% | Números concretos con fuente y fecha |
| Añadir citas de expertos | +30% | Cita con nombre, cargo y organización |
| Tono con autoridad | +25% | Escribe con pericia demostrada, no con marketing |
| Mejorar claridad | +20% | Simplifica conceptos complejos |
| Términos técnicos | +18% | Vocabulario propio del tema |
| **Relleno de palabras clave** | **-10%** | **Perjudica activamente la visibilidad en IA** |

Mejor combinación: fluidez + estadísticas. Los sitios con poca autoridad se benefician aún más (hasta +115% con citas).

- **Estadísticas y datos**: cita la investigación original, no resúmenes; pon fecha a cada estadística; los datos propios superan a los agregados.
- **Atribución a expertos**: autor con nombre y credenciales, citas de expertos y formato "Según [fuente]...".
- **Frescura**: muestra "Última actualización: [fecha]" y revisa el contenido cada trimestre como mínimo en temas competidos.
- **E-E-A-T**: experiencia de primera mano, información específica y detallada, fuentes transparentes. Para finanzas: educación general verificable, nunca asesoría personal ni promesas de ganancias.

### Pilar 3: presencia, estar donde mira la IA

La IA no solo cita tu web: cita donde apareces. Las fuentes de terceros pesan más que tu propio dominio (Wikipedia representa ~7,8% de las citas de ChatGPT; Reddit ~1,8%).

- Mantén actualizados tus perfiles en sitios de reseñas y directorios relevantes.
- Participa de forma auténtica en comunidades (Reddit, foros) y responde preguntas en Quora con profundidad.
- Busca aparecer en artículos de comparación y recopilatorios del sector.
- Crea contenido en YouTube para consultas "cómo hacer": Google AI Overviews cita YouTube con frecuencia, y Odismar ya publica Shorts.

## Archivos legibles por máquina para agentes de IA

Google dice que no son necesarios para AI Overviews, pero los motores que no son Google y los agentes de compra autónomos sí los aprovechan. No perjudican a Google.

- **`/pricing.md` o `/pricing.txt`**: precios estructurados por plan, con límites y qué incluye cada nivel, en unidades consistentes. Sin precios escondidos detrás de "contacta con ventas" o de JavaScript: si el agente no puede leer el precio, recomienda a un competidor.
- **`/llms.txt`**: resumen de qué hace el producto, para quién es y enlaces a las páginas clave (incluido el precio). Ver https://llmstxt.org.
- **`/okf/` (Open Knowledge Format)**: formato markdown de Google (junio 2026) para representar el contenido del sitio como archivos enlazados legibles por agentes. Sin señal confirmada de posicionamiento hoy: trátalo como registro temprano, igual que schema.org en sus inicios. No lo priorices sobre el contenido y el schema.
- **Schema**: Article/BlogPosting, HowTo, FAQPage, Product, ItemList (comparaciones), Review/AggregateRating y Organization. El contenido con schema muestra 30-40% más visibilidad en motores que no son Google. La implementación detallada está en la skill **schema**.

## Contenido que más se cita

| Tipo de contenido | Parte de las citas | Por qué lo cita la IA |
|-------------------|-------------------:|----------------------|
| Artículos de comparación | ~33% | Estructurados, equilibrados, alta intención |
| Guías definitivas | ~15% | Completas y con autoridad |
| Investigación o datos propios | ~12% | Estadísticas únicas y citables |
| Listas "mejores de" | ~10% | Estructura clara, muchas entidades |
| Páginas de producto | ~10% | Detalles concretos extraíbles |
| Guías paso a paso | ~8% | Estructura de pasos |
| Opinión o análisis experto | ~10% | Perspectiva citable |

Rinden mal: publicaciones genéricas sin estructura, páginas pobres con texto de marketing, contenido con acceso restringido (la IA no puede leerlo), contenido sin fecha ni autor, y contenido solo en PDF.

## Agentes autónomos: prepara el sitio para que lo lean

Los agentes acceden al sitio con renderizado visual, inspección del DOM y el árbol de accesibilidad (lo mismo que usan las tecnologías de apoyo).

- Que el contenido importante se vea sin que tengan que terminar de cargar varios frameworks de JavaScript: si la página está en blanco hasta que cargue todo, el agente ve blanco.
- HTML semántico: `<main>`, `<nav>`, `<article>`, `<button>`, jerarquía de encabezados correcta y `alt` en las imágenes.
- Cada elemento interactivo etiquetado; ARIA solo cuando el HTML nativo no basta.
- Precios, especificaciones y contacto en páginas públicas e indexables.

## Seguimiento de visibilidad en IA

- **Qué medir**: presencia en AI Overviews, tasa de citas de tu marca, cuota de voz en IA frente a competidores, sentimiento de cómo te describe la IA y qué páginas tuyas se citan.
- **Herramientas de pago** (avisa del costo y pide aprobación antes): Otterly AI, Peec AI, ZipTie, LLMrefs. Muse no tiene acceso directo a ellas.
- **Seguimiento manual sin herramientas**: cada mes, toma tus 20 consultas principales, pásalas por ChatGPT, Perplexity y Google, registra si te citan, quién te cita y con qué página, y guárdalo en una hoja (Google Sheets) para ver la evolución mes a mes.
- Google no ofrece informes de Search Console específicos para IA: usa los informes estándar (Rendimiento, Cobertura, Core Web Vitals).

## Qué NO hacer

1. Escribir contenido aparte "para la IA": el mismo contenido debe servir a personas y a IA; las variantes a escala arriesgan la política de spam de contenido a escala.
2. Trocear las páginas en fragmentos para la IA: usa párrafos y encabezados normales.
3. Generar contenido a escala para manipular el ranking.
4. Fabricar menciones o hacer spam en Reddit o Wikipedia para ganar visibilidad.
5. Bloquear los bots de IA si quieres que te citen.
6. Esconder el contenido principal detrás de JavaScript que no se renderiza.
7. Saltarse los fundamentos E-E-A-T.
8. Esconder precios detrás de "contacta con ventas" o páginas que solo se renderizan con JavaScript.

## Errores habituales

- Ignorar la búsqueda por IA por completo.
- Tratar el AI SEO como algo separado del SEO: el buen SEO tradicional es la base; el AI SEO añade estructura y autoridad encima.
- Escribir para la IA y no para las personas.
- Contenido sin fecha de actualización.
- Poner todo el contenido tras un registro.
- Ignorar la presencia en terceros.
- No usar datos estructurados.
- Relleno de palabras clave (reduce la visibilidad en IA un 10%).
- No medir: revisa la visibilidad en IA al menos una vez al mes.

## Skills relacionadas

- **seo-audit**: auditoría SEO tradicional.
- **schema**: datos estructurados que ayudan a la IA a entender el contenido.
- **competitors**: páginas de comparación que se citan mucho.
- **programmatic-seo**: páginas SEO a escala.

Adaptado de la skill 'ai-seo' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
