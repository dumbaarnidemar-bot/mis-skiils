# Edición de video con Kdenlive

## Usa el repositorio copiado

- Usa la copia local en `~/workspace/repos/kdenlive` cuando necesites el código fuente, un perfil, un efecto o una guía de desarrollo de Kdenlive.
- Recuerda que esa copia es el repositorio `https://github.com/KDE/kdenlive`, versión 27.03.70 en desarrollo, commit `67132be`, con 1891 archivos y 157 MB, copiado el 15 Nov 2026.
- No copies todo el repositorio dentro de la habilidad ni dentro de un mensaje, porque la habilidad es un método corto y el repositorio ya vive en `~/workspace/repos/kdenlive`.
- Actualiza la copia con `git pull` en `~/workspace/repos/kdenlive` solo cuando el usuario lo pida, y anota el nuevo commit antes de usarlo.

## Respeta las dos reglas del proyecto

- Nada se publica sin la aprobación explícita de Odismar.
- No inventes cifras ni hechos que no estén en el guion aprobado.
- Revisa cada cifra del guion antes de editar, y si un dato no está en el guion, pregúntalo o déjalo fuera.
- Presenta el contenido como educación financiera general, nunca como asesoría personal.
- Muestra el video terminado a Odismar y espera su sí explícito antes de publicar o programar cualquier cosa.

## Elige la ruta según dónde se edita

- Usa Kdenlive en el equipo del usuario cuando la edición necesite línea de tiempo, cortes manuales, títulos y corrección de color con control fino.
- Usa la habilidad de video sin rostro cuando el Reel se arma aquí sin Kdenlive, con voz, archivo libre y subtítulos.
- No prometas abrir la interfaz de Kdenlive en este entorno, porque se probó el 15 Nov 2026 y no arranca por falta de libOpenGL.so.0.
- Usa melt para renderizar en este entorno, porque se probó el 15 Nov 2026 y el render sí funcionó.
- No prometas compilar Kdenlive desde el código fuente sin leer antes `dev-docs/build.md` y comprobar las dependencias en este equipo.

## Kdenlive por AppImage y melt en este entorno

- Usa el AppImage en `~/workspace/tools/kdenlive/kdenlive-26.08.3-x86_64.AppImage`, de 205 MB, descargado de `https://download.kde.org/stable/kdenlive/26.08/linux/`, con la copia extraída en `~/workspace/tools/kdenlive/squashfs-root`.
- Recuerda que el AppImage no arranca directo en este equipo, porque no hay FUSE ni fusermount, y el error exacto es `Cannot mount AppImage, please check your FUSE setup`.
- Extrae el AppImage con `--appimage-extract` y usa los binarios extraídos, porque esa ruta sí funciona.
- No abras la interfaz con `AppRun --version`, porque falla con salida 127 y el error exacto es `AppRun.wrapped: error while loading shared libraries: libOpenGL.so.0: cannot open shared object file`.
- Renderiza con melt, que viene incluido en `squashfs-root/usr/bin/melt`, y comprueba la versión con `melt -version`, que el 15 Nov 2026 devolvió `melt 7.43.0` con salida 0.
- Usa este comando real, probado el 15 Nov 2026 con un video de 3 segundos y 640 por 360, que produjo un MP4 de 72 KB y 3.008 segundos con salida 0: `melt test.mp4 -consumer avformat:salida.mp4 vcodec=libx264 acodec=aac`.
- Ignora los avisos de melt sobre `libmltglaxnimate-qt6.so`, `libmltmovit.so` y `libmltqt6.so`, porque solo faltan por libOpenGL.so.0 y el render básico igual termina.
- Usa `kdenlive_render` solo con un proyecto `.kdenlive` real, porque es el programa que Kdenlive llama al renderizar y no se probó directo.

## Arma el proyecto vertical

- Crea el proyecto en vertical 9:16 a 1080 por 1920 y 25 fotogramas por segundo.
- Usa el perfil `data/profiles/vertical_1080p_25` del repositorio, que ya define 1080 por 1920, 25 fps y aspecto 9:16.
- Usa el diseño `data/layouts/editing_vertical.json` cuando edites en vertical, porque ordena los paneles para ese formato.
- Guarda el proyecto con su nombre de día, como Día 7, junto con su guion, su audio y sus subtítulos.
- Trabaja siempre sobre una copia de los clips originales, nunca sobre el archivo único que te envió el usuario.

## Edita un Reel de El Peso Rinde Más

- Empieza con el guion ya aprobado del día y no generes un tema nuevo cuando el calendario ya tiene guion listo.
- Recorta la locución para que dure entre 30 y 60 segundos.
- Abre con un gancho en los primeros 3 segundos y cierra con una sola acción clara para quien mira.
- Coloca los clips en la línea de tiempo en el orden del guion, y corta todo lo que no aporte a la frase que se escucha.
- Agrega subtítulos palabra por palabra con contraste alto y lectura fácil en el teléfono.
- Baja la música de fondo por debajo de la voz en todo el video, y usa música solo si tienes licencia para usarla.
- Agrega la frase de contenido educativo sin asesoría personal en la descripción, y marca el contenido generado con inteligencia artificial cuando la plataforma lo pide.

## Ajusta imagen y sonido

- Corrige exposición y balance de blancos antes de aplicar cualquier efecto de color.
- Usa los LUT en `data/luts` solo como punto de partida, y baja su intensidad cuando el resultado se vea artificial.
- Revisa que los rostros y las manos no queden quemados ni con colores extraños.
- Escucha el audio completo sin música y corrige los picos antes de exportar.
- Revisa que los subtítulos coincidan con lo que dice la voz, palabra por palabra.

## Exporta y revisa antes de entregar

- Exporta en 1080 por 1920 y revisa el archivo final completo antes de entregarlo.
- Revisa que ninguna imagen ni video pertenezca a otra persona o a otra plataforma y que no tenga marca de agua ajena.
- Revisa que las cifras del video sean las mismas del guion aprobado.
- Entrega el video con un enlace `sandbox://workspace/...` en su propia línea, y di su duración y su tamaño en píxeles.
- Di qué cambiaste en una frase corta y qué quedó pendiente, como música o un clip que aún falta.

## Usa los efectos y perfiles del repositorio

- Busca efectos en `~/workspace/repos/kdenlive/data/effects` y perfiles de codificación en `~/workspace/repos/kdenlive/data/encodingprofiles.rc`.
- Lee el archivo del efecto antes de recomendarlo, y cita su nombre exacto y su carpeta.
- Recuerda que Kdenlive usa MLT como motor de edición y Qt con KDE Frameworks 6 para su interfaz, según `README.md`.
- Consulta `~/workspace/repos/kdenlive/dev-docs/architecture.md` y `~/workspace/repos/kdenlive/dev-docs/fileformat.md` antes de prometer cambios en el formato de proyecto.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Kdenlive](https://kdenlive.org/) for descargas, tutoriales, noticias y comunidad del proyecto.
- [Repositorio Kdenlive](https://github.com/KDE/kdenlive) for el código fuente copiado en `~/workspace/repos/kdenlive`.
- [Documentación de desarrollo](https://kdenlive.org/en/documentation/) for guías de uso y de compilación.

## Alternatives for better results

- Prueba primero un corte simple con la voz y los subtítulos antes de agregar efectos, porque un Reel claro funciona mejor que uno recargado.
- Pide al usuario los clips originales en la mejor calidad que tenga cuando el material que envió se ve borroso al ampliarlo a 1080 por 1920.
- Publica como máximo 3 Reels por día en la cuenta y no publiques ráfagas de 10 o más videos en un solo día.
