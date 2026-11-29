# VoiceStudio: clonar voces y generar voz (OmniVoice)

## Instalación local (ya hecha, 18 nov 2026)

- Repo: `~/workspace/repos/voicestudio` (v0.5.9-beta.6, AGPL-3.0). Solo se usa el **backend Python (FastAPI)**; la app Electron no corre aquí (sin pantalla).
- Entorno: `~/workspace/repos/voicestudio/.venv` (Python 3.11.18, torch 2.10.0+cpu), creado con `uv sync --locked --no-group cuda --group cpu`. `uv` en `~/.local/bin/uv` (0.13.9).
- Motor: **OmniVoice (k2-fsa/OmniVoice)**, 3.27 GB en `~/.cache/huggingface/hub/`. Licencia del modelo **CC-BY-NC (no comercial)**.
- Análisis completo: `~/workspace/your_files/analisis-voicestudio.md`.
- Backend corriendo en `http://127.0.0.1:3900` (salud: `GET /health`).

## Cuándo usarlo

- Odismar pide clonar su voz o generar audio con su voz clonada (perfil id `c20615bd`, nombre "Odismar", idioma `es`).
- No reinstalar Coqui TTS/XTTS: Odismar lo detuvo y borró el 17 nov 2026. VoiceStudio es el motor vigente.

## Arrancar el backend (si no corre)

```sh
cd ~/workspace/repos/voicestudio
export PATH="$HOME/.local/bin:$PATH" TMPDIR=~/workspace/tmp UV_CACHE_DIR=~/workspace/tmp/uv-cache HF_HUB_DISABLE_XET=1 NO_PROXY=localhost,127.0.0.1 no_proxy=localhost,127.0.0.1
nohup uv run --no-sync uvicorn main:app --app-dir backend --host 127.0.0.1 --port 3900 > ~/workspace/tools/voicestudio/backend.log 2>&1 & disown
```

Parar: `pkill -f "venv/bin/uvicorn"` (no usar `pkill -f "uvicorn main:app"`, se mata el propio shell).

## Generar voz con el perfil de Odismar

```sh
curl -s --no-buffer --max-time 1500 -X POST http://127.0.0.1:3900/generate \
  -F "text=<TEXTO>" -F "profile_id=c20615bd" -F "language=es" \
  -F "engine=omnivoice" -F "num_step=16" -F "stream=true" \
  -o salida.ndjson
# El audio final queda en ~/.omnivoice/outputs/<id>.wav (el evento "done" trae id y ruta)
```

- `num_step`: 8 rápido, 16 equilibrado, 32 máxima calidad (por defecto del motor: 32).
- La referencia del perfil es un clip de 14.3 s de su grabación (`~/workspace/tools/voicestudio/odismar-ref-corto.wav`). **El motor no acepta referencias de más de 75 s.**
- Crear otro perfil: `POST /profiles` multipart con `name`, `kind=clone`, `language`, `ref_audio` (WAV/MP3/M4A) y `ref_text` (transcripción exacta del clip).

## Verificación hecha (18 nov 2026)

- `~/workspace/tools/voicestudio/prueba-voz-odismar.wav` (1.68 s, "Hola, soy Odismar."): faster-whisper transcribe exacto ✓
- `~/workspace/tools/voicestudio/prueba-voz-odismar-frase-completa.wav` (4.80 s, frase completa del guion): faster-whisper transcribe exacto ✓
- El parecido con su voz real NO se verificó aquí: debe escucharlo Odismar.

## Límites reales en este entorno

- **Solo CPU: ~90-120x más lento que tiempo real.** Carga del modelo ~40 s; 1.68 s de audio (8 pasos) = 149 s; 4.80 s (16 pasos) = 569 s. Un guion de Reel de 45 s tardaría ~45-90 min; un video largo de 5 min, varias horas. Para pruebas cortas sirve; para producción diaria, no.
- RAM justa: el backend avisa "Low memory: 1.3 GB free" al cargar; uvicorn usa ~1.3 GB RSS. No hubo OOM, pero no cargar otros modelos a la vez.
- Dos trampas del sandbox (ver análisis): `NO_PROXY` con IPv6 entre corchetes rompe httpx (`Invalid port: ':1]'`) — arrancar siempre con `NO_PROXY=localhost,127.0.0.1`; el instalador de modelos de la app rechaza descargas por el proxy — descargar modelos directo con `snapshot_download` al caché de HF.
- Licencia CC-BY-NC: revisar antes de usar la voz clonada en contenido monetizado.
