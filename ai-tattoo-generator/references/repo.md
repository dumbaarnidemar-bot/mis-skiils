# Repositorio AI Tattoo Generator copiado

Fuente: https://github.com/BcanGRG/AI-Tattoo-Generator
Copia local: ~/workspace/repos/ai-tattoo-generator
Fecha de copia: 15 Nov 2026
Commit: 535475a new adding icon added
Tamaño: 604 KB, 100 archivos
Licencia: no hay archivo LICENSE en el repo

## Qué hay dentro

- app: módulo Android único, con `applicationId` `com.bcan.aitattoogenerator`, versión 1.0, `compileSdk` 35, `minSdk` 24 y `targetSdk` 35
- app/src/main/java/com/bcan/aitattoogenerator/MainActivity.kt: actividad única que muestra la navegación
- app/src/main/java/com/bcan/aitattoogenerator/presentation/generate/GenerateScreen.kt: campo Describe Your Tattoo, sección de estilos, sección Advanced Design y botón Generate
- app/src/main/java/com/bcan/aitattoogenerator/presentation/generate/sections/SelectStyleSection.kt: repite 10 veces el mismo elemento de estilo
- app/src/main/java/com/bcan/aitattoogenerator/presentation/generate/components/SelectStyleItem.kt: tarjeta azul de 70 dp que siempre dice Watercolor
- app/src/main/java/com/bcan/aitattoogenerator/presentation/generate/sections/TitleAndGetProSection.kt: título Describe Your Tattoo y botón Get Pro
- app/src/main/java/com/bcan/aitattoogenerator/presentation/generate/sections/AdvancedDesignSection.kt: tarjeta Advanced Design (Optional)
- app/src/main/java/com/bcan/aitattoogenerator/presentation/mytattoos/MyTattoosScreen.kt: solo muestra el texto My Tattoos Screen
- app/src/main/java/com/bcan/aitattoogenerator/presentation/utils/navigation: navegación con dos gráficos, Generate y My Tattoos, y barra inferior
- app/src/main/java/com/bcan/aitattoogenerator/ui/theme: colores, gradientes, tema y tipografía
- app/src/main/res: iconos, iconos de launcher en webp y valores con `app_name` AI Tattoo Generator
- gradle/libs.versions.toml: AGP 8.7.3, Kotlin 2.0.21, Compose BOM 2025.01.00, Retrofit 2.9.0, Room 2.6.1, Hilt 2.50, OkHttp 4.12.0, Coil 2.5.0, Lottie 6.3.0, Firebase BOM 33.8.0 y google-services 4.4.2
- gradle/wrapper/gradle-wrapper.properties: Gradle 8.10.2
- Total de código Kotlin: 867 líneas

## Qué no tiene el repo

- No hay README.md, ni LICENSE, ni instrucciones de uso.
- No hay ViewModel, repositorio, servicio de API, DAO ni entidad de Room en el código.
- No hay cliente Retrofit, URL base, clave de API ni modelo de imagen.
- No hay archivo `google-services.json`, así que Firebase no está configurado en el repo.
- No hay lógica de stencil, ni de edición de fotos, ni de guardado de diseños.
- El botón Generate tiene `onClick = {}` vacío, y el botón Get Pro también.
- No hay pruebas de generación, solo ExampleUnitTest y ExampleInstrumentedTest de plantilla.

## Qué necesita para funcionar

- Android Studio con el SDK de Android, Java 11 y Gradle 8.10.2, según `build.gradle.kts` y `gradle-wrapper.properties`.
- Un servicio de generación de imágenes con su clave y su costo, que el repo no trae y hay que elegir aparte.
- Un teléfono Android con `minSdk` 24 o más, como el Samsung Galaxy A15 de Odismar.

## Qué no está verificado

- No se compiló la app, porque en este entorno no hay Java, ni Android SDK, ni `sdkmanager`, ni `adb`, ni Gradle, verificado el 15 Nov 2026 con `which java` sin resultado.
- No se probó la generación de tatuajes con esta app, porque el código no tiene generación.
- La generación que sí funciona aquí es con `media.generate_image`, y el stencil con el guion `scripts/make_stencil.py`. Versión 4 del 15 Nov 2026, según el Manual Profesional de Creación de Stencil de Odismar: solo PIL, numpy y scipy (sin OpenCV, porque las instalaciones de apt se pierden al cambiar el equipo virtual), preparación con autocontraste, linework por Sobel 60/255, mapa de sombras en 4 tonos, negro sólido separado, limpieza, salida a 300 DPI y estructura de entrega 01-original, 02-editado, 03-linework, 04-mapa-sombras, 05-negro-solido, con --size-cm, --mirror, --crop y --width. Probado en un león realista y en el lobo de tinta de Odismar. El modo viejo `fill` de umbral simple y el Canny de la versión 3 quedaron como historia: el primero dejaba manchas y el segundo dependía de OpenCV.
