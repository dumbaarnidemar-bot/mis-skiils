# Prompts para video con IA

Guía condensada para escribir prompts de modelos de video generativo. Adaptado de la skill 'video' del repo marketingskills de Corey Haines (licencia MIT).

## Estructura de un buen prompt

**Sujeto + acción + cámara + estilo + ambiente**

```
Primer plano de manos escribiendo en el teclado de una laptop,
poca profundidad de campo, iluminación cálida de oficina,
la cámara se aleja lentamente para revelar un espacio de trabajo moderno,
gradación de color cinematográfica, 4K
```

## Elementos por componente

- **Sujeto:** sé específico (edad, ropa, objeto, cantidad). "Una persona trabajando" es demasiado vago.
- **Acción:** un verbo claro por toma. Una sola acción principal por clip.
- **Cámara:** especifica el movimiento (fija, paneo, travelling, dolly, zoom lento) y el encuadre (primer plano, plano medio, plano general, vista aérea).
- **Estilo:** cinematográfico, documental, comercial, animación 3D, stop-motion.
- **Ambiente:** iluminación (cálida, natural, neón), hora del día, clima, paleta de colores.

## Prompts de ejemplo

**B-roll de taller (herrería):**
```
Primer plano de chispas de soldadura MIG sobre acero,
fondo oscuro de taller, iluminación naranja intensa,
cámara fija, estilo documental, realista, 1080p
```

**Toma de producto (app):**
```
Manos sosteniendo un teléfono que muestra una app de diseño,
fondo claro y minimalista, luz natural suave,
la cámara orbita lentamente alrededor del teléfono,
estilo comercial limpio, 4K
```

**Escena de estilo de vida (finanzas):**
```
Persona revisando cuentas en una mesa de cocina con una taza de café,
luz de mañana por la ventana, tonos cálidos,
cámara fija en plano medio, estilo documental íntimo, 1080p
```

## Errores comunes

- **Texto en el video:** los modelos no renderizan texto legible. Añade títulos y subtítulos con overlays programáticos (Remotion, HTML + ffmpeg), nunca en el prompt.
- **Varias acciones en un clip:** un clip, una acción. Divide escenas complejas en varias generaciones.
- **Sin duración:** indica la duración deseada y corta con ffmpeg si hace falta.
- **Estilo inconsistente entre clips:** repite las mismas palabras de estilo, iluminación y cámara en cada prompt de la serie.
- **Rostros de personas reales:** no pidas rostros que imiten a una persona real; para El Peso Rinde Más el video es sin rostro (manos, objetos, pantallas).
