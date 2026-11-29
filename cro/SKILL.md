# Optimización de la tasa de conversión (CRO)

## Cuándo usar esta skill

- Usa esta skill cuando Odismar quiera mejorar la conversión de una página o un formulario: página principal, landing, página de precios, página de una guía de Gumroad, formulario de contacto o de cotización de herrería.
- Frases que la activan: "esta página no convierte", "mejora las conversiones", "nadie compra la guía", "el formulario no lo llenan", "por qué no venden", "CRO", "tasa de conversión baja".
- No la uses para el flujo de registro en sí (usa `signup`), el onboarding posterior (usa `onboarding`) ni popups (usa `popups`).

## Antes de empezar

- Lee primero `~/workspace/user/product-marketing.md` si existe, además de `~/MEMORY.md` y `~/USER.md`. Usa ese contexto y solo pregunta lo que falte.
- Si Odismar te comparte una URL pública (una página de Gumroad, una landing, un perfil), léela con `browser.open` para analizar el contenido real antes de opinar. No inventes cifras de conversión ni de tráfico.
- Identifica antes de recomendar nada:
  - **Tipo de página**: principal, landing, precios, guía/producto, blog, contacto.
  - **Objetivo principal de conversión**: comprar, registrarse, pedir cotización, descargar, suscribirse, contactar.
  - **Origen del tráfico**: orgánico, pago, correo, redes sociales (Facebook, Instagram, YouTube).
  - **Tasa actual y meta**, si las conoce Odismar. Si no las conoce, dilo y trabaja con criterios cualitativos.

## Marco de análisis (en orden de impacto)

### 1. Claridad de la propuesta de valor (mayor impacto)

- ¿Un visitante entiende en 5 segundos qué es esto y por qué le importa?
- ¿El beneficio principal es claro, específico y diferente?
- ¿Está escrito en el lenguaje del cliente, no en jerga de la empresa?
- Problemas típicos: hablar de características en vez de beneficios, ser demasiado vago o demasiado ingenioso, querer decirlo todo a la vez.

### 2. Titular

- ¿Comunica la propuesta de valor central?
- ¿Es lo bastante específico para significar algo?
- ¿Coincide con el mensaje de la fuente de tráfico?
- Patrones fuertes:
  - Enfocado en resultado: "Consigue [resultado deseado] sin [dolor]".
  - Concreto: incluye números, plazos o detalles.
  - Prueba social: "Únete a más de 10,000 personas que…" (solo con cifras reales y verificables).

### 3. CTA: ubicación, texto y jerarquía

- ¿Hay una sola acción principal clara?
- ¿Se ve sin hacer scroll?
- ¿El texto del botón comunica valor, no solo acción?
  - Débil: "Enviar", "Regístrate", "Más información".
  - Fuerte: "Empieza gratis", "Quiero mi guía", "Ver precios".
- ¿Hay una jerarquía lógica entre CTA principal y secundario?
- ¿Se repite el CTA en los puntos clave de decisión?

### 4. Jerarquía visual y lectura rápida

- ¿Alguien que solo escanea la página capta el mensaje principal?
- ¿Los elementos importantes son visualmente prominentes?
- ¿Hay suficiente espacio en blanco?
- ¿Las imágenes apoyan el mensaje o distraen?

### 5. Confianza y prueba social

- Busca: logos de clientes reconocibles, testimonios específicos y atribuidos, fragmentos de casos con números reales, puntuaciones y conteos de reseñas, sellos de seguridad cuando apliquen.
- Ubícalos cerca de los CTA y después de cada afirmación de beneficio.
- Nunca inventes testimonios, cifras ni reseñas.

### 6. Objeciones

- Objeciones habituales: precio/valor, "¿funcionará en mi caso?", dificultad de uso, "¿y si no funciona?".
- Respóndelas con: sección de preguntas frecuentes, garantías, comparativas, transparencia del proceso.

### 7. Puntos de fricción

- Demasiados campos en el formulario, pasos siguientes poco claros, navegación confusa, datos obligatorios innecesarios, mala experiencia en móvil, carga lenta.

## Marcos por tipo de página

- **Página principal**: posicionamiento claro para visitantes fríos; camino rápido a la conversión más común; atiende a quien está listo para comprar y a quien aún investiga.
- **Landing**: coincidencia de mensaje con la fuente de tráfico; un solo CTA (quita la navegación si es posible); argumento completo en una página.
- **Página de precios**: comparación clara de planes, plan recomendado señalado, responde "¿cuál plan me conviene?".
- **Página de guía o producto**: conecta cada característica con su beneficio, usa ejemplos y casos, camino claro a comprar o probar.
- **Publicación de blog o video**: CTA contextual según el tema, CTA dentro del contenido en puntos naturales de pausa.

## Optimización de formularios

- Cada campo cuesta conversión: 3 campos es la base; 4-6 campos reducen la finalización ~10-25%; 7 o más, ~25-50%.
- Para cada campo pregunta: ¿es imprescindible antes de ayudar? ¿Se puede conseguir de otra forma? ¿Se puede pedir después?
- Valida en línea (no solo al enviar), con mensajes de error específicos, sin borrar el formulario al fallar.
- Etiquetas visibles siempre (los placeholders desaparecen al escribir); placeholders solo para ejemplos.
- En móvil: objetivos táctiles de 44 px o más, teclado adecuado por campo (correo, teléfono), autocompletado, una sola columna.
- Detalle completo de campos, formularios multipaso y manejo de errores: consulta `references/formularios.md`.

## Formato de salida

Organiza tus recomendaciones así:

### Ganancias rápidas (hazlo ahora)

Cambios fáciles con impacto inmediato probable.

### Cambios de alto impacto (prioriza)

Cambios mayores que requieren más esfuerzo pero mejoran mucho la conversión.

### Ideas para probar

Hipótesis para probar con A/B en vez de asumirlas (usa la skill `ab-testing` para diseñar el test).

### Alternativas de texto

Para los elementos clave (titulares, CTA), ofrece 2-3 alternativas con su justificación.

## Preguntas para Odismar

- ¿Cuál es tu tasa de conversión actual y tu meta?
- ¿De dónde viene el tráfico?
- ¿Cómo es el flujo después de esta página (registro, compra, contacto)?
- ¿Tienes datos de usuarios, mapas de calor o grabaciones de sesión?
- ¿Qué has probado ya?

## Límites honestos

- Muse no tiene acceso a la analítica de sitios que Odismar no controla ni puede instalar herramientas de medición en ellos. Si no hay datos reales de tráfico y conversión, la auditoría es cualitativa: basada en la página visible, en buenas prácticas y en el contexto de marketing.
- Para medir de verdad, Odismar (o quien administre el sitio) debe compartir capturas de su analítica o conectar la herramienta correspondiente.
- Si quieres un prototipo para probar un cambio antes de tocar la página real, puedes construirlo como artefacto web interactivo y mostrárselo a Odismar.

## Notas para los proyectos de Odismar

- **El Peso Rinde Más**: las "páginas" principales son las descripciones de las guías de Gumroad y los enlaces en bio. Aplica este marco a la descripción de cada guía ($49 MXN): titular con resultado concreto, un solo CTA ("Consigue la guía"), objeciones ("¿qué incluye?", "¿cómo la recibo?") y prueba social real cuando exista. Contenido educativo, nunca asesoría personal; no prometas ganancias.
- **Tinta IA y herrería**: un formulario de cotización corto (nombre, WhatsApp, qué necesita) convierte más que uno largo; pide medidas y fotos después, por mensaje.
- Nada se publica ni se cambia en una página real sin la aprobación explícita de Odismar.

## Skills relacionadas

- `signup`: si el problema está en el registro en sí.
- `popups`: si la estrategia incluye popups.
- `ab-testing`: para probar los cambios recomendados con rigor.

Adaptado de la skill 'cro' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
