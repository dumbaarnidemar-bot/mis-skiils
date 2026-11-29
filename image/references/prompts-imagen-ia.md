# Prompts para imágenes con IA

Guía condensada para escribir prompts de modelos de imagen generativa, por modelo. Adaptado de la skill 'image' del repo marketingskills de Corey Haines (licencia MIT).

## Estructura de un buen prompt

**Sujeto + escenario + estilo + iluminación + composición + técnico**

```
Una laptop sobre un escritorio blanco minimalista mostrando un panel de control,
iluminación suave direccional desde la izquierda, poca profundidad de campo,
estilo de fotografía comercial limpia, relación de aspecto 16:9, 4K
```

## Por modelo

### Gemini Image ("Nano Banana")
- Mejor todo terreno y para editar imágenes existentes.
- Acepta referencia multi-imagen: sube 1-3 imágenes de referencia y describe qué conservar.
- Texto corto en la imagen: funciona bien para titulares de pocas palabras.
- Prompt de edición: "Mantén la composición y cambia solo [elemento]".

### Flux (Pro 1.1, Kontext, Dev, Schnell)
- Fotorrealismo y consistencia de marca con referencia multi-imagen.
- Kontext es para edición en la imagen (cambia un elemento sin tocar el resto).
- Schnell es la opción barata y rápida para volumen.
- Texto en imagen: limitado; mejor añadirlo después con Canva o código.

### Ideogram 3.0
- El mejor para tipografía y texto preciso dentro de la imagen.
- Úsalo para gráficos con titulares, portadas con texto y anuncios con texto.
- Escribe el texto exacto entre comillas en el prompt.

### Midjourney v7
- Artístico y de alta estética; mejor para dirección de arte e ilustración.
- Usa parámetros de relación de aspecto (`--ar 16:9`) y de estilo.
- No es ideal para texto ni para consistencia de marca exacta.

### Recraft V3
- Vector e ilustración consistente con la marca.
- Mejor para iconos, ilustraciones de marca y recursos de diseño.

## Patrones de prompt por uso

**Portada de blog (1200 × 630):**
```
[Metáfora visual del tema], estilo moderno y limpio,
iluminación natural brillante, poca profundidad de campo,
estética de encabezado de blog profesional, 1200x630
```

**Gráfico social (1080 × 1080):**
```
[Concepto central], fondo de color sólido [color de marca],
composición centrada con espacio vacío arriba para el titular,
estilo plano minimalista, 1:1
```

**Miniatura de video (1280 × 720):**
```
[Escena de alto contraste con un elemento central claro],
colores saturados, composición a la derecha con espacio a la izquierda para texto,
estilo llamativo de miniatura de YouTube, 16:9
```

## Errores comunes

- **Texto largo en la imagen:** casi todos los modelos lo destrozan. Texto corto con Ideogram, o añade el texto después.
- **Sin relación de aspecto:** especifica siempre las dimensiones.
- **Prompt vago:** "una imagen de negocios" no da nada usable; describe sujeto, escenario y estilo.
- **Interfaz de producto:** los modelos inventan interfaces. Usa capturas reales para mockups.
- **Inconsistencia entre imágenes:** reutiliza la misma descripción de estilo y las mismas imágenes de referencia en cada generación.
