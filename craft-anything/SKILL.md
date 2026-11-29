# Craft Anything: estudiar y reconstruir cualquier app (motor en Rust)

## Instalación local (ya hecha, 16 Nov 2026)

- Binario: `~/workspace/tools/craft-anything/craft-anything-cli` (enlace al release v0.6.1,
  Linux x86_64, `craft-anything-cli 0.6.1`). La app de escritorio está en la misma carpeta
  (`craft-anything`). Tarball original guardado en la misma carpeta por si hay que reinstalar.
- Repo (fuente + docs): `~/workspace/repos/craft-anything` (commit 21ffa65).
- Análisis completo: `~/workspace/your_files/analisis-craft-anything.md`.
- Licencia MIT OR Apache-2.0. `doctor` dice `healthy: true`.

## Cuándo usarlo

- Odismar pide estudiar cómo funciona una app, sitio o juego, o quiere su propia versión
  (clon en sala limpia): es el motor que hace lo mismo que la skill Replica, pero con
  verificación medible.
- Inventariar, comparar o inspeccionar archivos, paquetes o carpetas (APK, ZIP, ASAR, bundles
  web, ELF/PE/Mach-O/WASM): `core-archive-show`, `core-archives-compare`, `js-app-map`.
- Cuando Replica pide el "diff" de paridad: Craft Anything compara lo construido con el
  original y lista lo que aún no coincide.

## Reglas que nunca se rompen

- **Clean room por defecto:** no se lee nada de dentro del original (ni código, ni archivos, ni
  fuente de la página). Solo lo visible. Las herramientas que mirarían dentro se rechazan y
  dicen cómo activar Deep.
- **Deep (`--deep`) solo para software propio o con permiso** (como los proyectos de Odismar).
  Deep usa todas las herramientas, incluido Ghidra si estuviera instalado (no lo está).
- **Nunca copiar** código, logo, texto, contenido, fotos ni APIs privadas del original.
  El clon recrea maquetación, estilo y comportamiento, con marca propia.
- **Nada se publica sin la aprobación de Odismar.**

## Comandos que sí funcionan aquí

```sh
~/workspace/tools/craft-anything/craft-anything-cli --version   # 0.6.1
~/workspace/tools/craft-anything/craft-anything-cli doctor      # revisa instalación y motores
~/workspace/tools/craft-anything/craft-anything-cli commands    # 323 herramientas (JSON)
~/workspace/tools/craft-anything/craft-anything-cli core-archive-show --path <carpeta> --limit 20
~/workspace/tools/craft-anything/craft-anything-cli --deep core-archive-show --path <carpeta>
~/workspace/tools/craft-anything/craft-anything-cli --deep core-target-open --path <carpeta|archivo>
```

- Cada llamada de CLI es una sesión nueva: el objetivo abierto en una llamada no sigue abierto
  en la siguiente. Pasa `--path` en cada herramienta que lo acepte.
- `commands` devuelve un JSON grande (140 KB): pásalo por `python3 -c` con `json.load` para
  contar o filtrar, no lo pegues entero en el chat.

## Límites reales en este entorno

- **No hay agente de programación conectado** (`doctor` lo dice: "No AI backend is set up").
  `rebuild` necesita Claude Code, Codex, Copilot u otro agente con sesión iniciada, y aquí no
  hay ninguno. La inspección (sin IA) funciona completa; la reconstrucción automática, no.
- Motores opcionales no instalados: Ghidra, adb, JADX, Apktool, Frida, Java, Chromium, mitmproxy.
  Todos opcionales; el motor propio en Rust cubre lo básico.
- La app de escritorio (`craft-anything`) necesita entorno gráfico; aquí se usa el CLI.
- Está en alfa temprana (v0.6.1): las verificaciones de comportamiento para apps y juegos son
  parciales. No prometer un clon perfecto.

## Flujo recomendado con Replica

1. Replica fase 1 (recon) para el plan y las pantallas, como siempre.
2. Craft Anything para inventariar el objetivo y, al final, comparar el clon con el original
   (`core-archives-compare` para archivos, y revisión visual pantalla por pantalla en 2–3 anchos).
3. Anotar el puntaje de paridad y lo que falta, como pide la fase diff de Replica.
