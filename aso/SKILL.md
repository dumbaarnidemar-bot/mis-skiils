# Optimización de ficha en tiendas de apps (ASO)

## Cuándo usar esta skill

- Odismar quiere auditar u optimizar una ficha de App Store o Google Play.
- Menciona "auditoría ASO", "optimización de App Store", "optimizar mi ficha de app", "mejorar la visibilidad de mi app", "ranking en la tienda", "por qué no descargan mi app", "mejorar la conversión de mi app", "palabras clave para la app" o "comparar mi app con competidores".
- Comparte una URL de App Store o Google Play y quiere mejorarla.
- Nota para Odismar: decidió NO lanzar su app Tinta IA en Play Store por ahora. Esta skill se adapta en general: úsala para auditar apps de competidores, para preparar la ficha cuando decida lanzar, o para cualquier otra app que te pida. No asumas que va a publicar en una tienda.

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Pregunta: ¿cuál es la URL de la tienda?, ¿es tu app o la de un competidor?, ¿en qué categoría compite?, ¿tienes URLs de competidores para comparar?, ¿te centras en visibilidad en búsqueda, en conversión o en ambas?, ¿tienes acceso a los datos de App Store Connect o Google Play Console?
- Si no hay lanzamiento previsto, di qué parte del trabajo es preparación (textos, capturas, palabras clave) y qué parte solo se puede hacer con la ficha ya publicada.

## Límites honestos de Muse

- Muse puede leer la página pública de la tienda con `browser.open` y buscar la app con `browser.search`, pero las tiendas se renderizan en el cliente y la lectura puede salir incompleta: anota los huecos y trabaja con lo disponible, o pide a Odismar que pegue los campos que falten.
- Muse no puede tomar capturas de la ficha ni extraer imágenes de las capturas de pantalla de la tienda: si necesitas evaluar lo visual, pide a Odismar una captura de pantalla de la ficha.
- Muse no tiene acceso a herramientas ASO de pago (volumen de búsqueda de palabras clave, posiciones exactas en la tienda): anota lo que no se puede evaluar sin ellas y pide aprobación antes de usar una herramienta de pago.

## Fase 1: identifica la tienda y lee la ficha

### Detecta el tipo de tienda por la URL

- Apple: `apps.apple.com/{país}/app/{nombre}/id{dígitos}`
- Google: `play.google.com/store/apps/details?id={paquete}`

Si te dan el nombre de la app y no la URL, busca en la web `site:apps.apple.com "{nombre de la app}"` o `site:play.google.com "{nombre de la app}"`.

### Campos que debes extraer

**Apple App Store:**

- Nombre (título, límite de 30 caracteres) y subtítulo (30 caracteres).
- Descripción larga (no se indexa para búsqueda, pero importa para convertir).
- Texto promocional (170 caracteres, se puede actualizar sin lanzar una versión nueva).
- Categoría (principal y secundaria), capturas (cantidad, orden, texto), video de vista previa, valoración (media y cantidad), reseñas recientes visibles, precio y compras dentro de la app, nombre del desarrollador, última actualización, notas de la versión, clasificación de edad, tamaño, idiomas e eventos dentro de la app.

**Google Play:**

- Nombre (30 caracteres), descripción corta (80 caracteres) y descripción completa (4.000 caracteres, SÍ se indexa para búsqueda).
- Categoría y etiquetas, gráfico de función, capturas, video, valoración, reseñas recientes, precio y compras, desarrollador, última actualización, texto de novedades, rango de descargas, clasificación de contenido, sección de seguridad de datos e idiomas.

Si la lectura sale incompleta, anota los huecos. El texto promocional de Apple a menudo no se distingue de la descripción en el HTML: si no puedes confirmarlo, anótalo y recomienda verificarlo en App Store Connect.

## Fase 1.5: evalúa la madurez de la marca

Antes de puntuar, clasifica la app en uno de tres niveles. Esto cambia cómo interpretas las desviaciones del ASO "de libro": una decisión deliberada de una marca conocida no es lo mismo que una oportunidad perdida de una app desconocida.

| Nivel | Señales | Ejemplos |
|-------|---------|----------|
| **Dominante** | Marca conocida por todos, más de 1M de valoraciones, top 10 en su categoría | Instagram, Uber, Spotify, WhatsApp, Netflix |
| **Establecida** | Conocida en su categoría, más de 100K valoraciones, marca reconocida | Strava, Notion, Duolingo, Calm |
| **Retadora** | Construyendo notoriedad, menos de 100K valoraciones, necesita descubrimiento por palabras clave. La mayoría de las apps están aquí. | Tu app, la mayoría de apps independientes |

Cómo afecta el nivel a la puntuación:

- **Dominante**: el título solo con la marca es válido (la marca ES la palabra clave); la descripción se puntúa por conversión, no por palabras clave; las fotos de estilo de vida valen tanto como las capturas con texto; las notas de versión genéricas con cadencia semanal son aceptables; la falta de eventos dentro de la app no es penalización en utilidades masivas.
- **Establecida**: el título con marca y 1-2 palabras clave está bien; las decisiones estratégicas de texto y visuales se interpretan a su favor; el resto se puntúa normal.
- **Retadora**: se puntúa de forma estricta contra el ASO de libro: cada carácter, captura y palabra clave importa.

Principio clave: antes de restar puntos, pregunta: "¿Es un error o una decisión con datos que yo no tengo?" Si la app tiene más de 1M de valoraciones y un equipo de ASO, asume que sus decisiones se basan en datos salvo que sean claramente erróneas.

## Fase 2: puntúa cada dimensión

Puntúa cada dimensión de 0 a 10 con los criterios de `references/scoring-criteria.md`, aplicando los ajustes de madurez de marca. Datos de referencia de conversión y valoración en `references/benchmarks.md`.

| Nº | Dimensión | Peso | Qué cubre |
|---:|-----------|-----:|-----------|
| 1 | Título y subtítulo | 20% | Uso de caracteres, palabras clave, claridad, equilibrio marca + palabra clave |
| 2 | Descripción | 15% | Primeras 3 líneas, densidad de palabras clave (Google), llamada a la acción, estructura, texto promocional |
| 3 | Recursos visuales | 25% | Cantidad, calidad y mensaje de las capturas, video, icono, gráfico de función |
| 4 | Valoraciones y reseñas | 20% | Valoración media, volumen, actualidad, respuestas del desarrollador |
| 5 | Metadatos y frescura | 10% | Categoría, actualidad de la versión, idiomas, seguridad de datos |
| 6 | Señales de conversión | 10% | Precio, transparencia de compras, prueba social, rango de descargas |

**Puntuación final** = suma ponderada, sobre 100.

| Puntuación | Nota | Significado |
|-----------:|------|-------------|
| 85-100 | A | Bien optimizada; toca probar con A/B y repetir |
| 70-84 | B | Buena base; oportunidades claras de mejora |
| 50-69 | C | Huecos importantes; las correcciones tendrán alto impacto |
| 30-49 | D | Hace falta optimización en varias dimensiones |
| 0-29 | F | La ficha necesita una renovación completa |

## Fase 3: comparación con competidores (opcional)

Si te dan URLs de competidores o te piden comparar:

1. Lee 2-3 competidores principales de la misma categoría.
2. Aplica la misma puntuación a cada uno.
3. Construye una tabla comparativa con dónde tu app es más débil o más fuerte.
4. Identifica huecos de palabras clave: términos para los que posicionan los competidores y tu app no.

Si no te dan competidores, sugiere que te pase 2-3 o busca las apps principales de la categoría.

## Fase 4: genera el informe

El informe debe incluir:

1. **Tarjeta de puntuación**: tabla con las 6 dimensiones, puntuaciones y nota.
2. **Top 3 victorias rápidas**: cambios de menos de 1 hora con mayor impacto.
3. **Hallazgos detallados**: por dimensión, con problemas y soluciones concretas.
4. **Sugerencias de palabras clave**: según el análisis del título y la descripción y los huecos frente a competidores.
5. **Recomendaciones visuales**: mejoras concretas de capturas y video.
6. **Plan de acción priorizado**: lista de cambios ordenada por impacto frente a esfuerzo.

Reglas del informe:

- Cada recomendación debe ser concreta y accionable ("Cambia el subtítulo de X a Y", no "Mejora el subtítulo").
- Incluye el número de caracteres de cada recomendación de texto.
- Marca las diferencias por plataforma (Apple vs Google) cuando apliquen.
- Anota lo que NO se puede evaluar sin herramientas de pago (volumen de búsqueda, posiciones exactas).
- Al sugerir un cambio de palabra clave, explica POR QUÉ importa esa palabra.

## Reglas por plataforma

### Apple App Store: datos clave

- Título (30 caracteres) + subtítulo (30) + campo de palabras clave (100 **bytes**, oculto) = texto indexado. El campo de palabras clave se mide en bytes, no en caracteres.
- La descripción larga NO se indexa para búsqueda: optimízala solo para conversión.
- El texto promocional (170 caracteres) NO afecta a la búsqueda.
- No repitas palabras entre título, subtítulo y campo de palabras clave (Apple indexa cada palabra una vez).
- Campo de palabras clave: comas sin espacios ("foto,editor,filtro", no "foto, editor, filtro").
- Capturas: hasta 10 por dispositivo. Las 3 primeras son visibles en la búsqueda y el 90% nunca pasa de la tercera.
- Las leyendas de las capturas se indexan desde junio de 2025.
- Eventos dentro de la app: máximo 10 publicados a la vez, máximo 31 días cada uno. Se indexan y aparecen en la búsqueda.
- Video de vista previa: hasta 3, de 15-30 s cada uno. Se reproduce silenciado: +20-40% de conversión.
- Máximo 3 solicitudes de valoración por cada 365 días.
- Apple tiene curación editorial humana: la calidad y el diseño importan más.

### Google Play: datos clave

- Título (30) + descripción corta (80) + descripción completa (4.000) = texto indexado. La descripción completa SÍ se indexa: busca una densidad natural de palabras clave del 2-3%.
- No hay campo oculto de palabras clave: todo debe estar en el texto visible.
- Prohibido en el título: emojis, TODO EN MAYÚSCULAS, "mejor", "#1", "gratis" y llamadas a la acción (desde 2021).
- Capturas: mínimo 2, **máximo 8** por dispositivo (no 10 como Apple).
- El gráfico de función (1024x500, exacto) es obligatorio para aparecer destacado.
- El video NO se reproduce solo: solo ~6% de los visitantes lo pulsan (poco retorno frente a iOS).
- Android Vitals afecta directamente al ranking: fallos por encima de 1,09% o ANR por encima de 0,47% reducen la visibilidad.
- Experimentos de ficha: hasta 3 variantes, 7 días o más, un experimento a la vez.

### Qué indexa cada tienda

| Campo | Apple | Google |
|-------|-------|--------|
| Título | Sí | Sí (señal más fuerte) |
| Subtítulo / descripción corta | Sí | Sí |
| Campo de palabras clave | Sí (oculto) | No existe |
| Descripción larga | No | Sí (mucho) |
| Leyendas de capturas | Sí (desde 2025) | No |
| Eventos dentro de la app | Sí | N/A |
| Nombre del desarrollador | No | Parcial |
| Nombres de compras dentro de la app | Sí | Sí |

## Checklist de problemas habituales

**Marca siempre (todos los niveles):**

- Valoración por debajo de 4,0.
- Última actualización hace más de 3 meses.
- Descripción de Google Play sin estrategia de palabras clave (densidad menor del 1%).
- Google Play sin gráfico de función.
- Categoría equivocada: la app tendría menos competencia en otra categoría.
- Menos de 5 capturas.

**Solo para apps retadoras o establecidas** (para una dominante pueden ser decisiones deliberadas):

- Título solo con la marca, sin palabras clave.
- Subtítulo o descripción corta que duplica las palabras clave del título.
- Primeras 3 líneas de la descripción genéricas.
- Sin video de vista previa.
- Capturas que son solo volcados de la interfaz, sin mensaje ni texto.
- Solo 1-2 idiomas (puntúa según el mercado real, no por el número absoluto).
- Sin eventos dentro de la app ni contenido promocional.

**Marca en todos los niveles, pero con contexto:**

- Sin respuestas del desarrollador a reseñas negativas (anota el volumen: responder con 10M de reseñas es distinto que con 1K).
- Texto de novedades genérico (aceptable con cadencia semanal o mayor en apps establecidas o dominantes).

## Referencias de conversión (orientativas)

- Conversión media de visita a instalación: iOS ~25%, Google Play ~27,3%.
- De 3,0 a 4,0 estrellas: +89% de conversión; de 4,0 a 4,5: +20-30%. Por debajo de 3,5 estrellas hay una caída fuerte de visibilidad en ambas tiendas. El 79% de los usuarios revisa la valoración antes de descargar.
- Video en iOS: +20-40% de conversión (se reproduce solo); en Google Play el efecto es mínimo.

## Skills relacionadas

- **competitor-profiling**: perfilar apps competidoras desde sus URLs.
- **competitors**: páginas de comparación para la web que impulsa las instalaciones.

Adaptado de la skill 'aso' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
