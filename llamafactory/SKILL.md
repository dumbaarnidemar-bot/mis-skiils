# LlamaFactory: afinar modelos de lenguaje sin código

## Instalación local (ya hecha, 16 nov 2026)

- Entorno: `~/workspace/tools/llamafactory/venv` (2.1 GB, Python 3.12.3).
- Versiones: **llamafactory 0.9.6.dev0** (editable desde el repo), torch 2.15.0+cpu,
  transformers 5.8.0, trl 0.24.0, peft 0.18.1, accelerate 1.11.0, datasets 4.0.0,
  gradio 5.50.0.
- Repo (fuente + docs): `~/workspace/repos/llamafactory` (commit fc4f229).
- Análisis completo: `~/workspace/your_files/analisis-llamafactory.md`.
- Licencia Apache-2.0. Paper ACL 2024.

## Cuándo usarlo

- Odismar pide afinar un modelo (enseñarle un tema propio), entrenar un LoRA, evaluar un
  modelo, chatear con uno descargado, o usar la Web UI (LlamaBoard) para entrenar sin
  tocar la terminal.
- Es el marco que sí se mantiene para afinar; torchtune quedó solo para leer recetas.

## Comandos que sí funcionan aquí

```sh
~/workspace/tools/llamafactory/venv/bin/llamafactory-cli env        # entorno
~/workspace/tools/llamafactory/venv/bin/llamafactory-cli train --help
~/workspace/tools/llamafactory/venv/bin/llamafactory-cli chat --help
~/workspace/tools/llamafactory/venv/bin/lmf webui                   # LlamaBoard
```

- Verificado 16 nov 2026: `import llamafactory` OK y el CLI lista sus subcomandos.
- El atajo `lmf` es lo mismo que `llamafactory-cli`.

## Detalle que ya mordió una vez

- El primer `pip install -e .` falló con `No space left on device`: el `/tmp` es un
  tmpfs de 512 MB. La solución fue `TMPDIR=<carpeta en ~/workspace>/tmp` delante de pip.
  Si un install grande vuelve a fallar así, usar TMPDIR, no asumir que el disco está lleno.

## Límites reales en este entorno

- **Solo CPU, 7.7 GB de RAM.** Afinar un LLM real no es viable aquí; solo pruebas
  mínimas con modelos diminutos, validar configs y datasets, y chatear con modelos
  pequeños.
- Descargar un modelo pesa de cientos de MB a varios GB: revisar espacio antes.
- Para afinar de verdad hace falta GPU (o un servicio en la nube); aquí se aprende el flujo.
