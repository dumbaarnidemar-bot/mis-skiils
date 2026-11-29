# Repositorio Kdenlive copiado

Fuente: https://github.com/KDE/kdenlive
Copia local: ~/workspace/repos/kdenlive
Fecha de copia: 15 Nov 2026
Commit: 67132be GIT_SILENT Sync po/docbooks with svn
Versión: 27.03.70 en desarrollo, según CMakeLists.txt
Tamaño: 157 MB, 1891 archivos, .git de 23 MB
Licencia: GPL, ver COPYING y LICENSES en la raíz del repositorio

## Qué hay dentro

- src: código principal en C++, con bin, monitor, effects, jobs, library, project, profiles y pythoninterfaces
- data: perfiles, efectos, codificación, LUT, lumas, diseños e iconos
- data/profiles/vertical_1080p_25: perfil vertical 1080 por 1920, 25 fps, aspecto 9:16
- data/layouts/editing_vertical.json: diseño de paneles para edición vertical
- data/encodingprofiles.rc: perfiles de codificación, con DNxHD, ProRes, MJPEG y x264
- data/effects: efectos de audio y video en XML
- data/luts: LUT como BLUE_TINT.cube y CINEMATIC.cube
- plugins: complementos del proyecto
- renderer: motor de renderizado
- tests: pruebas del proyecto, 4.0 MB
- po: traducciones, 64 MB
- dev-docs: guías de compilación, arquitectura, formato de archivo, MLT y empaquetado
- packaging: Flatpak, Snap y otros empaquetados
- README.md: editor de video libre y de código abierto, con MLT, Qt y KDE Frameworks 6

## Probado con AppImage el 15 Nov 2026

- AppImage: `~/workspace/tools/kdenlive/kdenlive-26.08.3-x86_64.AppImage`, 205 MB, de `https://download.kde.org/stable/kdenlive/26.08/linux/`, extraído en `~/workspace/tools/kdenlive/squashfs-root` (734 MB).
- Arranque directo: falla, sin FUSE ni fusermount, con `Cannot mount AppImage, please check your FUSE setup`.
- Extracción con `--appimage-extract`: salida 0, e incluye `melt`, `melt-7`, `kdenlive_render` y `ffmpeg` en `squashfs-root/usr/bin/`.
- Interfaz con `AppRun --version` bajo Xvfb: salida 127, `AppRun.wrapped: error while loading shared libraries: libOpenGL.so.0: cannot open shared object file`, porque el equipo no tiene libOpenGL y el AppImage no la incluye.
- `melt -version`: salida 0, `melt 7.43.0`.
- Render real con melt: `melt test.mp4 -consumer avformat:melt-test.mp4 vcodec=libx264 acodec=aac`, con un video de prueba de 3 segundos y 640 por 360, produjo un MP4 de 72 KB y 3.008 segundos con salida 0.
- Avisos no fatales de melt al cargar módulos Qt y OpenGL (`libmltglaxnimate-qt6.so`, `libmltmovit.so`, `libmltqt6.so`), por la falta de libOpenGL.so.0, sin impedir el render.
- `kdenlive_render` no se probó directo, porque necesita un proyecto `.kdenlive` real.

## Qué no está verificado

- No se compiló el código fuente de Kdenlive en este entorno.
- No se probó la edición de un Reel en la interfaz de Kdenlive en este entorno, porque la interfaz no arranca aquí.
- No prometas abrir la interfaz de Kdenlive en este entorno sin resolver antes la falta de libOpenGL.so.0.
- La compilación según dev-docs/build.md pide Qt 6.10 o superior, KDE Frameworks 6.21 o superior y MLT 7.42 o superior, y eso no se comprobó en este equipo.
