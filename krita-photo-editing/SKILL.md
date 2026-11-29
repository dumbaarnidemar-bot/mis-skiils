# Edición de fotos y pintura digital con Krita

## Usa el repositorio copiado

- Usa la copia local en `~/workspace/repos/krita` cuando necesites el código fuente, un complemento o la documentación de Krita.
- Recuerda que esa copia es el repositorio `https://github.com/KDE/krita`, rama `master`, con 12,662 archivos y 795 MB, commit `84bab01`, copiado el 14 Nov 2026.
- No copies todo el repositorio dentro de la habilidad ni dentro de un mensaje, porque la habilidad es un método corto y el repositorio ya vive en `~/workspace/repos/krita`.
- Actualiza la copia con `git pull` en `~/workspace/repos/krita` solo cuando el usuario lo pida, y anota el nuevo commit antes de usarlo.

## Respeta la regla de no inventar

- Nunca inventes nada en una foto del usuario.
- No crees rostros, expresiones, personas, objetos ni detalles que no estén en la foto original.
- No cambies la pose, la ropa ni la composición de las personas de la foto.
- Solo mejora lo que ya existe, con luz, color, nitidez, reducción de ruido y desenfoque suave del fondo.
- Si una cara no se ve en la original, déjala sin ver, y si una persona está de perfil y en sombra, déjala de perfil y en sombra.
- Cuando uses inteligencia artificial para mejorar, di en el mismo mensaje que solo mejoraste y que no inventaste nada, y revisa el resultado con tus propios ojos antes de entregarlo.
- Si el resultado inventa algo, bórralo de la entrega, avisa al usuario y vuelve a la versión fiel.
- Esta regla vale también para la pintura digital, porque un diseño de tatuaje o un boceto de herrería se dibuja desde cero y no se presenta como una foto real.

## Elige la ruta según la foto

- Empieza por la foto original y trabaja siempre sobre una copia, nunca sobre el archivo original.
- Usa mejora fiel con PIL cuando la foto es de noche, de baja resolución o solo necesita más luz, contraste y nitidez.
- Usa `media.generate_image` con la foto como base cuando el usuario pida explícitamente mejorar con inteligencia artificial, y pasa la instrucción de no inventar en el mismo pedido.
- Usa Krita en el equipo del usuario cuando la edición necesite capas, selecciones, curvas o retoque manual, porque en este entorno Krita solo arranca y su exportación no termina.
- No prometas exportar con Krita en este entorno, porque se probó el 15 Nov 2026 y la exportación no completó en ninguno de los intentos.
- Usa Krita para dibujar y pintar, y usa GIMP o PIL para la mejora fiel rápida, porque Krita brilla en pintura y GIMP en retoque fotográfico.

## Krita por AppImage en este entorno

- Usa el AppImage en `~/workspace/tools/krita/krita-5.3.4.1-x86_64.AppImage`, de 364 MB, descargado de `https://download.kde.org/stable/krita/5.3.4.1/`, con la copia extraída en `~/workspace/tools/krita/squashfs-root`.
- Recuerda que el AppImage no arranca directo en este equipo, porque no hay FUSE ni fusermount, y el error exacto es `Cannot mount AppImage, please check your FUSE setup`.
- Extrae el AppImage con `--appimage-extract` y usa el binario extraído, porque esa ruta sí funciona para arrancar.
- Arranca Krita solo bajo Xvfb, con `xvfb-run -a`, porque el complemento offscreen de Qt no existe en este AppImage y sin Xvfb el error es `Could not find the Qt platform plugin "offscreen"`.
- Comprueba la versión con `xvfb-run -a <AppRun> --version`, que el 15 Nov 2026 devolvió `krita 5.3.4.1 (git bd6e8d0)` con salida 0.
- No uses `--export` en este entorno, porque se probó dos veces con 120 y 180 segundos y en ambas el proceso quedó colgado con salida 124 y sin archivo.
- No uses `--script`, porque este AppImage responde `krita: Unknown option 'script'`.
- No uses `kritarunner` directo, porque falla con `libpython3.13.so.1.0: cannot open shared object file`, y con la ruta de librerías puesta también quedó colgado 180 segundos sin exportar.
- Usa PIL o `media.generate_image` para la mejora fiel en este entorno, y deja Krita para el equipo del usuario.

## Mejora fiel paso a paso en Krita

- Lee la foto con `muse.read` antes de tocarla y anota qué está oscuro, qué está quemado y qué detalle importa al usuario.
- Abre la copia en Krita y duplica la capa antes de tocar nada, para poder volver atrás.
- Levanta las sombras con Niveles o Curvas en una capa de ajuste, y no subas el brillo general hasta quemar el cielo o las luces.
- Ajusta contraste y color con Balance de color y Brillo y contraste en pasos pequeños, y revisa que los colores fuertes no se saturen más de lo que ya estaban.
- Aplica nitidez con el filtro Máscara de enfoque y reduce el ruido solo lo necesario para no borrar textura real.
- Difumina el fondo solo cuando el usuario lo pida, con una selección alrededor de las personas y un filtro de desenfoque gaussiano en una capa aparte.
- Exporta en JPG con calidad alta cuando la foto es para guardar o compartir, y guarda el archivo `.kra` cuando quieras seguir editando las capas después.

## Pinta y diseña con Krita

- Crea un lienzo nuevo en el tamaño real del trabajo, como una hoja para un diseño de tatuaje o una puerta para un boceto de herrería.
- Usa pinceles de tinta y lápiz para líneas limpias, y pinceles de textura para sombras de metal o de piel.
- Trabaja cada parte en su propia capa, con una capa para el boceto, una para la línea y una para el color.
- Usa capas de referencia para calcar proporciones de una foto, sin presentar el calco como foto real.
- Guarda el trabajo en formato `.kra` para no perder las capas, y exporta una copia en JPG o PNG solo para mostrarlo.
- Pregunta al usuario por medidas, colores y estilo antes de empezar un diseño, porque un tatuaje o una puerta no se corrige como una foto.

## Usa los complementos del repositorio

- Busca complementos en `~/workspace/repos/krita/plugins` y herramientas de Python en `~/workspace/repos/krita/dev-tools/python`.
- Lee el archivo del complemento antes de recomendarlo, y cita su nombre exacto y su carpeta.
- Recuerda que Krita se construye con CMake, como muestra el archivo `CMakeLists.txt` en la raíz, y que su manual de compilación está en `https://docs.krita.org`.
- Consulta `~/workspace/repos/krita/README.md` y `~/workspace/repos/krita/HACKING` antes de prometer una compilación desde el código fuente.
- No instales ni compiles nada sin que el usuario lo pida de forma explícita, y avisa del tiempo y del espacio que una compilación necesita.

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

- [Krita](https://www.krita.org/) for descargas, noticias y versiones estables del programa.
- [Manual de Krita](https://docs.krita.org/en/user_manual.html) for guías de uso de pinceles, capas, color y exportación.
- [Repositorio Krita de KDE](https://github.com/KDE/krita) for el código fuente copiado en `~/workspace/repos/krita`.

## Alternatives for better results

- Prueba primero la mejora fiel con PIL cuando el usuario quiere conservar la foto tal cual, y deja la inteligencia artificial solo para limpieza de ruido y nitidez.
- Pide al usuario una foto original de mayor resolución cuando la que envió es muy pequeña y el detalle que quiere no existe en esa copia.
- Recorta solo cuando el usuario lo pida, porque un recorte cambia la composición y puede quitar contexto que él quería conservar.
- Usa Krita para dibujar un diseño nuevo y no para inventar detalles en una foto, porque dibujar y retocar son trabajos distintos.
