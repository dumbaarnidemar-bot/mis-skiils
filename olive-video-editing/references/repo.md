# Repositorio Olive copiado

Fuente: https://github.com/olive-editor/olive
Copia local: ~/workspace/repos/olive
Fecha de copia: 15 Nov 2026
Commit: 7e0e94a README: Fix Patreon logo, links to GitHub releases
Versión: 0.2.0 en desarrollo, según CMakeLists.txt
Tamaño: 50 MB, 2643 archivos, .git de 8.7 MB
Licencia: GPL v3, ver LICENSE en la raíz del repositorio

## Qué hay dentro

- app: código principal en C++17 con Qt, 41 MB
- app/timeline: línea de tiempo no lineal
- app/node: sistema de nodos, con audio, block, color, distort, effect, filter, generator, keying, math, project y time
- app/node/filter: filtros blur, dropshadow, mosaic y stroke
- app/node/effect: efecto opacity
- app/node/color: gestión de color con OCIO
- app/codec: códecs y exportación con FFmpeg, con decoder, encoder, exportcodec y exportformat
- app/cli: línea de comandos, con cliexport, cliprogress y clitask
- app/render: render, caché, OpenGL, audio y subtítulos
- app/dialog/sequence: diálogo de secuencia, con preajustes horizontales 1080p de 1920 por 1080 y 720p de 1280 por 720
- app/config, app/panel, app/widget, app/window y app/ui: interfaz y paneles
- cmake: módulos de compilación, con Sanitizers.cmake
- docker: archivos para construir en contenedor
- tests: pruebas unitarias
- ext: submódulos core y KDDockWidgets, vacíos en la clonación con depth 1

## Qué dice el README

- Olive es un editor de video no lineal gratis para Windows, macOS y Linux.
- Olive es software alfa y se considera muy inestable, así que se usa bajo el propio riesgo.
- Binarios publicados: 0.1.0 alfa y 0.2.0 nightly en desarrollo.
- Las instrucciones de compilación están en https://olivevideoeditor.org/compile

## Instalación probada el 15 Nov 2026

- Release usada: `0.2.0-nightly` del 5 Dic 2024, de https://github.com/olive-editor/olive/releases
- AppImage: `Olive-8ac191ce-Linux-x86_64.AppImage`, 147 MB, SHA256 `30a6c0d18dfb4ff77addd06984348656fd69d153cfa913eb3cde56a60aa14160`
- Ruta: `~/workspace/tools/olive/Olive-8ac191ce-Linux-x86_64.AppImage`
- Extraída con `--appimage-extract` a `~/workspace/tools/olive/squashfs-root`, 500 MB, binario en `squashfs-root/usr/bin/olive-editor`
- Lanzador probado: `~/workspace/tools/olive/olive.sh`, que ejecuta `xvfb-run -a squashfs-root/AppRun "$@"`
- Versión probada: `olive.sh -v` devuelve `0.2.0-8ac191ce`, código de salida 0
- Ayuda probada: `olive.sh -h` muestra `-h, --help`, `-v, --version`, `-f, --fullscreen`, `-x, --export`, `--ts <qm-file>` y `-d, --decompress`
- Interfaz gráfica probada: arranca bajo Xvfb y se queda abierta, con Qt 5.15.2 y controlador Mesa, sin tarjeta de sonido
- Exportación por línea de comandos probada y fallida: `olive.sh -x` sin proyecto y con un archivo `.ove` vacío terminan en `Segmentation fault` de `olive-editor`, con código 124 por tiempo límite
- Causa en el código: `app/core.cpp` dice `Headless export is not fully implemented yet`, y `Core::StartHeadlessExport` está comentado y devuelve falso siempre
- AppImage directa fallida: `dlopen(): error loading libfuse.so.2`, `AppImages require FUSE to run`
- `QT_QPA_PLATFORM=offscreen` fallido: `Could not find the Qt platform plugin "offscreen"`, solo existe `xcb`
- `-version` y `-help` con un solo guion fallidos: `[WARNING] Unknown parameter`, usar `-v` y `-h`
- Video de prueba creado con ffmpeg: `~/workspace/tools/olive/test/fuente-prueba.mp4`, 1080 por 1920, 25 fps, 2 segundos, 61 KB, sin uso en Olive porque `-x` falló antes de exportar
- Sin apt en esta instalación, porque apt estaba ocupado con una actualización lenta

## Qué no está verificado

- No se compiló el código fuente en este entorno.
- No se editó ni exportó ningún Reel real en Olive en este entorno, porque la exportación por línea de comandos falla y la interfaz gráfica no se probó con un proyecto real.
- No se descargaron los submódulos ext/core y ext/KDDockWidgets, que quedaron vacíos en la clonación.
- No prometas una compilación, una exportación por línea de comandos o un preajuste vertical sin comprobarlo primero.
- Nota: la clonación inicial a /tmp falló por falta de espacio, porque /tmp es un tmpfs de 512 MB y ya estaba lleno con otros repos. La clonación se hizo directo a ~/workspace/repos/olive, que tiene 147 GB libres.
