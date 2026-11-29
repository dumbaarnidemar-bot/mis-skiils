# SEO programático: páginas a escala

## Cuándo usar esta skill

- Odismar quiere crear muchas páginas SEO similares con plantillas y datos.
- Menciona "SEO programático", "páginas a escala", "páginas por plantilla", "páginas de directorio", "páginas por ciudad", "[palabra clave] + [ciudad]", "páginas de comparación", "páginas de integraciones", "generar 100 páginas", "pSEO" o "landing pages con plantilla".
- Quiere cubrir un patrón de búsqueda que se repite (por ejemplo, un servicio en varias ciudades o un término en varias variantes).
- No la uses para auditar un sitio que ya existe (seo-audit) ni para planificar el contenido en general (eso es estrategia de contenido, fuera de este grupo).

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Pregunta: ¿qué producto o servicio?, ¿a quién va dirigido?, ¿cuál es la conversión que buscan esas páginas?, ¿qué patrón de búsqueda se repite y cuántas páginas saldrían?, ¿qué datos tienes para rellenarlas?, ¿quién posiciona hoy para esos términos?
- Para Odismar: el patrón más natural es local y de servicio, por ejemplo herrería o tatuaje en Tapachula y alrededores, o guías de finanzas por tema. Empieza con pocas páginas buenas y mide antes de escalar.

## Principios básicos

1. **Valor único por página**: cada página debe aportar algo específico de esa página, no solo variables cambiadas en una plantilla. Cuanto más diferenciada, mejor.
2. **Los datos propios ganan**: jerarquía de defensa de los datos, de más fuerte a más débil: propios (tú los creaste) > derivados del producto (de tus usuarios) > generados por tu comunidad > con licencia exclusiva > públicos (los puede usar cualquiera).
3. **URLs en subcarpetas, no en subdominios**: las subcarpetas concentran la autoridad del dominio; los subdominios la dividen. Bien: `tusitio.com/plantillas/curriculum/`; mal: `plantillas.tusitio.com/curriculum/`.
4. **Intención de búsqueda real**: la página debe responder de verdad lo que la gente busca.
5. **Calidad antes que cantidad**: mejor 100 páginas buenas que 10.000 pobres.
6. **Sin penalizaciones de Google**: nada de páginas puerta, relleno de palabras clave ni contenido duplicado. Cada página debe ser útil para una persona.

## Los 12 playbooks

| Playbook | Patrón | Ejemplo |
|----------|--------|---------|
| Plantillas | "[Tipo] plantilla" | "plantilla de presupuesto" |
| Curación | "mejores [categoría]" | "mejores apps de finanzas" |
| Conversiones | "[X] a [Y]" | "$10 USD a MXN" |
| Comparaciones | "[X] vs [Y]" | "MIG vs TIG" |
| Ejemplos | "[tipo] ejemplos" | "ejemplos de puertas de herrería" |
| Ubicaciones | "[servicio] en [lugar]" | "tatuador en Tapachula" |
| Personas | "[producto] para [público]" | "presupuesto para soldadores" |
| Integraciones | "[producto A] [producto B]" | "Notion con Google Calendar" |
| Glosario | "qué es [término]" | "qué es el fondo de emergencia" |
| Traducciones | Contenido en varios idiomas | Contenido localizado |
| Directorio | "[categoría] herramientas" | "herramientas de tatuaje" |
| Perfiles | "[nombre de entidad]" | "precio del acero hoy" |

El detalle de cada playbook (qué necesita, qué valor exige y estructura de URL) está en `references/playbooks.md`.

## Cómo elegir tu playbook

| Si tienes... | Considera... |
|--------------|--------------|
| Datos propios | Directorios, Perfiles |
| Producto con integraciones | Integraciones |
| Producto de diseño o creativo | Plantillas, Ejemplos |
| Varios segmentos de público | Personas |
| Presencia local | Ubicaciones |
| Herramienta o utilidad | Conversiones |
| Contenido o pericia | Glosario, Curación |
| Panorama de competidores | Comparaciones |

Puedes combinar playbooks (por ejemplo, "mejores herrerías en Tapachula" combina Curación + Ubicaciones).

## Marco de implementación

### 1. Investigación del patrón de palabras clave

- Identifica la estructura que se repite: ¿cuál es el patrón?, ¿cuáles son las variables?, ¿cuántas combinaciones únicas existen?
- Valida la demanda: volumen agregado, distribución entre términos principales y de cola larga, y tendencia (¿sube o baja?).
- Muse puede buscar patrones con `browser.search` y leer las páginas que ya posicionan con `browser.open`. No tiene acceso a herramientas de volumen de pago (Ahrefs, Semrush): si Odismar necesita volúmenes exactos, avísale del costo y pide aprobación antes de usar una herramienta de pago.

### 2. Requisitos de datos

- ¿Qué datos rellenan cada página? ¿Son de primera mano, públicos, con licencia o extraídos de otro sitio?
- ¿Cómo se actualizan? Los datos desactualizados o incorrectos matan la página.
- Nunca copies datos de un competidor ni re-subas contenido ajeno.

### 3. Diseño de la plantilla

Estructura de página:

- Encabezado con la palabra clave objetivo.
- Introducción única (no solo variables cambiadas).
- Secciones basadas en datos.
- Páginas relacionadas y enlaces internos.
- Llamadas a la acción según la intención (contactar, descargar la guía, ver el video).

Para que cada página sea única:

- Contenido condicional según los datos (si un dato no existe para esa variante, la sección cambia o desaparece, no se deja vacía).
- Análisis u observaciones originales por página.
- No cambies solo el nombre de la ciudad en un texto idéntico: eso es contenido pobre y Google lo penaliza.

### 4. Arquitectura de enlaces internos

- **Modelo hub y radios**: página principal de categoría (hub) que enlaza a cada página programática (radios), y cada radio enlaza de vuelta al hub y a radios relacionados.
- Evita páginas huérfanas: cada página debe ser alcanzable desde el sitio principal, aparecer en el sitemap XML y tener migas de pan (breadcrumbs) con schema.

### 5. Estrategia de indexación

- Prioriza los patrones de mayor volumen.
- Pon `noindex` a las variantes muy pobres.
- Gestiona el presupuesto de rastreo con cuidado.
- Sitemaps separados por tipo de página.

## Checklist de calidad antes de lanzar

- **Contenido**: cada página aporta valor único; responde a la intención de búsqueda; es legible y útil.
- **SEO técnico**: títulos y meta descripciones únicos; jerarquía de encabezados correcta; schema implementado; velocidad aceptable.
- **Enlaces internos**: conectada a la arquitectura del sitio; páginas relacionadas enlazadas; sin páginas huérfanas.
- **Indexación**: en el sitemap XML; rastreable; sin `noindex` en conflicto.

## Seguimiento tras el lanzamiento

Mide: tasa de indexación, posiciones, tráfico, interacción y conversión. Vigila: avisos de contenido pobre, caídas de posiciones, acciones manuales y errores de rastreo.

Si las páginas no se indexan o no posicionan en 2-3 meses, no generes más: revisa la calidad y la unicidad de las que ya existen.

## Errores habituales

- **Contenido pobre**: cambiar solo el nombre de la ciudad en un texto idéntico.
- **Canibalización**: varias páginas apuntando a la misma palabra clave.
- **Sobregeneración**: crear páginas sin demanda de búsqueda.
- **Datos de mala calidad**: desactualizados o incorrectos.
- **Ignorar la experiencia de usuario**: páginas hechas para Google y no para personas.
- **Prometer resultados**: no prometas posiciones ni tráfico; el SEO tarda y depende de la competencia y la autoridad del dominio.

## Formato de entrega

- **Documento de estrategia**: análisis de la oportunidad, plan de implementación y directrices de contenido.
- **Plantilla de página**: estructura de URL, plantillas de título y meta, esquema de contenido y schema.
- **Plan de páginas**: lista de páginas a crear, en orden de prioridad según demanda y viabilidad, con el dato único que aporta cada una.

## Skills relacionadas

- **seo-audit**: auditar las páginas programáticas tras el lanzamiento.
- **schema**: datos estructurados para las plantillas.
- **site-architecture**: jerarquía, URLs y enlaces internos.
- **competitors**: marcos para páginas de comparación.

Adaptado de la skill 'programmatic-seo' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
