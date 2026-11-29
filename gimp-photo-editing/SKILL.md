# Edición de fotos con GIMP

## Usa el repositorio copiado

- Usa la copia local en `~/workspace/repos/gimp` cuando necesites el código fuente, un complemento o un guion de GIMP.
- Recuerda que esa copia es el repositorio `https://github.com/dumbaarnidemar-bot/gimp`, rama de desarrollo 3.3, commit `e4f9789`, con 5308 archivos y 206 MB, copiado el 14 Nov 2026.
- No copies todo el repositorio dentro de la habilidad ni dentro de un mensaje, porque la habilidad es un método corto y el repositorio ya vive en `~/workspace/repos/gimp`.
- Actualiza la copia con `git pull` en `~/workspace/repos/gimp` solo cuando el usuario lo pida, y anota el nuevo commit antes de usarlo.

## Respeta la regla de no inventar

- Nunca inventes nada en una foto del usuario.
- No crees rostros, expresiones, personas, objetos ni detalles que no estén en la foto original.
- No cambies la pose, la ropa ni la composición de las personas de la foto.
- Solo mejora lo que ya existe, con luz, color, nitidez, reducción de ruido y desenfoque suave del fondo.
- Si una cara no se ve en la original, déjala sin ver, y si una persona está de perfil y en sombra, déjala de perfil y en sombra.
- Cuando uses inteligencia artificial para mejorar, di en el mismo mensaje que solo mejoraste y que no inventaste nada, y revisa el resultado con tus propios ojos antes de entregarlo.
- Si el resultado inventa algo, bórralo de la entrega, avisa al usuario y vuelve a la versión fiel.

## Elige la ruta según la foto

- Empieza por la foto original y trabaja siempre sobre una copia, nunca sobre el archivo original.
- Usa mejora fiel con PIL cuando la foto es de noche, de baja resolución o solo necesita más luz, contraste y nitidez.
- Usa `media.generate_image` con la foto como base cuando el usuario pida explícitamente mejorar con inteligencia artificial, y pasa la instrucción de no inventar en el mismo pedido.
- Usa GIMP en el equipo del usuario cuando la edición necesite capas, selecciones, curvas o retoque manual, y usa GIMP por lotes aquí cuando solo necesites un ajuste fiel y probado.
- GIMP sí quedó instalado aquí el 14 Nov 2026, versión 2.10.36 por apt, en `/usr/bin/gimp`, con `gimp --version` probado.
- Usa `gimp -i -b` para modo por lotes, con `gimp-levels-stretch` probado en la foto del concierto, salida 60 KB y mensaje `batch command executed successfully`.
- No uses `script-fu-unsharp-mask` por lotes aquí, porque el 14 Nov 2026 falló con `gimp-display-new failed`, y no lo prometas sin probar otra vía.

## Mejora fiel paso a paso

- Lee la foto con `muse.read` antes de tocarla y anota qué está oscuro, qué está quemado y qué detalle importa al usuario.
- Amplía como máximo al doble con remuestreo Lanczos cuando la foto es pequeña, y guarda el nuevo tamaño en el mensaje.
- Levanta las sombras con una curva suave de gamma y no subas el brillo general hasta quemar el cielo o las luces.
- Ajusta contraste y color con pasos pequeños, y revisa que los colores fuertes no se saturen más de lo que ya estaban.
- Aplica nitidez con máscara de enfoque suave y reduce el ruido solo lo necesario para no borrar textura real.
- Difumina el fondo solo cuando el usuario lo pida, y mantén nítidas a las personas del primer plano.
- Exporta en JPG con calidad 95 y sin submuestreo agresivo cuando la foto es para guardar o compartir.

## Usa los complementos del repositorio

- Busca complementos de Python en `~/workspace/repos/gimp/plug-ins/python` y guiones de Script-Fu en `~/workspace/repos/gimp/plug-ins/script-fu/scripts`.
- Lee el archivo del complemento antes de recomendarlo, y cita su nombre exacto y su carpeta.
- Recuerda que GIMP 3 usa Python 3 con `Gimp` 3.0 y `Gegl` 0.4, como muestran los archivos en `plug-ins/python`.
- Usa `gimp-console` solo para modo por lotes o como servidor, según `INSTALL.in`, y no lo presentes como edición interactiva.
- Consulta `~/workspace/repos/gimp/INSTALL.in` y `~/workspace/repos/gimp/devel-docs/README.md` antes de prometer una compilación desde el código fuente.

## Revisa y entrega

- Abre el archivo final con `muse.read` y compáralo con la foto original antes de entregarlo.
- Entrega el archivo con un enlace `sandbox://workspace/...` en su propia línea, y di el tamaño final en píxeles.
- Di qué cambiaste en una frase corta y qué no pudiste recuperar, como detalle que no estaba en la original.
- Guarda el resultado en `~/workspace/edicion-fotos/` cuando la foto pertenece al espacio de edición de fotos.
- Pregunta al usuario si quiere más o menos desenfoque de fondo solo después de entregar una versión fiel que ya le gustó.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [GIMP](https://www.gimp.org/) for descargas, documentación, tutoriales y noticias del proyecto.
- [Documentación de GIMP](https://docs.gimp.org/) for manuales de uso de herramientas, capas, color y exportación.
- [Repositorio GIMP de Dumbaar](https://github.com/dumbaarnidemar-bot/gimp) for el código fuente copiado en `~/workspace/repos/gimp`.

## Alternatives for better results

- Prueba primero la mejora fiel con PIL cuando el usuario quiere conservar la foto tal cual, y deja la inteligencia artificial solo para limpieza de ruido y nitidez.
- Pide al usuario una foto original de mayor resolución cuando la que envió es muy pequeña y el detalle que quiere no existe en esa copia.
- Recorta solo cuando el usuario lo pida, porque un recorte cambia la composición y puede quitar contexto que él quería conservar.
