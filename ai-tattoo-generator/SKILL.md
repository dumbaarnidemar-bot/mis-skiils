# Generar tatuajes y stencil con IA

## Usa el repositorio copiado

- Usa la copia local en `~/workspace/repos/ai-tattoo-generator` cuando necesites la interfaz, el flujo o el tema de la app.
- Recuerda que esa copia es el repositorio `https://github.com/BcanGRG/AI-Tattoo-Generator`, commit `535475a`, con 100 archivos y 604 KB, copiado el 15 Nov 2026.
- No copies todo el repositorio dentro de la habilidad ni dentro de un mensaje, porque la habilidad es un método corto y el repositorio ya vive en `~/workspace/repos/ai-tattoo-generator`.
- Actualiza la copia con `git pull` en `~/workspace/repos/ai-tattoo-generator` solo cuando el usuario lo pida, y anota el nuevo commit antes de usarlo.

## Entiende qué es y qué no es este repo

- Este repo es solo la interfaz de una app Android en Kotlin con Jetpack Compose, no un generador que funcione solo.
- La pantalla de generar tiene un campo para describir el tatuaje, una sección para elegir estilo, una sección de diseño avanzado y un botón de generar.
- El botón de generar no hace nada en el código, porque su `onClick` está vacío, y tampoco hay ViewModel, repositorio, servicio de API ni base de datos en uso.
- La sección de estilos repite 10 veces el mismo elemento, y ese elemento siempre dice Watercolor, así que no tomes esos 10 cuadros como 10 estilos reales.
- La pantalla de mis tatuajes solo muestra el texto My Tattoos Screen, sin lista ni guardado real.
- El proyecto declara Retrofit, Room, Hilt y Firebase Analytics en sus dependencias, pero el código no los usa para generar nada.
- No hay README en el repo, no hay archivo `google-services.json`, no hay clave de API y no hay modelo de imagen en el código.
- No prometas que esta app genera tatuajes por sí sola, porque en este estado no genera nada.

## Genera el diseño aquí, con lo que sí funciona

- Genera el diseño nuevo con `media.generate_image`, con la descripción exacta que dé Odismar.
- Pide siempre antes de generar: qué dibujo, qué estilo, qué tamaño aproximado, en qué parte del cuerpo va y si es solo líneas o con sombra y color.
- Usa palabras simples de estilo, como tradicional, blackwork, acuarela, geométrico, realista, minimalista o tribal, y no inventes un estilo que Odismar no pidió.
- Di siempre en el mismo mensaje qué parte es generada con IA y qué parte es original de Odismar.
- Revisa el diseño con tus propios ojos antes de entregarlo, y compáralo con lo que Odismar pidió palabra por palabra.
- Guarda el diseño en `~/workspace/edicion-fotos/` cuando pertenece a su trabajo de tatuajes, con un nombre claro y la fecha.
- Nada se tatúa sin que Odismar lo apruebe, así que muestra el diseño y espera su sí explícito antes de hacer el stencil final.

## Respeta la regla de no inventar en fotos reales

- Nunca inventes nada en una foto real del usuario.
- No crees rostros, expresiones, personas, objetos ni detalles que no estén en la foto original.
- Solo mejora lo que ya existe en una foto para tatuaje, con luz, contraste y nitidez, y sin cambiar a las personas.
- Si una cara no se ve en la original, déjala sin ver, y si una persona está de perfil y en sombra, déjala de perfil y en sombra.
- Cuando uses inteligencia artificial para mejorar una foto, di en el mismo mensaje que solo mejoraste y que no inventaste nada.
- Si el resultado inventa algo, bórralo de la entrega, avisa al usuario y vuelve a la versión fiel.
- En un diseño nuevo de tatuaje sí se puede crear con IA, pero dilo claro, porque un diseño nuevo no es una foto real.

## Convierte un diseño en stencil

- Primero analiza bien la muestra: en los stencil de referencia las líneas son finas, uniformes, moradas, largas, suaves y continuas. La melena y el pelaje se dibujan con líneas largas que siguen la dirección del pelo, no con cientos de trazos cortos. La cara tiene contornos simples: ojos en almendra, nariz con contorno simple, boca con una sola curva, puntos de bigotes en fila. No hay sombras, ni grises, ni rellenos, ni manchas, ni líneas dobles.
- Por eso, para fotos realistas con sombras, NO uses detección de bordes (Sobel o Canny). Eso fue el error: Sobel traza cada gradiente de sombra y textura, y sale lo contrario de la muestra: trazos cortos y rotos, líneas dobles, manchas y grumos en el pelaje, y la nariz y la boca rotas. Probado el 15 Nov 2026 con desenfoque fuerte, umbral alto y borrado de componentes cortos: salió peor, con la cara casi vacía y la melena perdida. La detección de bordes no puede redibujar un stencil a mano.
- El método correcto para fotos realistas es redibujar con IA, con la muestra como guía: `media.generate_image` con la foto original y la imagen de muestra, y el pedido de convertirla en stencil de líneas finas moradas sobre blanco puro, líneas largas y continuas, sin sombras ni grises ni rellenos, conservando pose, proporciones y rasgos. Probado el 15 Nov 2026 en el león y en el lobo de las muestras: el resultado es casi igual al de referencia, con melena larga, ojos, nariz, boca y colmillos limpios. Guarda el resultado como stencil y revísalo con tus ojos antes de entregarlo.
- El guion `scripts/make_stencil.py` sigue sirviendo solo para dibujos de tinta ya en línea, como el lobo de Odismar, y para las capas del manual (mapa de sombras y negro sólido), no para convertir fotos realistas con sombras en linework. No lo presentes como el método principal para eso.
- Revisa el stencil con tus propios ojos, y mira que las líneas sean continuas y que no falte un trazo importante.
- Entrega el stencil en PNG en morado, aparte del diseño original, y di el tamaño final en píxeles.
- Usa GIMP o Krita en el equipo de Odismar cuando el stencil necesite limpieza manual de líneas, porque aquí solo se hace la conversión fiel.
## Edita una foto para tatuaje

- Lee la foto con `muse.read` antes de tocarla, y anota qué diseño se ve, dónde está en la piel y qué detalle importa.
- Trabaja siempre sobre una copia, nunca sobre la foto original.
- Sube el contraste solo lo necesario para que se lean las líneas, y no quemes la piel ni el fondo.
- Recorta solo cuando Odismar lo pida, porque un recorte puede quitar el contexto del tatuaje.
- No quites lunares, cicatrices ni marcas de la piel con edición, salvo que Odismar lo pida de forma explícita.
- Entrega la foto editada con un enlace `sandbox://workspace/...` en su propia línea, y di qué cambiaste en una frase corta.

## Qué necesita la app para funcionar de verdad

- La app necesita Android Studio, el SDK de Android y Java, y nada de eso está instalado en este entorno, con `java` sin resultado el 15 Nov 2026.
- La app necesita además un servicio de generación de imágenes con su clave y su costo, y el repo no trae ninguno, así que ese servicio hay que elegirlo y pagarlo aparte.
- No instales Android Studio ni el SDK aquí sin que Odismar lo pida, porque es una descarga pesada y no hace falta para generar diseños con las herramientas que ya funcionan aquí.
- Si Odismar quiere la app en su teléfono Samsung Galaxy A15, la vía real es compilarla en Android Studio con el SDK y luego instalar el APK, no correrla en este entorno.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Repositorio AI Tattoo Generator](https://github.com/BcanGRG/AI-Tattoo-Generator) for el código fuente copiado en `~/workspace/repos/ai-tattoo-generator`.
- [Documentación de Android](https://developer.android.com/) for compilar una app Android con Android Studio y el SDK.
- [Documentación de Jetpack Compose](https://developer.android.com/jetpack/compose) for la interfaz que usa esta app.

## Alternatives for better results

- Genera primero el diseño con IA aquí y haz el stencil después, en vez de prometer que la app del repo ya lo hace todo.
- Pide a Odismar una referencia de estilo en palabras o en una imagen suya, antes de generar varias versiones que no se parecen a lo que quiere.
- Guarda cada diseño aprobado con su descripción y su estilo, para no volver a generar lo mismo y para repetirlo cuando él lo pida.
