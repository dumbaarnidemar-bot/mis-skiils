# Repositorio OpenShot copiado

Fuente: https://github.com/OpenShot/openshot-qt
Copia local: ~/workspace/repos/openshot-qt
Fecha de copia: 14 Nov 2026
Commit: 982fb3d Merge pull request #6247 from OpenShot/about-audio-version
Tamaño: 433 MB, 8048 archivos
Licencia: GPL, ver COPYING en la raíz del repositorio

## Qué hay dentro

- src: código principal en Python y Qt, con launch.py como punto de entrada
- src/profiles: 425 perfiles de proyecto, incluido 01080x1920p0030_09-16, que es FHD Vertical 1080p 30 fps, 1080 por 1920, 9:16
- src/presets: preajustes de exportación en XML, como format_avi_mp4.xml, format_mkv_x264.xml, format_mov_mpeg4.xml y facebook.xml
- src/effects: efectos de video, con carpetas common, extra e icons
- src/transitions: transiciones en SVG, como Bar_1.svg, Box.svg y Bubbles_1.svg
- src/titles: plantillas de títulos
- src/windows: ventanas de la interfaz, con about.py, animation.py y color_grade_editor.py
- src/classes: lógica de la aplicación, con app.py, project_data.py y export_settings.py
- src/language: traducciones, incluido español
- src/blender, src/comfyui: integraciones de animación 3D y de generación por inteligencia artificial
- doc: documentación en Sphinx, con clips.rst, color.rst y animation.rst
- installer, freeze.py, setup.py: empaquetado e instalación
- README.md: descripción del proyecto, lista de funciones y enlace de descarga en https://www.openshot.org/download/

## Probado con AppImage el 15 Nov 2026

- AppImage: `~/workspace/tools/openshot/OpenShot-v4.1.1-x86_64.AppImage`, 247 MB, versión 4.1.1 de GitHub, extraído en `~/workspace/tools/openshot/squashfs-root` (589 MB).
- Arranque directo: falla, sin libfuse.so.2, con `dlopen(): error loading libfuse.so.2` y `AppImages require FUSE to run`.
- Extracción con `--appimage-extract`: salida 0.
- CLI con `<AppRun> --cli help`: salida 0, con todos los comandos; `<AppRun> --version`: salida 0, `4.1.1`.
- Flujo real probado con un video de 3 segundos y 640 por 360: `session start` en modo headless, `file import` (3.0 s, 640 por 360, 25 fps), `clip add <file_id> --layer 1000000 --position 0 --start 0 --end 3`, y `export start <salida.mp4> --wait` con estado `completed`, 90 de 90 fotogramas, MP4 de 1,313,771 bytes, 1280 por 720 y 30 fps, libx264 y AAC.
- Las capas se numeran 1000000, 2000000 y así, según `project get`; `--layer 0` falla con `invalid_layer` y `Unknown layer number; use project get to inspect layers`.
- Sin clips, `export start` falla con `validation_error` y `params.end_frame: expected a number >= 1; received 0`.
- La interfaz gráfica no se probó en este entorno, solo la CLI sin ventana.

## Qué no está verificado

- No se ejecutó la interfaz gráfica de OpenShot en este entorno.
- No se compiló el código fuente en este entorno.
- Las dependencias libopenshot, libopenshot-audio, FFmpeg y Qt del repositorio no se comprobaron por separado, porque el AppImage ya las trae incluidas.
- No prometas abrir la interfaz de OpenShot en este entorno sin comprobarla primero.

## Desviación del procedimiento pedido

- El clon en /tmp falló con "No space left on device", porque /tmp es un tmpfs de 512 MB y ya estaba al 100 por ciento con los clones de GIMP y Upscayl de las tareas paralelas.
- El clon se hizo directo en ~/workspace/repos/openshot-qt, que tiene 147 GB libres, y esa es la copia duradera que se entrega.
