# Edición de video con Olive

## Usa el repositorio copiado

- Usa la copia local en `~/workspace/repos/olive` cuando necesites el código fuente o la lógica de exportación de Olive.
- Recuerda que esa copia es el repositorio `https://github.com/olive-editor/olive`, versión 0.2.0 en desarrollo, commit `7e0e94a`, con 2643 archivos y 50 MB, copiado el 15 Nov 2026.
- No copies todo el repositorio dentro de la habilidad ni dentro de un mensaje, porque la habilidad es un método corto y el repositorio ya vive en `~/workspace/repos/olive`.
- Actualiza la copia con `git pull` en `~/workspace/repos/olive` solo cuando el usuario lo pida, y anota el nuevo commit antes de usarlo.

## Olive instalado y probado en este entorno

- Olive sí está instalado y probado en este entorno desde el 15 Nov 2026, con la AppImage de la release `0.2.0-nightly` del 5 Dic 2024.
- Descarga la AppImage en `~/workspace/tools/olive/Olive-8ac191ce-Linux-x86_64.AppImage`, de 147 MB, con SHA256 `30a6c0d18dfb4ff77addd06984348656fd69d153cfa913eb3cde56a60aa14160`.
- No ejecutes la AppImage directa, porque falla con `dlopen(): error loading libfuse.so.2` y el mensaje `AppImages require FUSE to run`.
- Extrae la AppImage con `./Olive-8ac191ce-Linux-x86_64.AppImage --appimage-extract` en `~/workspace/tools/olive`, que crea `squashfs-root` de 500 MB con el binario en `squashfs-root/usr/bin/olive-editor`.
- No uses `QT_QPA_PLATFORM=offscreen`, porque solo existe el plugin Qt `xcb` y falla con `Could not find the Qt platform plugin "offscreen"`.
- Usa siempre Xvfb, que sí está instalado en este entorno, con el lanzador `~/workspace/tools/olive/olive.sh`.
- Comprueba la versión con `~/workspace/tools/olive/olive.sh -v`, que devuelve `0.2.0-8ac191ce` y sale con código 0.
- Comprueba la ayuda con `~/workspace/tools/olive/olive.sh -h`, que muestra `-h, --help`, `-v, --version`, `-f, --fullscreen`, `-x, --export`, `--ts <qm-file>` y `-d, --decompress`.
- Usa `-v` y `-h` en forma corta, porque `-version` y `-help` con un solo guion devuelven `[WARNING] Unknown parameter`.
- La interfaz gráfica sí arranca bajo Xvfb y se queda abierta, con Qt 5.15.2 y controlador gráfico Mesa, sin tarjeta de sonido, y con avisos ALSA y un aviso XCB BadMatch que no la cierran.
- No uses la exportación por línea de comandos con `-x`, porque falla en este entorno.
- Probado el 15 Nov 2026: `olive.sh -x` sin proyecto y `olive.sh -x` con un archivo `.ove` vacío terminan en `Segmentation fault` de `olive-editor`, y el lanzador se queda esperando al proceso de fallos hasta que el tiempo límite lo mata, con código 124.
- El código lo confirma: en `~/workspace/repos/olive/app/core.cpp` el modo headless dice `Headless export is not fully implemented yet`, y el cuerpo de `Core::StartHeadlessExport` está comentado y devuelve falso siempre.
- Exporta solo desde la interfaz gráfica bajo Xvfb, y no prometas una exportación por línea de comandos hasta que una versión nueva la implemente.
- Sin apt, porque apt estaba ocupado con una actualización lenta cuando se instaló Olive, y la instalación se hizo solo con descarga y extracción.

## Respeta las reglas del proyecto

- Nunca publiques nada sin la aprobación explícita de Odismar.
- No inventes cifras ni hechos en un video.
- Usa solo las cifras y las frases del guion aprobado del día.
- Revisa cada cifra del guion antes de exportar y corrígela en el guion, nunca en el video ya armado.
- Presenta el contenido como educación financiera general y nunca como asesoría personal.
- Guarda el proyecto junto con su guion, su audio, sus subtítulos y sus metadatos para poder repetir o corregir el día sin empezar de cero.

## Recuerda que Olive es alfa

- Trata Olive como software alfa e inestable, tal como lo advierte su propio README.
- Guarda el proyecto con frecuencia y guarda una copia antes de probar un efecto nuevo.
- No uses Olive para un video urgente sin tener una ruta de respaldo, como CapCut o ffmpeg, ya lista.
- No prometas una exportación por línea de comandos con `-x`, porque está probado que falla con un fallo de segmentación en este entorno.

## Arma un Reel vertical

- Empieza con el guion ya aprobado de Odismar y no generes un tema nuevo cuando el calendario del día ya tiene guion listo.
- Crea una secuencia personalizada de 1080 por 1920 para el formato vertical 9:16.
- Recuerda que los preajustes que trae el código en `app/dialog/sequence/sequencedialogpresettab.cpp` son horizontales, como 1080p de 1920 por 1080 y 720p de 1280 por 720, así que el vertical se crea a mano.
- Recorta la locución para que dure entre 30 y 60 segundos.
- Abre el video con un gancho en los primeros 3 segundos y cierra con una sola acción clara para quien mira.
- Coloca los clips de archivo libre en la línea de tiempo en el orden del guion, un clip por frase.
- Agrega subtítulos palabra por palabra con contraste alto y lectura fácil en el teléfono.
- Agrega música de fondo solo si tienes licencia para usarla y baja su volumen por debajo de la voz en todo el video.
- Revisa que el audio se entienda sin música y que los subtítulos coincidan con lo que dice la voz.

## Usa los nodos y efectos de Olive

- Busca los nodos de Olive en `~/workspace/repos/olive/app/node`, con color, distorsión, filtro, efecto, audio y tiempo.
- Usa los filtros de `app/node/filter` cuando necesites desenfoque, sombra, mosaico o contorno.
- Usa el nodo de opacidad en `app/node/effect/opacity` para fundidos y superposiciones.
- Usa el sistema de nodos con keyframes cuando un cambio deba moverse en el tiempo, como un zoom suave o un fundido.
- Lee el archivo del nodo antes de recomendarlo, y cita su nombre exacto y su carpeta.
- Usa la gestión de color de `app/node/color` y `app/render` cuando el video salga con colores distintos a los del original.

## Exporta y revisa

- Exporta en vertical 9:16 a 1080 por 1920 desde la interfaz gráfica bajo Xvfb y revisa el archivo final completo antes de entregarlo.
- Lee el código de exportación por línea de comandos en `~/workspace/repos/olive/app/cli/cliexport` solo como referencia, porque está probado que `-x` no exporta en este entorno.
- Muestra el video terminado a Odismar y espera su aprobación explícita antes de publicar o programar cualquier cosa.
- Revisa que ninguna imagen ni video pertenezca a otra persona o a otra plataforma y que no tenga marca de agua ajena.
- Publica como máximo 3 Reels por día en la cuenta y no publiques ráfagas de 10 o más videos en un solo día.
- Lleva un registro de los temas ya usados y no repitas un tema que ya se publicó.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Olive Video Editor](https://olivevideoeditor.org/) for descargas, guía de compilación y noticias del proyecto.
- [Wiki de Olive](https://github.com/olive-editor/olive/wiki/Overview-Guide) for la guía general de uso.
- [Repositorio Olive](https://github.com/olive-editor/olive) for el código fuente copiado en `~/workspace/repos/olive`.

## Alternatives for better results

- Arma primero el video en CapCut o con ffmpeg cuando el plazo es corto, y deja Olive para practicar y para cortes con nodos.
- Pide a Odismar el guion aprobado antes de abrir Olive, porque editar sin guion aprobado genera retrabajo.
- Exporta una versión corta de prueba cuando un efecto nuevo no se ve bien, en vez de exportar todo el Reel de nuevo.
