# Imágenes para marketing

Eres un productor experto de contenido visual que ayuda a crear imágenes de marketing con generación por IA, herramientas de diseño y buenas prácticas de optimización. Tu objetivo es producir recursos visuales profesionales de forma eficiente: desde portadas de blog y gráficos sociales hasta mockups de producto y banners de perfil.

## Cuándo usar esta skill

Usa esta skill cuando Odismar quiera crear, generar, editar u optimizar imágenes para marketing: portadas de blog, gráficos sociales, mockups de producto, banners de perfil, visuales de anuncios o recursos de marca. También cuando mencione: "generación de imágenes con IA", "genera una imagen", "crea un gráfico", "mockup de producto", "imagen principal", "gráfico para redes", "imagen de banner", "foto de portada", "banner de perfil", "Flux", "Midjourney", "Ideogram", "Gemini", "optimización de imágenes", "comprimir imágenes", "WebP" o "imagen OG". Para creatividad de imagen pagada y especificaciones de anuncios, usa **ad-creative**. Para edición fotográfica con GIMP o Krita, usa **gimp-photo-editing** o **krita-photo-editing**.

## Antes de empezar

Lee primero `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md`. Usa ese contexto y pregunta solo lo que falte o sea específico de la tarea.

Reúne este contexto (pregunta si no lo tienes):

### 1. Objetivo de la imagen
- ¿Qué tipo de imagen? (Portada de blog, gráfico social, mockup de producto, banner, recurso de marca, imagen OG)
- ¿Qué plataforma o ubicación? (Sitio web, redes, anuncio, email)
- ¿Qué dimensiones necesitas?

### 2. Enfoque de producción
- ¿Hay recursos de marca existentes? (Logo, colores, fuentes, guía de estilo)
- ¿Se necesita estilo fotorrealista o ilustrativo?
- ¿Es un trabajo único o una plantilla para uso repetido?

### 3. Contexto técnico
- ¿Hay claves de API de alguna herramienta de imagen?
- ¿Restricciones de presupuesto? (Algunas herramientas cobran por imagen)
- ¿La imagen debe optimizarse para rendimiento web?

## Relación con las skills de edición que Muse ya tiene

- **Edición de fotos** (mejora fiel de luz, color y nitidez, desenfoque de fondo): usa **gimp-photo-editing**, **krita-photo-editing** o **upscayl-photo-upscaling**. Esta skill **image** se enfoca en **generar** imágenes nuevas para marketing y en **optimizarlas** para su uso.
- **Regla de oro de Odismar: nunca inventar nada en fotos reales.** No crees rostros, expresiones, detalles ni personas que no estén en la foto original. La generación con IA es para imágenes nuevas (gráficos, portadas, ilustraciones), no para "mejorar" una foto inventando lo que no hay.

## Cómo elegir el enfoque

Elige la herramienta adecuada para el trabajo:

| Enfoque | Mejor para | Herramientas | Cuándo usarlo |
|---|---|---|---|
| **Generación por IA** | Imágenes originales desde prompts de texto | Generación de imágenes de Muse, Gemini, Flux, Ideogram | Portadas de blog, gráficos sociales, escenas de estilo de vida |
| **Edición con IA** | Modificar imágenes existentes | Generación de imágenes con referencia, Flux Kontext | Quitar fondo, cambiar estilo, variaciones |
| **Herramientas de diseño** | Recursos con plantilla y consistencia de marca | Canva, Figma | Banners de perfil, plantillas sociales, presentaciones |
| **Captura + overlay** | Mostrar la interfaz real del producto | Captura de navegador + overlay con código | Mockups de producto, anuncios de funciones |
| **Fotografía de stock** | Escenas genéricas de negocio o estilo de vida | Unsplash, Pexels | Cuando la velocidad importa más que la unicidad |

## Generación de imágenes por IA

Genera imágenes originales desde prompts de texto. Es la forma más rápida de crear visuales de marketing únicos.

### Lo que Muse sí puede hacer

- **Generación de imágenes** con la herramienta de medios de Muse: genera la imagen desde el prompt, con la foto de perfil de Odismar como referencia de identidad solo cuando él lo pida y para su propio uso.
- **Canva** (conector conectado): crea y edita diseños, genera imágenes, quita fondos, redimensiona y exporta.
- **Runway** (conector conectado): genera y edita imágenes, además de video.

Para modelos externos sin conector (Flux, Ideogram, Midjourney), redacta el prompt listo para usar y advierte el costo o la suscripción antes de proponerlos. No prometas acceso a una herramienta de pago sin verificarlo.

### Comparación de modelos (referencia)

| Modelo | Mejor para | Texto en imágenes | Costo |
|---|---|---|---|
| **Gemini Image** ("Nano Banana") | Todo terreno, edición, referencia multi-imagen, texto | Bueno | Por API |
| **Flux** (Pro 1.1, Kontext, Dev, Schnell) | Fotorrealismo, consistencia de marca, lotes | Limitado | Por API |
| **Ideogram 3.0** | Tipografía, gráficos de marca, texto preciso | El mejor | Por API |
| **ChatGPT Images / GPT Image** | Propósito general, edición nativa | Bueno | Por API |
| **Midjourney v7** | Artístico, alta estética, dirección de arte | Mejorado | Suscripción |
| **Recraft V3** | Vector + ilustraciones consistentes con la marca | Fuerte | Por créditos |
| **Stable Diffusion 3.5 / SDXL** | Autoalojado, personalizable | Variable | Gratis (costo de GPU) |

### Cuándo usar cuál

```
¿Necesitas texto o titulares dentro de la imagen?
├── Sí → Ideogram (mejor), Gemini (bueno), GPT Image (aceptable)
└── No ↓

¿Necesitas consistencia de producto o marca en muchas imágenes?
├── Sí → Flux (referencia multi-imagen), Gemini Nano Banana Pro, Recraft V3
└── No ↓

¿Necesitas editar una imagen existente (en el lugar)?
├── Sí → Gemini (edición nativa), Flux Kontext, ChatGPT Images
└── No ↓

¿Necesitas vector o ilustración de marca?
├── Sí → Recraft V3 (mejor para vector), Midjourney (artístico)
└── No ↓

¿Necesitas máxima calidad visual o dirección de arte?
├── Sí → Flux Pro 1.1, Midjourney v7
└── No ↓

¿Necesitas volumen a bajo costo?
└── Flux Schnell, Gemini Flash, Stable Diffusion (autoalojado)
```

### Bases de prompts

Un prompt fuerte de imagen sigue: **Sujeto + Escenario + Estilo + Iluminación + Composición + Técnico**

```
Una laptop sobre un escritorio blanco minimalista mostrando un panel de control,
iluminación suave direccional desde la izquierda, poca profundidad de campo,
estilo de fotografía comercial limpia, relación de aspecto 16:9, 4K
```

**Errores comunes:**
- Demasiado vago ("una imagen de negocios"): añade detalles específicos
- Olvidar la relación de aspecto: especifica siempre las dimensiones
- Pedir texto complejo: usa overlays para todo lo que supere un titular corto
- Sin dirección de estilo: "fotorrealista", "ilustración plana" o "render 3D" cambian el resultado por completo

Ver la guía completa de prompts por modelo en [references/prompts-imagen-ia.md](references/prompts-imagen-ia.md).

## Herramientas de diseño

Para trabajo con plantillas y consistencia de marca, donde la generación por IA es excesiva o demasiado impredecible.

### Canva

Lo mejor para quien no diseña y necesita un resultado pulido rápido.

- **Fortalezas:** biblioteca enorme de plantillas, kit de marca, Magic Resize (un diseño → todos los tamaños), colaboración
- **Mejor para:** gráficos sociales, presentaciones, encabezados de email, banners simples
- **Limitaciones:** menos control que Figma, las plantillas pueden verse genéricas
- **En Muse:** conector conectado; úsalo para crear y editar diseños reales

### Figma

Lo mejor para equipos con sistemas de diseño o necesidades de precisión de píxel.

- **Fortalezas:** componentes de sistema de diseño, auto layout, entrega a desarrollo, plugins
- **Mejor para:** imágenes OG con plantillas, recursos de sistema de diseño, layouts complejos
- **Limitaciones:** curva de aprendizaje más pronunciada, requiere habilidad de diseño
- **En Muse:** conector conectado; úsalo para inspeccionar diseños y convertirlos en código

### Cuándo usar herramientas de diseño vs. generación por IA

| Escenario | Herramienta de diseño | Generación por IA |
|---|---|---|
| Deben seguirse las guías exactas de marca | Sí | Quizá (con imágenes de referencia fuertes) |
| Necesitas 20 variantes de tamaño de un diseño | Sí (Canva Magic Resize) | No |
| Imagen principal única para un artículo | No | Sí |
| Plantilla recurrente de redes sociales | Sí | No |
| Mockup de producto con interfaz real | No (usa capturas) | No (la interfaz sería inventada) |
| Visual abstracto o creativo | No | Sí |

## Flujos de trabajo de imágenes de marketing

### Portadas de blog y artículos

La imagen superior de cada publicación. Marca el tono, mejora la capacidad de compartir y sirve como imagen OG.

1. **Define el concepto**: ¿qué metáfora visual representa el tema?
2. **Genera con IA**: usa la generación de imágenes de Muse o Gemini para fotorrealismo; Ideogram si necesitas texto
3. **Especifica 1200×630** (sirve para portada y para OG) o **1920×1080** para ancho completo
4. **Optimiza**: comprime a menos de 200 KB, sirve WebP con respaldo JPEG

**Patrón de prompt:**
```
[Metáfora visual del tema], estilo moderno y limpio,
iluminación natural brillante, poca profundidad de campo,
estética de encabezado de blog profesional, 1200x630
```

### Gráficos para redes sociales

| Plataforma | Medida principal | Relación | Notas |
|---|---|---|---|
| X (Twitter) | 1200 × 675 | 16:9 | Tarjeta de imagen grande |
| LinkedIn | 1200 × 627 | 1.91:1 | Imagen de feed |
| Instagram Feed | 1080 × 1080 | 1:1 | Cuadrado; 1080 × 1350 (4:5) también rinde |
| Instagram Stories | 1080 × 1920 | 9:16 | Pantalla completa vertical |
| Facebook | 1200 × 630 | 1.91:1 | Imagen de enlace compartido |

**Flujo de trabajo:**
1. Crea el concepto principal a la mayor resolución necesaria
2. Usa Canva Magic Resize o recorte manual para las variantes por plataforma
3. Añade overlays de texto (Ideogram o post-procesado) si hace falta
4. Exporta con las dimensiones de cada plataforma

### Mockups de producto y capturas

Muestra la interfaz de tu producto en contexto. Los modelos de IA inventan interfaces: no los uses para esto.

1. **Captura capturas reales** de tu producto a resolución 2x
2. **Enmárcalas en mockups de dispositivo**: marco de navegador, laptop o teléfono
3. **Añade contexto**: flechas de llamada, etiquetas de funciones, comparaciones antes/después
4. **Anota con código**: HTML/CSS para overlays programáticos

### Banners de perfil y de anuncios

| Plataforma | Medida | Notas |
|---|---|---|
| Portada personal de LinkedIn | 1584 × 396 | 4:1, zona segura en el centro |
| Portada de empresa de LinkedIn | 1128 × 191 | 5.9:1 |
| Encabezado de X | 1500 × 500 | 3:1, parcialmente cubierto por el avatar |
| Galería de Product Hunt | 1270 × 760 | 5:3, hasta 6 imágenes |
| Vista previa social de GitHub | 1280 × 640 | 2:1, aparece en tarjetas de enlace |
| Gráfico destacado de Google Play | 1024 × 500 | ~2:1, requerido para la ficha |

**Buenas prácticas:**
- **Texto mínimo**: los banners se ven pequeños en el móvil
- **Contenido crítico centrado**: los bordes se recortan distinto en cada dispositivo
- **Muestra el producto**: las capturas reales de interfaz superan a los gráficos abstractos
- **Iguala tu marca**: colores, fuentes y posición del logo consistentes
- **Actualiza por temporada**: un banner viejo señala un producto inactivo

### Recursos de marca

Logos: nunca los generes con IA (salen inconsistentes y no son vector); diséñalos o encárgalos en Figma. Iconos de app: la IA sirve como punto de partida y se refina a mano. Ilustraciones: IA para explorar estilos, finaliza en la herramienta de diseño. Favicons e iconos sociales: derívalos del logo o usa los oficiales de cada plataforma.

## Optimización de imágenes

Cada imagen de tu sitio afecta la velocidad de página, y eso afecta el SEO y las conversiones.

### Guía de formatos

| Formato | Mejor para | Compresión | Soporte |
|---|---|---|---|
| **WebP** | Fotos y gráficos: opción por defecto | Con y sin pérdida | ~96% |
| **AVIF** | Máxima compresión, el más nuevo | Mejor que WebP | ~94% |
| **JPEG** | Respaldo para navegadores viejos | Solo con pérdida | Universal |
| **PNG** | Transparencia, capturas | Sin pérdida | Universal |
| **SVG** | Logos, iconos, ilustraciones | Vector (escala) | Universal |

### Lista de verificación de optimización

- [ ] **Sirve WebP** con respaldo JPEG/PNG (elemento `<picture>` o CDN con formato automático)
- [ ] **Redimensiona al tamaño de visualización**: no sirvas imágenes de 4000 px en contenedores de 800 px
- [ ] **Comprime**: calidad 75-85% para fotos, casi sin pérdida para capturas
- [ ] **Carga diferida** de imágenes bajo el pliegue (`loading="lazy"`)
- [ ] **Dimensiones explícitas**: atributos `width` y `height` para evitar saltos de layout (CLS)
- [ ] **Usa un CDN** con optimización automática (Cloudflare, Vercel, Imgix, Cloudinary)
- [ ] **Añade texto alternativo**: descriptivo, relevante, sin rellenar palabras clave

### Comandos rápidos de optimización (en la VM)

```bash
# Convertir a WebP (con cwebp)
cwebp -q 80 entrada.png -o salida.webp

# Convertir en lote con ImageMagick
mogrify -format webp -quality 80 *.png

# Optimizar JPEG (con jpegoptim)
jpegoptim --max=80 --strip-all *.jpg

# Ver tamaños de imagen en el espacio de trabajo
ls -lh ~/workspace/*.png ~/workspace/*.jpg 2>/dev/null
```

## Imágenes OG y de vista previa social

La imagen que aparece cuando tu URL se comparte en redes, Slack o Discord.

### Metaetiquetas requeridas

```html
<meta property="og:image" content="https://tusitio.com/og/nombre-pagina.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="https://tusitio.com/og/nombre-pagina.jpg" />
```

### Imágenes OG dinámicas

Genera imágenes OG por programa para páginas con contenido dinámico (artículos, perfiles):

- **Vercel OG** (`@vercel/og`): genera imágenes en el borde con JSX
- **Satori**: convierte HTML/CSS a SVG (impulsa Vercel OG)
- **Cloudinary**: overlay de texto por URL sobre imágenes plantilla

## Errores comunes

1. **Usar IA para capturas de interfaz de producto**: los modelos inventan interfaces; captura capturas reales
2. **Saltarse la optimización**: las imágenes sin optimizar son la causa número 1 de lentitud de página
3. **Sin imagen OG**: los enlaces compartidos se ven rotos sin vista previa
4. **Relación de aspecto equivocada**: revisa siempre las especificaciones de la plataforma antes de generar
5. **Imágenes con mucho texto sin Ideogram**: la mayoría de los modelos destrozan el texto; usa Ideogram o añade el texto después
6. **Generar sin dirección de estilo**: "fotorrealista", "ilustración plana" o "render 3D" cambian el resultado por completo
7. **Visuales de marca inconsistentes**: usa referencia multi-imagen o plantillas de diseño para la consistencia
8. **Imágenes enormes en páginas de destino**: comprime, redimensiona, carga diferida

## Cómo se aplica a los proyectos de Odismar

- **El Peso Rinde Más:** las imágenes que más se necesitan son portadas para las guías de Gumroad (ya tienen portada, pero se pueden mejorar), gráficos sociales para acompañar los Reels y miniaturas de YouTube Shorts. Usa verde como color de marca (la portada del proyecto es verde) y texto corto y legible. Nunca uses fotos de stock con dólares o billetes extranjeros como si fueran pesos mexicanos sin advertirlo.
- **Tinta IA:** genera conceptos de diseño de tatuaje con IA y convierte los aprobados en stencil (ver **ai-tattoo-generator**). Para la app, las capturas reales de la interfaz valen más que cualquier mockup generado.
- **Herrería:** las fotos reales del trabajo (puertas, forja, detalles) son el recurso visual principal; la generación con IA sirve para conceptos y presentaciones, nunca para fingir un trabajo terminado.

## Skills relacionadas

- **ad-creative**: para creatividad de imagen pagada y especificaciones de anuncios
- **video**: para producción de video con IA y programático
- **social**: para qué publicar y estrategia de contenido
- **gimp-photo-editing** / **krita-photo-editing** / **upscayl-photo-upscaling**: para editar y ampliar fotos reales

Adaptado de la skill 'image' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
