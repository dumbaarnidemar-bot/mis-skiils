# Páginas de comparación y alternativas

## Cuándo usar esta skill

- Odismar quiere crear páginas de comparación con competidores o páginas de alternativas para SEO y ventas.
- Menciona "página de alternativas", "página vs", "comparación con competidores", "[Producto] vs [Producto]", "[Producto] alternativa", "páginas de comparación", "cómo nos comparamos con X", "battle card" o "análisis de competidores".
- Cubre cuatro formatos: alternativa singular, alternativas en plural, tú vs competidor y competidor vs competidor.
- No la uses para investigar a fondo a un competidor y perfilarlo (competitor-profiling) ni para documentos internos de ventas (fuera de este grupo).

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Pregunta: ¿cuál es tu propuesta de valor y qué te diferencia?, ¿quién es tu cliente ideal?, ¿cuál es tu modelo de precios?, ¿cuáles son tus fortalezas y tus debilidades honestas?, ¿qué competidores directos e indirectos hay?, ¿qué volumen de búsqueda tienen esos términos?, ¿qué quieres lograr con la página (tráfico SEO, ventas, conversión de usuarios del competidor)?
- Para Odismar: en finanzas personales los "competidores" son otros creadores y cursos de finanzas; en tatuaje, otros estudios de Tapachula; en herrería, otros talleres. Compara con datos reales y verificables: nunca inventes precios ni funciones del competidor. Nada se publica sin su aprobación.

## Principios básicos

1. **La honestidad genera confianza**: reconoce las fortalezas del competidor, sé preciso sobre tus limitaciones y no tergiverses sus funciones. Quien lee está comparando y va a verificar lo que dices.
2. **Profundidad antes que superficie**: ve más allá de las listas de funciones. Explica por qué importan las diferencias, con casos de uso y escenarios.
3. **Ayuda a decidir**: distintas herramientas sirven a distintas personas. Di con claridad para quién eres mejor tú y para quién es mejor el competidor. Reduce la fricción de la evaluación.
4. **Arquitectura modular**: los datos de cada competidor deben estar centralizados en un solo archivo de referencia, de modo que una actualización se propague a todas las páginas. Un solo origen de verdad por competidor.

## Los cuatro formatos de página

### Formato 1: alternativa a [Competidor] (singular)

- **Intención**: el usuario busca activamente cambiarse desde un competidor concreto.
- **URL**: `/alternativas/[competidor]` o `/[competidor]-alternativa`.
- **Palabras clave**: "[Competidor] alternativa", "alternativa a [Competidor]", "cambiarse de [Competidor]".
- **Estructura**: 1) por qué la gente busca alternativas (valida su dolor); 2) resumen: tú como alternativa; 3) comparación detallada (funciones, servicio, precios); 4) quién debería cambiarse (y quién no); 5) cómo es la migración; 6) prueba social de personas que se cambiaron; 7) llamada a la acción.

### Formato 2: alternativas a [Competidor] (plural)

- **Intención**: el usuario está investigando opciones, más temprano en el proceso.
- **URL**: `/alternativas/[competidor]-alternativas`.
- **Palabras clave**: "[Competidor] alternativas", "mejores alternativas a [Competidor]", "herramientas como [Competidor]".
- **Estructura**: 1) por qué la gente busca alternativas; 2) qué buscar en una alternativa (marco de criterios); 3) lista de alternativas (tú primero, pero incluye opciones reales); 4) tabla resumen; 5) análisis detallado de cada alternativa; 6) recomendación por caso de uso; 7) llamada a la acción.
- **Importante**: incluye 4-7 alternativas reales. Ser genuinamente útil genera confianza y posiciona mejor.

### Formato 3: tú vs [Competidor]

- **Intención**: el usuario te compara directamente con un competidor concreto.
- **URL**: `/vs/[competidor]` o `/comparar/[tu]-vs-[competidor]`.
- **Palabras clave**: "[Tú] vs [Competidor]", "[Competidor] vs [Tú]".
- **Estructura**: 1) resumen TL;DR (diferencias clave en 2-3 frases); 2) tabla de comparación rápida; 3) comparación detallada por categoría (funciones, precios, soporte, facilidad de uso, integraciones); 4) para quién eres mejor tú; 5) para quién es mejor el competidor (con honestidad); 6) qué dicen los clientes (testimonios de quienes se cambiaron); 7) ayuda con la migración; 8) llamada a la acción.

### Formato 4: [Competidor A] vs [Competidor B]

- **Intención**: el usuario compara dos competidores (no a ti directamente).
- **URL**: `/comparar/[competidor-a]-vs-[competidor-b]`.
- **Estructura**: 1) resumen de ambos productos; 2) comparación por categoría; 3) para quién es mejor cada uno; 4) la tercera opción (preséntate tú); 5) tabla con los tres; 6) llamada a la acción.
- **Por qué funciona**: captura tráfico de búsqueda de términos de competidores y te posiciona como alguien que conoce el mercado.

## Secciones esenciales

- **TL;DR**: empieza cada página con un resumen rápido para quien escanea: diferencias clave en 2-3 frases. Ejemplo: "[Competidor] destaca en [fortaleza] pero tiene problemas con [debilidad]. [Tu producto] está hecho para [tu enfoque] y ofrece [diferenciador clave]. Elige [Competidor] si [su caso ideal]. Elígenos si [tu caso ideal]."
- **Comparaciones en párrafos**: más allá de las tablas. Por cada dimensión escribe un párrafo que explique las diferencias y cuándo importa cada una.
- **Comparación de funciones**: por categoría, describe cómo lo hace cada uno, con fortalezas, limitaciones y una recomendación final.
- **Comparación de precios**: nivel por nivel, qué incluye cada uno, costos ocultos y costo total calculado para un caso de ejemplo.
- **Para quién es**: sé explícito sobre el cliente ideal de cada opción. Las recomendaciones honestas generan confianza.
- **Sección de migración**: qué se transfiere, qué hay que reconfigurar, qué ayuda ofreces y citas de clientes que se cambiaron.
- Las plantillas listas para usar de cada sección están en `references/templates.md`.

## Arquitectura del contenido

Crea un solo archivo de datos por competidor con: posicionamiento y público objetivo; precios (todos los niveles); valoración de funciones; fortalezas y debilidades; para quién es ideal y para quién no; quejas habituales (de reseñas); y notas de migración. El detalle de la estructura de datos está en `references/content-architecture.md`.

## Proceso de investigación

Para cada competidor, reúne datos reales y verificables:

1. **Producto**: entra a su sitio (o pruébalo si es posible) y documenta funciones, experiencia y limitaciones con `browser.open`.
2. **Precios**: precios actuales, qué incluye cada nivel y costos ocultos.
3. **Reseñas**: busca reseñas en Google, Facebook o sitios del sector y anota los temas habituales de elogio y de queja.
4. **Clientes que se cambiaron**: habla con clientes que se cambiaron en ambas direcciones, si los hay.
5. **Contenido**: su posicionamiento, sus propias páginas de comparación y sus novedades.

### Actualización continua

- **Cada trimestre**: verifica precios y cambios importantes de funciones.
- **Cuando te avisen**: un cliente menciona un cambio del competidor.
- **Cada año**: renovación completa de los datos de cada competidor.
- **Nunca inventes**: si un dato no se puede verificar, escribe "no verificado" o quítalo. No copies texto ni imágenes del competidor.

## Consideraciones SEO

| Formato | Palabras clave principales |
|---------|---------------------------|
| Alternativa (singular) | [Competidor] alternativa, alternativa a [Competidor] |
| Alternativas (plural) | [Competidor] alternativas, mejores alternativas a [Competidor] |
| Tú vs competidor | [Tú] vs [Competidor], [Competidor] vs [Tú] |
| Competidor vs competidor | [A] vs [B], [B] vs [A] |

- **Enlaces internos**: enlaza entre páginas de competidores relacionadas, desde las páginas de funciones hacia las comparaciones relevantes y crea una página hub que enlace a todo el contenido de competidores.
- **Schema**: considera schema FAQ para preguntas habituales como "¿Cuál es la mejor alternativa a [Competidor]?".

## Formato de entrega

1. **Archivo de datos del competidor**: perfil completo en YAML para usar en todas las páginas de comparación.
2. **Contenido de la página**: URL, meta título y descripción, texto completo organizado por secciones, tablas de comparación y llamadas a la acción.
3. **Plan de páginas**: páginas recomendadas en orden de prioridad según volumen de búsqueda.

## Skills relacionadas

- **programmatic-seo**: construir páginas de competidores a escala.
- **seo-audit**: optimizar las páginas de competidores.
- **schema**: schema de FAQ y de comparación.
- **competitor-profiling**: investigar y perfilar competidores desde sus URLs.

Adaptado de la skill 'competitors' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
