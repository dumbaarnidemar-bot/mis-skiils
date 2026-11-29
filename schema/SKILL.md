# Datos estructurados y schema markup

## Cuándo usar esta skill

- Odismar quiere añadir, corregir u optimizar schema markup (datos estructurados) en su sitio.
- Menciona "schema markup", "datos estructurados", "JSON-LD", "rich snippets", "schema.org", "schema de FAQ", "schema de producto", "schema de reseñas", "schema de migas de pan", "resultados enriquecidos de Google", "panel de conocimiento", "estrellas en los resultados" o "añadir datos estructurados".
- Quiere que sus páginas muestren resultados mejorados en Google (preguntas frecuentes, reseñas, migas de pan, eventos).
- No la uses para una auditoría SEO completa (seo-audit) ni para optimizar para respuestas de IA en general (ai-seo).

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Pregunta: ¿qué tipo de página es?, ¿qué resultados enriquecidos busca?, ¿qué datos hay disponibles para rellenar el schema?, ¿ya hay schema en la página?, ¿qué tecnología usa el sitio?
- Para Odismar: los schemas más útiles son Article (guías de finanzas), FAQPage (preguntas frecuentes de cada guía), HowTo (pasos, por ejemplo para armar un presupuesto), LocalBusiness (herrería o tatuaje en Tapachula, con dirección y teléfono) y BreadcrumbList. Nada se publica sin su aprobación.

## Principios básicos

1. **Precisión ante todo**: el schema debe representar con exactitud el contenido visible de la página. No marques contenido que no existe y actualízalo cuando cambie el contenido.
2. **Usa JSON-LD**: es el formato que recomienda Google; es más fácil de implementar y mantener. Va en el `<head>` o al final del `<body>`.
3. **Sigue las directrices de Google**: usa solo marcado que Google admite y revisa los requisitos de cada tipo de resultado enriquecido. Nada de tácticas de spam.
4. **Valida todo**: prueba antes de publicar, vigila Search Console y corrige errores pronto.

## Límites honestos de Muse

- Muse puede escribir el JSON-LD completo y verificar que el JSON sea válido, pero no puede publicarlo en el sitio de Odismar ni entrar a Search Console.
- `browser.open` no ve el JSON-LD inyectado por JavaScript (muchos plugins de WordPress como Yoast o Rank Math lo cargan así). Para validar schema real usa la Rich Results Test de Google (https://search.google.com/test/rich-results) o el validador de schema.org (https://validator.schema.org/): pide a Odismar la URL o una captura del resultado.
- No inventes datos para rellenar el schema: precios, valoraciones, fechas y direcciones deben ser reales y visibles en la página. Un schema falso puede hacer que Google ignore el marcado o sancione la página.

## Tipos de schema habituales

| Tipo | Para qué sirve | Propiedades obligatorias |
|------|---------------|--------------------------|
| Organization | Página principal o "sobre mí" de la empresa | name, url |
| WebSite | Página principal (con caja de búsqueda) | name, url |
| Article / BlogPosting | Artículos y guías | headline, image, datePublished, author |
| Product | Páginas de producto (guías en Gumroad) | name, image, offers |
| SoftwareApplication | Páginas de SaaS o app web (Tinta IA) | name, offers |
| FAQPage | Contenido de preguntas frecuentes | mainEntity (lista de preguntas y respuestas) |
| HowTo | Tutoriales paso a paso | name, step |
| BreadcrumbList | Cualquier página con migas de pan | itemListElement |
| LocalBusiness | Páginas de negocio local | name, address |
| Event | Eventos, webinars | name, startDate, location |

Los ejemplos JSON-LD completos de cada tipo están en `references/schema-examples.md`.

## Referencia rápida

- **Organization**: obligatorios name y url; recomendados logo, sameAs (perfiles sociales) y contactPoint.
- **Article/BlogPosting**: obligatorios headline, image, datePublished y author; recomendados dateModified, publisher y description.
- **Product**: obligatorios name, image y offers (precio + disponibilidad); recomendados sku, brand, aggregateRating y review.
- **FAQPage**: obligatorio mainEntity, una lista de pares pregunta/respuesta. Las preguntas y respuestas deben estar visibles en la página.
- **BreadcrumbList**: obligatorio itemListElement, una lista con position, name e item por cada nivel.

## Varios tipos de schema en una página

Puedes combinar varios tipos con `@graph`:

```json
{
  "@context": "https://schema.org",
  "@graph": [
    { "@type": "Organization", "name": "El Peso Rinde Más", "url": "https://ejemplo.com" },
    { "@type": "WebSite", "name": "El Peso Rinde Más", "url": "https://ejemplo.com" },
    { "@type": "BreadcrumbList", "itemListElement": [] }
  ]
}
```

## Ejemplos

### FAQPage

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "¿Qué es el fondo de emergencia?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Es un ahorro reservado solo para imprevistos, equivalente a 3 a 6 meses de gastos básicos, guardado en una cuenta separada de fácil acceso."
      }
    }
  ]
}
```

### Article

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Gastos hormiga: $30 al día son $900 al mes",
  "image": "https://ejemplo.com/imagen.jpg",
  "datePublished": "2026-11-11",
  "dateModified": "2026-11-11",
  "author": { "@type": "Person", "name": "Odismar Labrada Igarza" }
}
```

### LocalBusiness (herrería o tatuaje en Tapachula)

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Nombre del taller",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Calle y número",
    "addressLocality": "Tapachula",
    "addressRegion": "Chiapas",
    "postalCode": "30700",
    "addressCountry": "MX"
  },
  "telephone": "+52-962-000-0000"
}
```

Usa los datos reales del negocio y verifica que coincidan con los de Google Business Profile.

## Validación y errores habituales

- **Herramientas**: Rich Results Test de Google, validador de schema.org y los informes de mejoras de Search Console (estos últimos los revisa Odismar o quien tenga acceso).
- **Propiedades obligatorias que faltan**: revisa la documentación de Google para cada tipo.
- **Valores no válidos**: las fechas deben ser ISO 8601 (`2026-11-11`), las URLs completas y las enumeraciones exactas.
- **El schema no coincide con el contenido visible**: es el error más frecuente y Google lo penaliza.
- **Precios o valoraciones inventadas**: nunca. Si no hay reseñas reales, no pongas `aggregateRating`.

## Implementación según la tecnología

- **Sitios estáticos**: añade el JSON-LD directamente en la plantilla HTML; usa includes o parciales para el schema que se repite.
- **Sitios dinámicos (React, Next.js)**: un componente que renderice el schema, con renderizado en el servidor para que Google lo vea.
- **CMS o WordPress**: plugins como Yoast, Rank Math o Schema Pro; o campos personalizados que generen los datos estructurados.
- **Páginas a escala**: genera el schema desde la misma plantilla de datos que la página (ver programmatic-seo), con los campos que cambian por página.

## Formato de entrega

1. **Código JSON-LD completo** para cada página, en un bloque de código listo para copiar.
2. **Checklist de pruebas**: valida en Rich Results Test; sin errores ni advertencias; coincide con el contenido de la página; todas las propiedades obligatorias incluidas.
3. **Qué no pudiste verificar**: si no puedes confirmar que el schema quedó publicado o validado, dilo y pide la URL o una captura de la prueba.

## Skills relacionadas

- **seo-audit**: SEO general, incluida la revisión de schema.
- **ai-seo**: el schema ayuda a la IA a entender el contenido.
- **programmatic-seo**: schema generado desde plantillas a escala.
- **site-architecture**: estructura de migas de pan y de navegación.

Adaptado de la skill 'schema' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
