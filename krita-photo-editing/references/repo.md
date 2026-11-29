# Repositorio Krita copiado

Fuente: https://github.com/KDE/krita
Espejo de: https://invent.kde.org/graphics/krita.git
Copia local: ~/workspace/repos/krita
Fecha de copia: 14 Nov 2026
Rama por defecto: master
Licencia: GNU General Public License v3.0 (GPL-3.0)

## Datos verificados en la página de GitHub el 14 Nov 2026

- Commit actual en GitHub: 84bab01aa58580aef2a58c70d38c999b02a141b6
- Commits totales: 67,035
- Estrellas: 10,744
- Forks: 916
- Seguidores: 201
- Etiquetas: 171
- Creado: 9 Oct 2015
- Descripción: Krita es una aplicación libre y de código abierto para crear arte digital desde cero, construida con los frameworks KDE y Qt.
- Uso: artistas de cómic, ilustradores, artistas conceptuales, pintores de mate y textura, y la industria de efectos visuales.
- El repositorio real está en KDE Invent, GitHub es solo un espejo.

## Qué hay dentro (carpetas raíz reales)

- krita: código principal de la aplicación
- libs: bibliotecas del proyecto
- plugins: complementos de Krita
- 3rdparty, 3rdparty_plugins y 3rdparty_vendor: dependencias de terceros
- dev-tools/python: herramientas de Python para desarrollo
- build-tools y cmake: herramientas y guiones de compilación
- packaging: empaquetado para distintos sistemas
- pics: imágenes y recursos visuales
- po: traducciones
- qmlmodules: módulos QML
- sdk: kit de desarrollo
- benchmarks: pruebas de rendimiento
- pch: cabeceras precompiladas
- winquirks: ajustes específicos de Windows
- .github y .gitlab: integración continua
- LICENSES: textos de licencias

## Archivos raíz reales

- CMakeLists.txt: construcción del proyecto con CMake
- README.md: descripción, manual, compilación y moratoria de IA
- HACKING: guía para colaborar en el código
- COPYING: licencia GPL-3.0
- AUTHORS: autores del proyecto
- README.packagers.md: guía para empaquetadores
- README.android.md: notas para Android
- metainfo.yaml: metadatos de la aplicación
- snapcraft.yaml: empaquetado Snap

## Datos verificados en la copia local el 14 Nov 2026

- Commit local: 84bab01, mensaje `GIT_SILENT Sync po/docbooks with svn`, igual al commit actual de GitHub.
- Tamaño local: 795 MB en total, con `.git` de 217 MB.
- Archivos locales: 12,662 sin contar `.git`, 12,691 contando `.git`.
- Remoto: `https://github.com/KDE/krita` en fetch y push.
- Complementos en `plugins`: assistants, color, dockers, extensions, filters, flake, generators, impex, metadata, paintops, platforms, python, qt y tools.
- Bibliotecas en `libs`: brush, flake, image, impex, koplugin, libkis, pigment, psd, psdutils, resources, store, ui y version, entre otras.
- Herramientas de Python en `dev-tools`: python, dev-requirements.txt y krita-mock.
- Compilación con CMake 3.19 o superior, según `CMakeLists.txt` en la raíz.
- Rama estable de referencia en el README: `krita/5.2`, y la rama `master` es el desarrollo posterior.

## Probado con AppImage el 15 Nov 2026

- AppImage: `~/workspace/tools/krita/krita-5.3.4.1-x86_64.AppImage`, 364 MB, de `https://download.kde.org/stable/krita/5.3.4.1/`, extraído en `~/workspace/tools/krita/squashfs-root` (1.1 GB).
- Arranque directo: falla, sin FUSE ni fusermount, con `Cannot mount AppImage, please check your FUSE setup`.
- Extracción con `--appimage-extract`: salida 0.
- Versión bajo Xvfb (`xvfb-run -a AppRun --version`): salida 0, `krita 5.3.4.1 (git bd6e8d0)`, con avisos de Fontconfig sin archivo de configuración.
- Sin Xvfb y con `QT_QPA_PLATFORM=offscreen`: salida 134, `Could not find the Qt platform plugin "offscreen"`, solo existe xcb.
- Exportación con `--export`: probada dos veces (120 y 180 segundos), ambas con salida 124 por tiempo agotado y sin archivo.
- Opción `--script`: no existe en este AppImage, responde `krita: Unknown option 'script'`.
- `kritarunner` directo: salida 127, `libpython3.13.so.1.0: cannot open shared object file`; con `LD_LIBRARY_PATH` a `squashfs-root/usr/lib` su `--help` da salida 0, pero correr el guion de exportación también quedó colgado 180 segundos sin archivo.
- No se compiló el código fuente ni se logró ninguna exportación real con Krita en este entorno.
- No prometas una exportación con Krita en este entorno sin resolver antes ese bloqueo.

## Qué no está verificado

- No se compiló el código fuente de Krita en este entorno.
- El clon en `/tmp` no se pudo hacer como estaba planeado, porque `/tmp` es un tmpfs de 512 MB y estaba lleno al 100 por ciento por otros clones en curso, así que el clon se hizo en `~/workspace/tmp-krita-clone` y luego se copió a `~/workspace/repos/krita`, y la carpeta temporal ya se borró.
