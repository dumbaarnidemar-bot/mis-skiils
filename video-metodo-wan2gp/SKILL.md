---
name: video-metodo-wan2gp
description: "Generar video con el motor de Muse aplicando el método de Wan2GP: imagen de referencia fija, prompt de movimiento en inglés, escenas por ventanas y verificación cuadro por cuadro. Úsala cuando Odismar pida generar video con IA siguiendo el método Wan2GP, o cuando un video generado salga con el personaje o el estilo cambiados."
---

# Método Wan2GP para generar video con el motor de Muse

Origen: repositorio `~/workspace/repos/wan2gp` (WanGP v20, DeepBeepMeep), estudiado el 20 nov 2026. Documentos fuente: `docs/PROMPTS.md` y los perfiles por defecto `defaults/ti2v_2_2_fastwan.json`, `defaults/i2v_2_2.json`, `defaults/t2v_2_2.json`.

## Qué transfiere esta skill y qué no

- Esta skill transfiere el método de Wan2GP: cómo escribir el prompt, cómo sostener un personaje entre escenas y cómo verificar el resultado.
- No transfiere el modelo. El motor aquí en Muse es otro (el motor de Muse). Los números internos de Wan (pasos, CFG, flow shift) no se copian tal cual; informan la disciplina del prompt, no los parámetros.
- Lo que Wan2GP tampoco resuelve: texto o cifras exactas dentro del video generado. Ningún modelo de video las escribe bien. Para cifras, subtítulos y texto en pantalla se sigue usando ffmpeg, como manda `video-profesional-redes`. **Excepción (23 nov 2026, TikTok): en los videos del nicho los subtítulos ya NO se queman con ffmpeg — se ponen en TikTok al subirlo (fuente y animación que mejor queden, verificando contra el SRT).**

## Decidir text-to-video o image-to-video

- Usa image-to-video cuando ya existe una imagen de referencia del personaje o la escena. La imagen lleva el aspecto, la composición y el estilo. El prompt solo describe movimiento, acción, cámara y evolución de la escena.
- Usa text-to-video solo cuando no hay imagen de referencia. Ahí el prompt sí lleva la descripción completa de la escena.
- Para editar un video o imagen que ya existe, el prompt es una instrucción con verbos de acción (add, remove, replace, change, turn, rotate, recolor, relight) y dice qué debe quedar sin cambios.

## Escribir el prompt

- Escribe el prompt en inglés. Los modelos de video entienden mejor el inglés que el español.
- En image-to-video, no vuelvas a describir lo que ya se ve en la imagen. Describe solo lo que se mueve.
- Mal: `a man with a hat and long coat standing in the rain at night`.
- Bien: `the man lowers his head, rain falls steadily, and the camera slowly pushes in`.
- Abre cada prompt con un bloque de estilo fijo, repetido palabra por palabra en todas las escenas del mismo video. Ese bloque es lo que sostiene la consistencia.
- Ejemplo de bloque de estilo para el nicho de TikTok: `Pencil sketch drawing, black and white only, no color. The same man with a hat and long coat, completely alone. No other people, no text.`
- Nombra el movimiento de cámara en el prompt, en palabras simples: `camera slowly pushes in`, `camera pulls back`, `slow pan left`, `static camera`, `gentle handheld rhythm`, `tilt up`.
- Para un clip con varios momentos, usa el formato de línea de tiempo, un momento por línea: `(at 0 seconds: the man stands by the lamppost, camera static)`, `(at 2 seconds: he lowers his head as the rain gets heavier)`, `(at 4 seconds: the camera shifts to a side angle)`.
- Agrega siempre lo que NO debe aparecer: `no color, no text, no other people, no deformed hands, no extra fingers, no morphing face`.
- **La historia visual es una historia aparte (regla de Odismar, 24 nov 2026):** en La Chica Sola las escenas cuentan la historia de la muchacha (el arco de 75 escenas) — no son una ilustración literal del monólogo; la cadena visual debe seguir avanzando video a video aunque el monólogo hable de otra cosa.
- **La duración la manda el monólogo (regla de Odismar, 24 nov 2026):** no hay que forzar el corte a un número exacto — 45 s se puede estirar hasta 50, 52 o 53 s si hace falta para no cortar una frase importante. El monólogo termina en frase completa, y el armado se ajusta a esa duración (con el método de transiciones suaves: se estiran los clips con `setpts` lo necesario, o se recorta el audio solo hasta una frase completa). Nunca recortar una frase importante para cuadrar un número redondo.
- Antes de generar, expande la idea corta a un párrafo cinematográfico y revísalo. Nunca generes con un prompt que no leíste completo.

## Escenas múltiples y continuidad

- Un video largo se arma por ventanas: una línea de prompt por escena o momento, en orden.
- Cada escena dura unos 10 segundos (el motor de Muse entrega ~10 s por clip). Cambia solo el prompt de movimiento.
- Método de continuación (proyecto TikTok, desde 21 nov 2026): la imagen de referencia de cada escena es el último fotograma de la misma escena del video anterior. El personaje se mantiene fiel a la imagen de referencia inicial del proyecto; el último fotograma solo dice dónde quedó la escena.
- Entre escenas, el corte es duro: la escena nueva empieza sin arrastre visual de la anterior. En el armado final las escenas se concatenan con ffmpeg.
- **Transiciones suaves — método estándar desde el V19 v4 (24 nov 2026, aprobado por Odismar):** NUNCA rellenar con `tpad=stop_mode=clone` — deja la imagen congelada 1 s o más al final de cada escena y eso se ve como un tropiezo/brinco (comprobado: dos cuadros con 0.7 s de diferencia salen idénticos, diff 0.00). En su lugar: estirar cada clip con `setpts` (p. ej. `setpts=1.14*PTS` → 10 s pasan a 11.4 s de movimiento real; el 14% más lento es imperceptible en material lento) y unir con `xfade=transition=fade:duration=0.5` DURANTE el movimiento en ambos lados. Para 5 escenas y 55 s de audio: offsets 10.9 / 21.8 / 32.7 / 43.6 → 55.0 s exactos. **OJO:** `xfade` sube el pix_fmt a yuv444p (perfil High 4:4:4), que el móvil no reproduce — siempre poner `format=yuv420p` después del último xfade. Verificar que no haya congelado comparando dos cuadros con 0.7 s de diferencia dentro de una cola de escena (diff debe ser > 0, como en movimiento). **Excepción (V20 v3, 24 nov 2026):** cuando dos escenas seguidas saltan mucho de escala (una termina lejos/pequeña y la siguiente empieza cerca/grande), el fundido deja un FANTASMA gigante superpuesto — ahí va CORTE DURO en esa transición (xfade de 0.04 s, un solo cuadro de mezcla), no dissolve; los demás fundidos quedan suaves.
- Para probar movimientos, usa la misma imagen de referencia con varios prompts distintos y quédate con el mejor. No cambies la imagen y el prompt a la vez, porque no sabrás qué fue lo que falló.
- Si una escena sale con el personaje cambiado, el problema es casi siempre el prompt: re-describió al personaje o no repitió el bloque de estilo. Corrige el prompt, no la imagen.

## Generar con el motor de Muse

- Genera cada escena como un clip corto separado, vertical 9:16 para TikTok y Reels. El motor de Muse entregó clips de ~10 segundos en la primera prueba (20 nov 2026): una escena = un clip de ~10 s.
- Pasa siempre la imagen de referencia y el prompt en inglés, con el bloque de estilo fijo al inicio.
- Para TikTok, el clip sale en blanco y negro, sin color, como manda la regla permanente.
- **Motor decidido (20 nov 2026): el de Muse (`media.generate_video`).** fal.ai queda descartado por decisión de Odismar: no se pide ni se usa su API key, y la skill `fal-ai-media` no se usa para este proyecto. Runway queda como alternativa solo si Odismar lo pide.
- Guarda cada clip generado con nombre de escena y número, para poder reintentar una sola escena sin rehacer el video entero.

## Verificar antes de mostrar

- Revisa el clip completo, cuadro por cuadro, antes de enseñárselo a Odismar. Cero errores: estilo, personaje, secuencia y movimiento.
- Comprueba que el personaje sea el mismo en todas las escenas, que no aparezca color en un video de TikTok, que no haya texto inventado y que el movimiento no deforme manos ni cara.
- Si un cuadro falla, regenera solo esa escena con el prompt corregido. No entregues un video con un cuadro roto esperando que no se note.
- Los Reels de El Peso Rinde Más no se generan con este método: llevan cifras exactas y subtítulos, y eso se arma con ffmpeg sobre clips, nunca dentro del video generado.

## Available connectors

- [Runway](/opt/hatch/connectors/runway_mcp/CONNECTOR.md) for video generation with Runway models from Muse.
- [fal.ai media skill](~/workspace/custom-skills/fal-ai-media/SKILL.md) for text and image to video with Seedance, Kling and Veo 3 through fal.ai.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Related skills

- `video-profesional-redes` for the full social video package (hook, script, on-screen text, voice, music, description) and the standing rules (Helio voice, TikTok always black and white, zero errors, nothing publishes without approval).
- `fal-ai-media` for the fal.ai video models and their parameters.
- `social-publishing` for publishing or scheduling a finished video once Odismar approves it.
