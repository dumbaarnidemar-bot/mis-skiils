# Ejemplos de schema markup (JSON-LD)

Ejemplos completos y listos para copiar. Sustituye los valores de ejemplo por los datos reales de la página: el schema debe coincidir con el contenido visible.

## Organization

Para la página principal o "sobre mí" de la marca.

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "El Peso Rinde Más",
  "url": "https://ejemplo.com",
  "logo": "https://ejemplo.com/logo.png",
  "sameAs": [
    "https://www.facebook.com/elpeso.rinde.mas",
    "https://www.instagram.com/elpeso.rinde.mas",
    "https://www.youtube.com/@elpesorindemas"
  ],
  "contactPoint": {
    "@type": "ContactPoint",
    "contactType": "customer service",
    "email": "contacto@ejemplo.com"
  }
}
```

## WebSite (con acción de búsqueda)

Para la página principal; permite el cuadro de búsqueda en los resultados.

```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "El Peso Rinde Más",
  "url": "https://ejemplo.com",
  "potentialAction": {
    "@type": "SearchAction",
    "target": {
      "@type": "EntryPoint",
      "urlTemplate": "https://ejemplo.com/buscar?q={search_term_string}"
    },
    "query-input": "required name=search_term_string"
  }
}
```

## Article / BlogPosting

Para artículos y guías. `headline`, `image`, `datePublished` y `author` son obligatorios.

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Gastos hormiga: $30 al día son $900 al mes",
  "description": "Cómo detectar los gastos pequeños que se comen tu presupuesto.",
  "image": "https://ejemplo.com/imagen.jpg",
  "datePublished": "2026-11-11",
  "dateModified": "2026-11-11",
  "author": { "@type": "Person", "name": "Odismar Labrada Igarza" },
  "publisher": {
    "@type": "Organization",
    "name": "El Peso Rinde Más",
    "logo": { "@type": "ImageObject", "url": "https://ejemplo.com/logo.png" }
  }
}
```

## Product

Para páginas de producto, como una guía en Gumroad. `name`, `image` y `offers` son obligatorios.

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Guía: gastos hormiga",
  "description": "Guía en PDF para detectar y recortar los gastos pequeños del mes.",
  "image": "https://ejemplo.com/guia.jpg",
  "brand": { "@type": "Brand", "name": "El Peso Rinde Más" },
  "offers": {
    "@type": "Offer",
    "price": "49",
    "priceCurrency": "MXN",
    "availability": "https://schema.org/InStock",
    "url": "https://ejemplo.com/guia-gastos-hormiga"
  }
}
```

Nunca inventes `aggregateRating` ni `review`: solo si hay reseñas reales y visibles en la página.

## SoftwareApplication

Para la página de una app web como Tinta IA.

```json
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Tinta IA",
  "applicationCategory": "DesignApplication",
  "operatingSystem": "Web",
  "description": "Genera diseños de tatuaje con IA y crea stencils para tatuar.",
  "offers": { "@type": "Offer", "price": "0", "priceCurrency": "MXN" }
}
```

## FAQPage

Las preguntas y respuestas deben estar visibles en la página.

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
    },
    {
      "@type": "Question",
      "name": "¿Cuánto debería ahorrar al mes?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Una guía habitual es la regla 50/30/20: 50% necesidades, 30% gustos y 20% ahorro y pago de deudas. Ajústala a tus ingresos reales."
      }
    }
  ]
}
```

## HowTo

Para tutoriales paso a paso.

```json
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "Cómo armar tu presupuesto 50/30/20",
  "description": "Reparte tus ingresos en necesidades, gustos y ahorro en 5 pasos.",
  "step": [
    { "@type": "HowToStep", "name": "Anota tus ingresos", "text": "Suma todos tus ingresos del mes después de impuestos." },
    { "@type": "HowToStep", "name": "Lista tus gastos fijos", "text": "Renta, servicios, transporte y comida básica." },
    { "@type": "HowToStep", "name": "Calcula los porcentajes", "text": "50% necesidades, 30% gustos y 20% ahorro y deudas." },
    { "@type": "HowToStep", "name": "Ajusta", "text": "Si un grupo se pasa, recorta del grupo de gustos primero." }
  ]
}
```

## BreadcrumbList

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://ejemplo.com/" },
    { "@type": "ListItem", "position": 2, "name": "Blog", "item": "https://ejemplo.com/blog/" },
    { "@type": "ListItem", "position": 3, "name": "Gastos hormiga", "item": "https://ejemplo.com/blog/gastos-hormiga" }
  ]
}
```

## LocalBusiness

Para el taller de herrería o el estudio de tatuaje en Tapachula. Usa los datos reales y verifica que coincidan con Google Business Profile.

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Nombre del taller",
  "description": "Herrería y forja en Tapachula: puertas estructurales y trabajo manual del metal.",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Calle y número",
    "addressLocality": "Tapachula",
    "addressRegion": "Chiapas",
    "postalCode": "30700",
    "addressCountry": "MX"
  },
  "telephone": "+52-962-000-0000",
  "priceRange": "$$"
}
```

## Varios tipos en una página (@graph)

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

## Validación

- Rich Results Test: https://search.google.com/test/rich-results
- Validador de schema.org: https://validator.schema.org/
- Fechas en ISO 8601 (`2026-11-11`), URLs completas y enumeraciones exactas de schema.org.
