# Transformers de Hugging Face: modelos listos para usar

## Instalación local (ya hecha, 16 nov 2026)

- Entorno: `~/workspace/tools/transformers/venv` (Python 3.12.3).
- Versiones: **transformers 5.23.0 + torch 2.15.0+cpu**.
- Repo (fuente + docs): `~/workspace/repos/transformers` (commit 696c46b).
- Análisis completo: `~/workspace/your_files/analisis-transformers.md`.
- Licencia Apache-2.0.

## Cuándo usarlo

- Odismar pide usar un modelo preentrenado: clasificar texto o imágenes, resumir, traducir,
  responder preguntas, transcribir audio (Whisper), o probar un modelo del Hub.
- Base de LlamaFactory y torchtune.

## Comandos que sí funcionan aquí

```sh
~/workspace/tools/transformers/venv/bin/python -c "import transformers, torch; print(transformers.__version__, torch.__version__)"
~/workspace/tools/transformers/venv/bin/python -c "from transformers import pipeline; clf = pipeline('sentiment-analysis'); print(clf('Me encanta este taller'))"
```

- La segunda línea descarga el modelo por defecto del Hub (cientos de MB) la primera vez.
- 548 familias de modelos en `src/transformers/models/` del repo.

## Detalle que ya mordió una vez

- `pip install transformers` **no instala torch** en la v5: es dependencia opcional. Si un
  entorno nuevo da `No module named 'torch'`, instalarlo aparte:
  `pip install torch --index-url https://download.pytorch.org/whl/cpu`.

## Límites reales en este entorno

- **Solo CPU, sin GPU.** Modelos grandes (LLMs de 7B+) no corren de forma útil; solo modelos
  pequeños (BERT, Whisper tiny, clasificación).
- Cada modelo descargado pesa de cientos de MB a varios GB: revisar espacio antes de bajar uno.
- Entrenar aquí solo sirve para pruebas mínimas.
