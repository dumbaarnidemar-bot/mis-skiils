# Edición de video con OpenShot

## Usa el repositorio copiado

- Usa la copia local en `~/workspace/repos/openshot-qt` cuando necesites el código fuente, un perfil, un preajuste o un efecto de OpenShot.
- Recuerda que esa copia es el repositorio `https://github.com/OpenShot/openshot-qt`, commit `982fb3d`, con 8048 archivos y 433 MB, copiado el 14 Nov 2026.
- No copies todo el repositorio dentro de la habilidad ni dentro de un mensaje, porque la habilidad es un método corto y el repositorio ya vive en `~/workspace/repos/openshot-qt`.
- Actualiza la copia con `git pull` en `~/workspace/repos/openshot-qt` solo cuando el usuario lo pida, y anota el nuevo commit antes de usarlo.

## Respeta la regla de aprobación y no inventar

- Nada se publica sin la aprobación explícita de Odismar, ni en Facebook, ni en Instagram, ni en YouTube.
- Muestra el video terminado y espera su sí antes de publicar o programar cualquier cosa.
- En video no inventes cifras ni hechos que no estén en el guion aprobado.
- Usa solo las cifras del guion del día, con su cálculo verificado, y si una cifra no cuadra, avisa antes de seguir.
- No prometas ganancias ni resultados garantizados, y presenta el contenido como educación financiera, no como asesoría personal.
- No uses la imagen ni la voz de una persona real sin su permiso, y no clones la voz de nadie.

## Arma el Reel vertical 9:16

- Empieza con el guion ya aprobado del día de El Peso Rinde Más y no generes un tema nuevo cuando el calendario ya tiene guion listo.
- Crea el proyecto en vertical 9:16 a 1080 por 1920 y 30 cuadros por segundo, con el perfil verificado `src/profiles/01080x1920p0030_09-16` del repositorio, que es FHD Vertical 1080p 30 fps.
- Recorta la locución para que dure entre 30 y 60 segundos, con un gancho en los primeros 3 segundos y una sola acción clara al cierre.
- Importa solo material de archivo libre o material propio, y revisa que ningún clip tenga marca de agua ajena ni pertenezca a otra persona o plataforma.
- Guarda el proyecto junto con su guion, su audio, sus subtítulos y sus metadatos para poder repetir o corregir el día sin empezar de cero.
- Lleva un registro de los temas ya usados y no repitas un tema que ya se publicó.

## Edita en la línea de tiempo

- Coloca la voz en una pista, las imágenes o clips en otra y el texto en otra, para mover cada capa sin romper las demás.
- Corta los silencios largos y los errores de locución, y deja una pausa corta antes de cada cifra importante.
- Ajusta cada clip al formato vertical sin estirar la imagen, y recorta los lados solo cuando el usuario lo pida.
- Usa transiciones simples entre tomas y no encadenes efectos que distraigan del mensaje.
- Busca efectos en `~/workspace/repos/openshot-qt/src/effects` y transiciones en `~/workspace/repos/openshot-qt/src/transitions`, y lee el archivo del efecto antes de recomendarlo.
- Usa animación por cuadros clave solo cuando el movimiento ayude a entender la cifra, y revisa el resultado cuadro por cuadro antes de seguir.

## Audio, texto y subtítulos

- Escucha el audio completo antes de seguir y revisa que la voz se entienda sin música.
- Agrega música de fondo solo si tienes licencia para usarla y baja su volumen por debajo de la voz en todo el video.
- Agrega subtítulos palabra por palabra con contraste alto y lectura fácil en el teléfono.
- Revisa que los subtítulos coincidan con lo que dice la voz y con las cifras del guion aprobado.
- Usa títulos de `~/workspace/repos/openshot-qt/src/titles` solo cuando el texto sea exacto al guion, y no inventes un título que cambie el mensaje.
- Exporta los subtítulos junto con el video cuando la plataforma lo permita.

## Exporta para las tres plataformas

- Exporta en MP4 con el perfil vertical 1080 por 1920 y 30 cuadros por segundo para Facebook, Instagram y YouTube.
- Revisa los preajustes de exportación en `~/workspace/repos/openshot-qt/src/presets` antes de elegir uno, y cita el archivo exacto que usaste.
- Reproduce el archivo exportado completo antes de entregarlo y revisa audio, subtítulos, cortes y el último cuadro.
- Nombra el archivo con el día del calendario, como `dia-07-reel.mp4`, y guarda su duración, su tamaño y su guion junto a él.
- Publica como máximo 3 Reels por día y no publiques ráfagas de 10 o más videos en un solo día.

## OpenShot por AppImage y CLI en este entorno

- Usa el AppImage en `~/workspace/tools/openshot/OpenShot-v4.1.1-x86_64.AppImage`, de 247 MB, descargado de la versión 4.1.1 de GitHub, con la copia extraída en `~/workspace/tools/openshot/squashfs-root`.
- Recuerda que el AppImage no arranca directo en este equipo, porque no hay libfuse.so.2, y el error exacto es `dlopen(): error loading libfuse.so.2` con `AppImages require FUSE to run`.
- Extrae el AppImage con `--appimage-extract` y usa el binario extraído, porque esa ruta sí funciona.
- Usa la CLI con `<AppRun> --cli`, que se probó el 15 Nov 2026 y funciona sin ventana en modo headless.
- Comprueba la versión con `<AppRun> --cli help`, que muestra todos los comandos, y con `<AppRun> --version`, que devolvió `4.1.1` con salida 0.
- Usa este flujo real, probado el 15 Nov 2026 con un video de 3 segundos y 640 por 360, que exportó un MP4 de 1.3 MB, 1280 por 720 y 30 fps, con 90 de 90 fotogramas y salida 0: inicia sesión con `session start`, importa con `file import`, agrega el clip con `clip add <file_id> --layer 1000000 --position 0 --start 0 --end 3`, y exporta con `export start <salida.mp4> --wait`.
- Recuerda que las capas se numeran 1000000, 2000000 y así, y que `--layer 0` falla con `invalid_layer` y el mensaje `Unknown layer number; use project get to inspect layers`.
- Consulta las capas con `project get` antes de agregar un clip, porque ahí salen los números exactos de cada capa.
- No prometas abrir la interfaz de OpenShot en este entorno, porque solo se probó la CLI sin ventana.
- Usa OpenShot en el equipo del usuario para la edición manual con interfaz, y usa la CLI en este entorno para armar y exportar un Reel sin ventana.

## Revisa y entrega

- Muestra el video terminado a Odismar y espera su aprobación explícita antes de publicar o programar cualquier cosa.
- Entrega el archivo con un enlace `sandbox://workspace/...` en su propia línea, y di su duración, su resolución y su peso.
- Di en una frase corta qué cambiaste respecto al guion y qué cifra verificaste.
- Guarda el video final junto con su guion en la carpeta del día del proyecto El Peso Rinde Más.
- Si Odismar pide un cambio, corrige solo ese cambio y vuelve a mostrar el video antes de publicarlo.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [OpenShot](https://www.openshot.org/) for descargas, guía de usuario y tutoriales del proyecto.
- [Guía de usuario de OpenShot](https://www.openshot.org/user-guide/) for el manual oficial de edición, exportación y perfiles.
- [Repositorio OpenShot](https://github.com/OpenShot/openshot-qt) for el código fuente copiado en `~/workspace/repos/openshot-qt`.

## Alternatives for better results

- Arma primero el video con la ruta sin costo ya probada del proyecto cuando OpenShot no esté instalado, y pasa a OpenShot cuando la edición manual aporte algo concreto.
- Pide a Odismar el audio o el clip original de mayor calidad cuando el material que envió es muy pequeño y el detalle no existe en esa copia.
- Graba la locución de nuevo cuando una cifra se escucha mal, en vez de taparla con música o con un corte brusco.
