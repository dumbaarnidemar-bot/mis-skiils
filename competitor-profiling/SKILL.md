# Perfil de competidores

## Cuándo usar esta skill

- Odismar quiere investigar, perfilar o analizar competidores a partir de sus URLs.
- Menciona "perfil de competidor", "investigación de competidores", "análisis de competidores", "perfila este competidor", "inteligencia competitiva", "quiénes son mis competidores", "panorama de competidores", "dossier de competidor" o "auditoría competitiva".
- La entrada es una lista de URLs de competidores. La salida son archivos markdown con perfiles estructurados.
- No la uses para crear páginas de comparación a partir de los perfiles (competitors) ni para documentos internos de ventas (fuera de este grupo).

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Confirma: la lista de URLs de competidores; qué hace tu producto (si no está en el contexto); el nivel de profundidad (vistazo rápido o perfil completo); y las áreas a priorizar (precios, posicionamiento, fuerza SEO, estrategia de contenido).
- Si el usuario da las URLs y el contexto está disponible, procede sin preguntar.
- Para Odismar: los competidores pueden ser otros creadores de finanzas en español, otros estudios de tatuaje en Tapachula o talleres de herrería locales. Muchos negocios locales no tienen web completa: trabaja con lo que haya (web, Facebook, Instagram, Google Business) y marca claramente lo que no pudiste verificar.

## Principios básicos

1. **Hechos antes que opiniones**: cada afirmación del perfil debe poder rastrearse hasta una fuente (página leída, reseña o dato). Etiqueta las inferencias como inferencias.
2. **Estructurado y comparable**: todos los perfiles siguen la misma plantilla para poder compararlos lado a lado. La consistencia importa más que la exhaustividad de un solo perfil.
3. **Datos actuales**: los perfiles son fotos del momento. Incluye siempre la fecha de generación y marca lo que parezca desactualizado (por ejemplo, "página de precios actualizada por última vez en 2023").
4. **Evaluación honesta**: no exageres las debilidades del competidor ni minimices sus fortalezas. Un perfil preciso es un perfil útil.

## Límites honestos de Muse

- Muse NO tiene Firecrawl ni DataForSEO (las herramientas de la skill original): no puede hacer scraping masivo ni obtener autoridad de dominio, backlinks, tráfico estimado o palabras clave posicionadas de forma automática.
- Lo que sí puede hacer: leer páginas públicas reales con `browser.open` (página principal, precios, funciones, sobre nosotros, clientes, blog), buscar en la web con `browser.search` (reseñas, noticias, menciones) y revisar perfiles públicos de Facebook e Instagram con los conectores disponibles.
- Si un dato necesita una herramienta de pago (autoridad de dominio, volumen de búsqueda, backlinks), dilo, estima el costo si lo conoces y pide aprobación antes de usarla. Nunca inventes métricas SEO: escribe "no verificado" cuando no puedas comprobarlo.
- Para trabajo largo con muchos competidores, usa subagentes (uno por competidor) y luego sintetiza tú el resumen.

## Guardar los datos en bruto

Antes de sintetizar el perfil, guarda todos los datos en bruto en disco para poder revisarlos o reutilizarlos sin volver a buscarlos.

Estructura de carpetas (dentro de `~/workspace/` o del proyecto que indique Odismar):

```
competitor-profiles/
├── raw/
│   └── <slug-del-competidor>/
│       └── <AAAA-MM-DD>/
│           ├── scrapes/    # un .md por página leída (homepage.md, pricing.md, ...)
│           ├── seo/        # un .json por consulta de herramienta SEO, si la hay
│           └── reviews/    # un .md o .json por fuente de reseñas (google.md, facebook.md, ...)
├── <slug-del-competidor>.md    # perfil final sintetizado
└── _summary.md             # resumen entre competidores
```

Reglas:

- El slug es en minúsculas con guiones (por ejemplo, `taller-lopez`).
- La fecha es la del día en que se sacaron los datos: cada nueva pasada crea una carpeta nueva; nunca sobrescribas los datos de una fecha anterior.
- El perfil sintetizado debe referenciar la carpeta de datos en bruto de la que se construyó, en su sección "Fuentes de datos".

## Proceso de investigación

### Fase 1: lectura del sitio

Para cada URL de competidor, lee las páginas clave con `browser.open` y guarda cada una en `raw/<slug>/<fecha>/scrapes/<pagina>.md` antes de extraer datos.

Páginas a priorizar: principal, precios, funciones o servicios, sobre nosotros, clientes o casos, integraciones (si aplica) y blog (para señales de estrategia de contenido). Si la página no carga o muestra poco contenido, anótalo y sigue con lo disponible.

Qué extraer de cada página:

| Página | Qué extraer |
|--------|-------------|
| **Principal** | Titular, subtítulo, propuesta de valor, llamada a la acción principal, pruebas sociales y señales de público objetivo |
| **Precios** | Niveles, precios, qué incluye cada nivel, prueba gratis y señales de precios empresariales |
| **Funciones o servicios** | Categorías, capacidades clave, cómo describe cada una y señales de demostración |
| **Sobre nosotros** | Historia, tamaño del equipo, financiación, misión y sede |
| **Clientes** | Clientes nombrados, sectores, temas de los casos |
| **Blog** | Frecuencia aproximada, tipos de contenido y temas en los que invierte |
| **Novedades** | Velocidad de lanzamientos y dirección del producto |

### Fase 2: reseñas y reputación (opcional, pero de alto valor)

Busca con `browser.search` y lee las páginas de reseñas del competidor: Google (reseñas y perfil de negocio), Facebook, Instagram y directorios del sector. Guarda cada fuente en `raw/<slug>/<fecha>/reviews/<fuente>.md` y extrae: valoración general, número de reseñas, temas habituales de elogio, temas habituales de queja y 3-5 citas representativas.

### Fase 3: datos SEO y de mercado (solo si hay herramienta disponible)

Si Odismar aprueba una herramienta de pago, recoge: autoridad de dominio y dominios que enlazan; palabras clave orgánicas posicionadas y tráfico estimado; sus páginas con más tráfico; y sus competidores orgánicos más cercanos (puede revelar competidores que no habías considerado). Guarda cada respuesta en bruto en `raw/<slug>/<fecha>/seo/<nombre>.json` antes de interpretarla. Si no hay herramienta, escribe "no verificado" en esas métricas y sigue con la fase 1 y 2.

### Fase 4: síntesis

Combina el contenido leído con los datos SEO (si los hay). Contrasta las afirmaciones: si dicen "10.000 clientes" en su web, verifica si su presencia y sus reseñas apoyan esa escala. Marca las contradicciones.

## Formato del perfil

Genera un archivo markdown por competidor. La plantilla completa (incluida la versión de vistazo rápido) está en `references/templates.md`. Cada perfil sigue esta estructura:

```markdown
# [Nombre del competidor] — Perfil de competidor

**URL**: [sitio web]
**Generado**: [fecha]
**Profundidad**: [vistazo rápido / perfil completo]

## De un vistazo

| Métrica | Valor |
|--------|-------|
| Eslogan | [de la página principal] |
| Fundado | [año] |
| Sede | [lugar] |
| Tamaño del equipo | [estimación] |
| Autoridad de dominio | [si hay herramienta / no verificado] |
| Tráfico orgánico estimado | [mensual / no verificado] |
| Dominios que enlazan | [cantidad / no verificado] |
| Palabras clave orgánicas | [cantidad / no verificado] |

## Posicionamiento y mensajes

**Propuesta de valor principal**: [titular + subtítulo de la página principal]
**Público objetivo**: [a quién se dirige, según el texto]
**Ángulo de posicionamiento**: [por ejemplo, "sencillez", "premium", "todo en uno"]
**Temas clave de sus mensajes**: [tema 1, 2 y 3, con la página de origen]

## Producto y funciones

- Capacidades principales (con descripción breve de su sitio)
- Diferenciadores que destacan
- Integraciones (cantidad y principales)
- Señales de dirección del producto (según novedades o lanzamientos)

## Precios

| Nivel | Precio | Qué incluye |
|------|-------|-------------|
| [Gratis/Inicial] | [precio] | [qué incluye] |
| [Pro] | [precio] | [qué incluye] |
| [Empresarial] | [precio] | [qué incluye] |

**Facturación**: [mensual/anual, descuento anual]
**Prueba gratis**: [sí/no, duración]
**Notas**: [peculiaridades: por asiento, por uso, costos ocultos]

## Clientes y prueba social

- Clientes nombrados, sectores y temas de los casos
- Valoraciones: Google, Facebook u otras fuentes, con número de reseñas

## SEO y estrategia de contenido

- Fuerza orgánica (si hay datos; si no, "no verificado")
- Páginas principales por tráfico estimado
- Señales de contenido: frecuencia del blog, tipos de contenido y temas
- Perfil de enlaces (si hay datos)

## Fortalezas y debilidades

- Fortalezas (cada una con su fuente de evidencia)
- Debilidades (cada una con su fuente de evidencia)

## Implicaciones competitivas para [tu producto]

- Dónde son fuertes frente a ti
- Dónde eres fuerte frente a ellos
- Oportunidades (huecos en su oferta o posicionamiento)
- Amenazas (dónde están mejorando o ganando terreno)

## Fuentes de datos

- Página principal leída: [fecha]
- Página de precios leída: [fecha]
- Datos SEO obtenidos: [fecha o "no disponible"]
- Reseñas leídas: [fecha y fuentes]
```

## Resumen entre competidores

Tras perfilar a todos los competidores, genera `competitor-profiles/_summary.md` con: panorama del campo competitivo en un párrafo; tabla comparativa con las métricas clave de todos; mapa de posicionamiento (por ejemplo, simple ↔ complejo, barato ↔ premium); 3-5 conclusiones estratégicas; y huecos y oportunidades donde el mercado está desatendido.

## Vistazo rápido vs. perfil completo

- **Vistazo rápido** (por defecto): solo página principal y precios; métricas SEO resumidas si hay herramienta; sin reseñas ni detalles de enlaces. Salida: perfil abreviado (de un vistazo + posicionamiento + precios + resumen SEO).
- **Perfil completo**: todas las páginas clave + reseñas; análisis completo de contenido y enlaces. Usa este nivel cuando Odismar lo pida o cuando haya 3 competidores o menos.

## Varios competidores a la vez

1. Investiga todos los competidores en paralelo (un subagente por competidor si son muchos).
2. Usa las mismas métricas para todos, para que los perfiles sean comparables.
3. Construye el resumen al final, cuando todos los perfiles estén listos.
4. Prioriza: si hay más de 10 competidores, sugiere perfilar primero los 5 más relevantes.

## Actualizar perfiles

Los perfiles son fotos del momento. Al actualizar: revisa primero las páginas de precios (lo más volátil); vuelve a sacar las métricas SEO; revisa las novedades; actualiza la fecha de generación; y anota qué cambió desde el perfil anterior en una sección `## Registro de cambios` al final.

## Skills relacionadas

- **competitors**: crear páginas de comparación y alternativas a partir de estos perfiles.
- **seo-audit**: auditar tu propio sitio frente a los competidores.
- **ai-seo**: ver si los competidores aparecen citados en respuestas de IA.

Adaptado de la skill 'competitor-profiling' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
