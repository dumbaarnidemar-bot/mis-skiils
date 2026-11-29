# Repositorio Upscayl copiado

Fuente: https://github.com/upscayl/upscayl
Copia local: ~/workspace/repos/upscayl
Fecha de copia: 14 Nov 2026
Commit: a00d55f Fix link display for macOS installation instructions
Versión: 2.15.0, según package.json
Tamaño: 415 MB, 312 archivos
Licencia: ver LICENSE en la raíz del repositorio, y Real-ESRGAN_LICENSE.txt

## Qué hay dentro

- README.md: Upscayl es un ampliador de imágenes con inteligencia artificial, libre y de código abierto, para agrandar fotos de baja resolución.
- common/models-list.ts: modelos incluidos, con id exacto para cada uno
- resources/models: digital-art-4x, high-fidelity-4x, remacri-4x, ultramix-balanced-4x, ultrasharp-4x, upscayl-lite-4x y upscayl-standard-4x, cada uno con .bin y .param
- models: realesr-animevideov3-x2, x3 y x4, con .bin y .param
- electron: aplicación de escritorio, con main-window.ts, preload.ts y commands
- renderer: interfaz de la aplicación
- docs: Guide.md, Compatibility-List.md, Model-Conversion-Guide.md y documentación de la API
- scripts: test.py y herramientas de validación

## Modelos incluidos

- upscayl-standard-4x
- upscayl-lite-4x
- high-fidelity-4x
- remacri-4x
- ultramix-balanced-4x
- ultrasharp-4x
- digital-art-4x

## Instalación probada el 15 Nov 2026, sin apt

- AppImage: ~/workspace/tools/upscayl/upscayl-2.15.0-linux.AppImage, 299 MB, v2.15.0, desde https://github.com/upscayl/upscayl/releases/download/v2.15.0/upscayl-2.15.0-linux.AppImage
- CLI: ~/workspace/tools/upscayl/upscayl-bin-20251207-174704-linux/upscayl-bin, 12 MB, release 20251207-174704, desde https://github.com/upscayl/upscayl-ncnn/releases/download/20251207-174704/upscayl-bin-20251207-174704-linux.zip
- Ayuda del CLI: `./upscayl-bin -h` funciona y muestra las opciones, con `-i`, `-o`, `-m`, `-n`, `-s`, `-g`, `-t`, `-j`, `-f` y `-v`.
- Comando de prueba: `./upscayl-bin -i ~/workspace/user/files/14653_0_45ns.jpg -o ~/workspace/edicion-fotos/foto-concierto-upscayl-2x.png -m ~/workspace/repos/upscayl/resources/models -n upscayl-standard-4x -s 2 -f png -v`
- Resultado sin GPU: `vkCreateInstance failed -9` tres veces, luego `Error: Invalid GPU Device`, salida 255, sin archivo de salida.
- AppImage sin FUSE: `dlopen(): error loading libfuse.so.2`, `AppImages require FUSE to run`, salida 1, para `--help` y `--version`.
- AppImage extraída: `./upscayl-2.15.0-linux.AppImage --appimage-extract` funciona, salida 0, y deja `squashfs-root` con `upscayl`, `resources/bin/upscayl-bin` y `resources/models`.
- SwiftShader: la AppImage extraída trae `libvk_swiftshader.so` y `vk_swiftshader_icd.json`. Con `VK_ICD_FILENAMES=$PWD/vk_swiftshader_icd.json` el CLI detecta `[0 SwiftShader Device (Subzero)]`, pero en 110 segundos se quedó en `0.00%`, salida 124 por tiempo agotado, sin archivo.
- Modelo estándar, prueba larga: llegó a `0.22%` en unos 205 segundos, con `-t 32 -j 1:1:1`, y se detuvo a mano porque una foto completa tardaría horas.
- Modelo ligero, foto completa: llegó a `25.93%` en 300 segundos, salida 124 por tiempo agotado, sin archivo. Ritmo de unos 19 minutos por foto completa de 536 por 837.
- Modelo ligero, recorte de prueba: recorte de 200 por 200 de la foto del concierto, ampliado a 400 por 400 en 81 segundos, salida 0, mensaje `Upscayled Successfully!`, archivo `~/workspace/edicion-fotos/test-crop-upscayl-lite-2x.png`, 255 KB, verificado con `muse.read` sin rostros inventados.
- Comando que sí funciona aquí, con SwiftShader: `cd ~/workspace/tools/upscayl/squashfs-root && VK_ICD_FILENAMES=$PWD/vk_swiftshader_icd.json ./resources/bin/upscayl-bin -i ENTRADA.jpg -o SALIDA.png -m $PWD/resources/models -n upscayl-lite-4x -s 2 -f png -v`
- Entorno: Ubuntu 24.04, sin GPU, sin `/dev/dri`, sin `vulkaninfo`, sin `/usr/share/vulkan/icd.d`, solo `libvulkan.so.1` versión 1.3.275.
- No se amplió la foto completa del concierto con Upscayl en este entorno, solo el recorte de prueba de 200 por 200. El primer clon en /tmp falló porque /tmp es un tmpfs de 512 MB al 100 por ciento, y varios archivos de modelo quedaron en cero bytes. El clon final se hizo directo en ~/workspace/repos/upscayl, con 415 MB y 312 archivos, y salida EXIT 0.
- No prometas una ampliación con Upscayl sin instalarlo primero y comprobar la tarjeta gráfica.
