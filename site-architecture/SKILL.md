# Arquitectura de un sitio web

## Cuándo usar esta skill

- Odismar quiere planear, dibujar o reestructurar la jerarquía de páginas, la navegación, la estructura de URLs o los enlaces internos de un sitio.
- Menciona "sitemap", "mapa del sitio", "estructura del sitio", "jerarquía de páginas", "arquitectura de información", "diseño de navegación", "estructura de URLs", "migas de pan", "estrategia de enlaces internos", "qué páginas necesito" o "cómo organizo mi sitio".
- Sirve para planear qué páginas debe tener un sitio y cómo se conectan.
- No es para sitemaps XML (eso es SEO técnico, skill seo-audit) ni para datos estructurados (schema).

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Pregunta: ¿qué hace el negocio?, ¿quiénes son los públicos principales?, ¿cuáles son los 3 objetivos del sitio (ventas, tráfico, educación, soporte)?, ¿es un sitio nuevo o una reestructuración?, ¿qué está roto hoy?, ¿qué URLs deben conservarse para redirigir?
- Para Odismar: un sitio de "El Peso Rinde Más" sería sobre todo contenido y guías (con enlaces a Gumroad y a los videos), mientras que uno de herrería o tatuaje sería de negocio local con servicios, galería y contacto. No mezcles los dos proyectos en un mismo sitio sin que él lo pida.

## Tipos de sitio y punto de partida

| Tipo de sitio | Profundidad típica | Secciones clave | Patrón de URL |
|--------------|-------------------:|-----------------|---------------|
| Marketing SaaS | 2-3 niveles | Inicio, Funciones, Precios, Blog, Docs | `/funciones/nombre`, `/blog/slug` |
| Contenido o blog | 2-3 niveles | Inicio, Blog, Categorías, Sobre mí | `/blog/slug`, `/categoria/slug` |
| Tienda | 3-4 niveles | Inicio, Categorías, Productos, Carrito | `/categoria/subcategoria/producto` |
| Documentación | 3-4 niveles | Inicio, Guías, Referencia API | `/docs/seccion/pagina` |
| Híbrido SaaS + contenido | 3-4 niveles | Inicio, Producto, Blog, Recursos, Docs | `/producto/funcion`, `/blog/slug` |
| Negocio local | 1-2 niveles | Inicio, Servicios, Sobre mí, Contacto | `/servicios/nombre` |

## Diseño de la jerarquía

### La regla de los 3 clics

Cualquier página importante debe alcanzarse en 3 clics o menos desde la página principal. Si una página clave está enterrada a 4 niveles o más, algo está mal.

### Plano o profundo

| Enfoque | Mejor para | Contrapartida |
|---------|-----------|---------------|
| Plano (2 niveles) | Sitios pequeños, portafolios | Simple, pero no escala |
| Moderado (3 niveles) | La mayoría de SaaS y blogs | Buen equilibrio |
| Profundo (4+ niveles) | Tiendas, documentación grande | Escala, pero entierra contenido |

Regla práctica: tan plano como puedas sin ensuciar la navegación. Si un menú desplegable tiene más de 20 elementos, añade un nivel de jerarquía.

### Niveles de jerarquía

| Nivel | Qué es | Ejemplo |
|-------|--------|---------|
| L0 | Página principal | `/` |
| L1 | Secciones principales | `/funciones`, `/blog`, `/precios` |
| L2 | Páginas de sección | `/funciones/analitica`, `/blog/guia-seo` |
| L3+ | Páginas de detalle | `/docs/api/autenticacion` |

### Formato de árbol ASCII

Usa este formato para dibujar jerarquías:

```
Página principal (/)
├── Funciones (/funciones)
│   ├── Analítica (/funciones/analitica)
│   └── Automatización (/funciones/automatizacion)
├── Precios (/precios)
├── Blog (/blog)
│   └── [Categoría: Finanzas] (/blog/categoria/finanzas)
├── Recursos (/recursos)
├── Sobre mí (/sobre-mi)
└── Contacto (/contacto)
```

Usa ASCII para borradores rápidos y texto plano; usa Mermaid (`graph TD`) cuando quieras una presentación visual, relaciones complejas o zonas de navegación. Puedes construir el diagrama Mermaid como un artefacto (página HTML) para que Odismar lo vea.

## Diseño de navegación

### Tipos de navegación

| Tipo | Para qué sirve | Dónde va |
|------|---------------|----------|
| Navegación principal | Navegación primaria, siempre visible | Arriba en cada página |
| Menús desplegables | Organizar subpáginas bajo una principal | Se expanden desde la principal |
| Pie de página | Enlaces secundarios, legales, mapa | Abajo en cada página |
| Barra lateral | Navegación de sección (docs, blog) | A la izquierda dentro de una sección |
| Migas de pan | Mostrar dónde estás en la jerarquía | Debajo del encabezado |
| Enlaces contextuales | Contenido relacionado, siguientes pasos | Dentro del contenido |

### Reglas de la navegación principal

- **4-7 elementos como máximo** en la navegación primaria; más causa parálisis por decisión.
- El botón de acción (CTA) va a la derecha (por ejemplo, "Ver guías" o "Contáctame").
- El logo enlaza a la página principal (a la izquierda).
- Ordena por prioridad: primero las páginas más importantes o visitadas.
- Un mega menú, como mucho 3-4 columnas, agrupado por tema y con un enlace "Ver todo".

### Pie de página

Agrupa los enlaces en columnas: Producto (funciones, precios, integraciones), Recursos (blog, casos, plantillas, docs), Empresa (sobre mí, contacto) y Legal (privacidad, términos).

### Migas de pan

```
Inicio > Blog > Categoría Finanzas > Título del artículo
```

Deben reflejar la jerarquía de la URL. Cada segmento es un enlace clicable, excepto la página actual.

## Estructura de URLs

### Principios

1. Legible por personas: `/funciones/analitica`, no `/f/a123`.
2. Guiones, no guiones bajos: `/blog/guia-seo`, no `/blog/guia_seo`.
3. Que refleje la jerarquía: la ruta debe coincidir con la estructura del sitio.
4. Una sola política de barra final (con o sin `/`), aplicada en todo el sitio.
5. Siempre en minúsculas: `/Sobre-mi` debe redirigir a `/sobre-mi`.
6. Corta pero descriptiva: `/blog/conversion-paginas` mejor que `/blog/como-mejorar-la-tasa-de-conversion-de-tus-paginas`.

### Patrones de URL por tipo de página

| Tipo de página | Patrón | Ejemplo |
|---------------|--------|---------|
| Principal | `/` | `ejemplo.com` |
| Función | `/funciones/{nombre}` | `/funciones/analitica` |
| Precios | `/precios` | `/precios` |
| Artículo | `/blog/{slug}` | `/blog/guia-presupuesto` |
| Categoría del blog | `/blog/categoria/{slug}` | `/blog/categoria/finanzas` |
| Caso de cliente | `/clientes/{slug}` | `/clientes/taller-lopez` |
| Documentación | `/docs/{seccion}/{pagina}` | `/docs/api/autenticacion` |
| Legal | `/{pagina}` | `/privacidad`, `/terminos` |
| Comparación | `/comparar/{competidor}` o `/vs/{competidor}` | `/comparar/competidor-x` |
| Integración | `/integraciones/{nombre}` | `/integraciones/slack` |
| Plantilla | `/plantillas/{slug}` | `/plantillas/presupuesto-mensual` |

### Errores habituales

- **Fechas en URLs de blog**: `/blog/2024/01/15/titulo` no aporta nada y alarga la URL. Usa `/blog/titulo`.
- **Demasiada anidación**: `/productos/categoria/subcategoria/articulo/detalle` es demasiado profundo. Aplana donde puedas.
- **Cambiar URLs sin redirigir**: cada URL antigua necesita una redirección 301 a la nueva. Sin ella pierdes enlaces y rompes marcadores.
- **IDs en URLs**: `/producto/12345` no es legible. Usa slugs.
- **Parámetros de consulta para contenido**: `/blog?id=123` debe ser `/blog/titulo`.
- **Patrones inconsistentes**: no mezcles `/funciones/analitica` con `/producto/automatizacion`. Elige un padre y mantenlo.

## Estrategia de enlaces internos

### Tipos de enlace

| Tipo | Para qué sirve | Ejemplo |
|------|---------------|---------|
| Navegación | Moverse entre secciones | Menú, pie, barra lateral |
| Contextual | Contenido relacionado dentro del texto | "Aprende más sobre [presupuesto](/blog/presupuesto)" |
| Hub y radios | Conectar el contenido de un cluster a su página principal | Artículos que enlazan a la guía pilar |
| Entre secciones | Conectar páginas relacionadas de distintas secciones | Página de función que enlaza a un caso de cliente |

### Reglas

1. **Sin páginas huérfanas**: cada página debe tener al menos un enlace interno que apunte a ella.
2. **Texto de anclaje descriptivo**: "nuestra guía de presupuesto", no "haz clic aquí".
3. **5-10 enlaces internos por cada 1000 palabras** de contenido, como guía aproximada.
4. **Enlaza más a las páginas importantes**: principal, funciones clave y precios.
5. **Usa migas de pan**: son enlaces internos gratuitos en cada página.
6. **Sección de contenido relacionado** ("También te puede interesar") al final de los artículos.

### Modelo hub y radios

```
Hub: /blog/guia-presupuesto (visión general completa)
├── Radio: /blog/fondo-de-emergencia (enlaza de vuelta al hub)
├── Radio: /blog/gastos-hormiga (enlaza de vuelta al hub)
└── Radio: /blog/regla-50-30-20 (enlaza de vuelta al hub)
```

Cada radio enlaza al hub, el hub enlaza a todos los radios y los radios se enlazan entre sí cuando es relevante.

### Checklist de auditoría de enlaces

- Cada página tiene al menos un enlace interno entrante.
- Sin enlaces internos rotos (404).
- Texto de anclaje descriptivo.
- Las páginas importantes tienen más enlaces entrantes.
- Migas de pan en todas las páginas.
- Enlaces de contenido relacionado en los artículos.
- Enlaces entre secciones (funciones con casos, blog con producto).

## Formato de entrega

Cuando entregues un plan de arquitectura, incluye:

1. **Jerarquía de páginas (árbol ASCII)**: estructura completa con URLs en cada nodo.
2. **Mapa visual (Mermaid)**: diagrama con las relaciones y zonas de navegación, como artefacto si hace falta verlo.
3. **Tabla de mapa de URLs**: página, URL, padre, ubicación en la navegación y prioridad.
4. **Especificación de navegación**: elementos del menú principal en orden (con CTA), secciones del pie, barra lateral si aplica y notas de migas de pan.
5. **Plan de enlaces internos**: páginas hub y sus radios, oportunidades de enlaces entre secciones, páginas huérfanas (si es reestructuración) y enlaces recomendados por página clave.
6. **Plan de redirecciones**: si cambian URLs, lista de URL antigua → URL nueva (301) para no perder tráfico ni enlaces.

## Skills relacionadas

- **programmatic-seo**: páginas SEO a escala con plantillas y datos.
- **seo-audit**: SEO técnico, on-page e indexación.
- **schema**: schema de migas de pan y de navegación.
- **competitors**: marcos de páginas de comparación y sus URLs.

Adaptado de la skill 'site-architecture' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
