# Ampliar fotos con Upscayl

## Usa el repositorio copiado

- Usa la copia local en `~/workspace/repos/upscayl` cuando necesites el código, un modelo o la guía de Upscayl.
- Recuerda que esa copia es el repositorio `https://github.com/upscayl/upscayl`, versión 2.15.0, commit `a00d55f`, con 312 archivos y 415 MB, copiado el 14 Nov 2026.
- No copies todo el repositorio dentro de la habilidad ni dentro de un mensaje, porque la habilidad es un método corto y el repositorio ya vive en `~/workspace/repos/upscayl`.
- Actualiza la copia con `git pull` en `~/workspace/repos/upscayl` solo cuando el usuario lo pida, y anota el nuevo commit antes de usarlo.

## Respeta la regla de no inventar

- Nunca inventes nada en una foto del usuario.
- No crees rostros, expresiones, personas, objetos ni detalles que no estén en la foto original.
- Upscayl adivina detalles con inteligencia artificial para ampliar, así que avisa siempre de ese límite antes de entregar el resultado.
- Si una cara no se ve en la original, déjala sin ver, y si una persona está de perfil y en sombra, déjala de perfil y en sombra.
- Revisa el resultado con tus propios ojos antes de entregarlo, y compáralo con la original.
- Si el resultado inventa algo, bórralo de la entrega, avisa al usuario y vuelve a la versión fiel.

## Elige el modelo según la foto

- Empieza por la foto original y trabaja siempre sobre una copia, nunca sobre el archivo original.
- Usa `upscayl-standard-4x` para una foto normal de baja resolución.
- Usa `upscayl-lite-4x` cuando el equipo es lento y la foto solo necesita una ampliación suave.
- Usa `ultrasharp-4x` cuando la foto necesita más nitidez y detalle.
- Usa `ultramix-balanced-4x` cuando quieres un equilibrio entre nitidez y suavidad.
- Usa `high-fidelity-4x` cuando la foto necesita fidelidad al original por encima de todo.
- Usa `remacri-4x` para fotos con mucho detalle fino.
- Usa `digital-art-4x` solo para arte digital, no para fotos de personas.
- Usa los modelos `realesr-animevideov3` en `~/workspace/repos/upscayl/models` solo para anime o dibujo, nunca para una foto real.
- Amplía 4x solo cuando la foto lo necesita, y prueba primero con una copia pequeña antes de ampliar la foto completa.

## Requisitos reales en este entorno

- Upscayl necesita una tarjeta gráfica compatible con Vulkan para ampliar con su motor NCNN, según su README.
- Muchas tarjetas integradas no funcionan, y el README dice que no hay daño en intentarlo.
- Upscayl no estaba instalado en este entorno el 14 Nov 2026, con `which upscayl` sin resultado.
- No prometas una ampliación con Upscayl en este entorno sin comprobar antes que el programa esté instalado y que la tarjeta gráfica funcione.
- En este entorno usa primero la mejora fiel con PIL y `media.generate_image` solo para mejorar, y deja Upscayl para el equipo del usuario cuando tenga Vulkan.

## Prueba real en este VM el 15 Nov 2026

- Descarga AppImage v2.15.0 en `~/workspace/tools/upscayl/upscayl-2.15.0-linux.AppImage`, 299 MB, ejecutable, versión 2.15.0.
- La AppImage no arranca directo porque falta `libfuse.so.2`, con el error exacto `dlopen(): error loading libfuse.so.2` y `AppImages require FUSE to run`.
- La AppImage sí se extrae con `./upscayl-2.15.0-linux.AppImage --appimage-extract`, y deja `squashfs-root` con el binario Electron `upscayl` y el CLI `resources/bin/upscayl-bin`.
- Descarga CLI `upscayl-ncnn` 20251207-174704 en `~/workspace/tools/upscayl/upscayl-bin-20251207-174704-linux/upscayl-bin`, 12 MB, y su ayuda funciona con `-h`.
- El CLI sin GPU falla de inmediato con `vkCreateInstance failed -9` tres veces y `Error: Invalid GPU Device`, salida 255.
- Este VM no tiene GPU, no tiene `/dev/dri`, y no tiene ningún controlador Vulkan, con `/usr/share/vulkan/icd.d` vacío y `vulkaninfo` ausente.
- La AppImage extraída trae un controlador Vulkan por software, SwiftShader, en `libvk_swiftshader.so` con `vk_swiftshader_icd.json`.
- Con `VK_ICD_FILENAMES=$PWD/vk_swiftshader_icd.json` el CLI sí detecta `[0 SwiftShader Device (Subzero)]`, pero en 110 segundos se quedó en `0.00%` y no produjo archivo, con salida 124 por tiempo agotado.
- Con el modelo estándar en una prueba larga de SwiftShader llegó solo a `0.22%` en unos 205 segundos, así que una foto completa tardaría horas y no es práctico.
- Con el modelo ligero en la foto completa llegó a `25.93%` en 300 segundos, con salida 124 por tiempo agotado y sin archivo, así que una foto completa de 536 por 837 tardaría unos 19 minutos.
- Con el modelo ligero sí se completó un recorte de prueba de 200 por 200 a 400 por 400 en 81 segundos, con el mensaje `Upscayled Successfully!` y salida 0, en `~/workspace/edicion-fotos/test-crop-upscayl-lite-2x.png`, 255 KB.
- No entregues una ampliación con Upscayl hecha en este VM hasta que una prueba completa termine y puedas abrir el archivo final con `muse.read`.

## Revisa y entrega

- Abre el archivo final con `muse.read` y compáralo con la foto original antes de entregarlo.
- Entrega el archivo con un enlace `sandbox://workspace/...` en su propia línea, y di el tamaño final en píxeles y el modelo usado.
- Di qué cambiaste en una frase corta y qué no pudiste recuperar, como detalle que no estaba en la original.
- Guarda el resultado en `~/workspace/edicion-fotos/` cuando la foto pertenece al espacio de edición de fotos.
- Pregunta al usuario si quiere probar otro modelo solo después de entregar una versión fiel que ya le gustó.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Upscayl](https://upscayl.org/) for descargas, guía y modelos del proyecto.
- [Repositorio Upscayl](https://github.com/upscayl/upscayl) for el código fuente copiado en `~/workspace/repos/upscayl`.
- [Modelos personalizados de Upscayl](https://github.com/upscayl/custom-models) for más modelos de ampliación.

## Alternatives for better results

- Prueba primero la mejora fiel con PIL cuando el usuario quiere conservar la foto tal cual, y deja Upscayl solo para ampliar una foto pequeña que ya se ve bien.
- Pide al usuario una foto original de mayor resolución cuando la que envió es muy pequeña y el detalle que quiere no existe en esa copia.
- No amplíes una foto ya ampliada con inteligencia artificial, porque cada ampliación inventa más detalle que la anterior.
