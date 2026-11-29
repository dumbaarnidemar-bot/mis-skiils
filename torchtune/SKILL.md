# torchtune: post-entrenamiento de LLMs en PyTorch puro

## Instalación local (ya hecha, 16 Nov 2026)

- Venv: `~/workspace/tools/torchtune/venv` (1.4 GB). Repo en `~/workspace/repos/torchtune`
  (commit ef542e4, versión 0.7.0 según version.txt).
- Versiones verificadas: torch **2.15.0+cpu**, torchvision **0.29.2+cpu**, torchao **0.18.0+cpu**,
  torchtune 0.7.0 (editable desde el repo).
- Análisis completo: `~/workspace/your_files/analisis-torchtune.md`.
- Licencia BSD-3-Clause.

## ⚠️ Lo primero que hay que saber

**torchtune ya no se mantiene**: el desarrollo se detuvo en 2025. Sirve para aprender y para
leer recetas de fine-tuning en PyTorch puro. Para afinar modelos de verdad, usa **LlamaFactory**,
que sí se mantiene. Regla: LlamaFactory para hacer, torchtune para entender.

## Cuándo usarlo

- Odismar quiere entender cómo funciona el fine-tuning por dentro (SFT, LoRA, DPO, PPO,
  cuantización): las recetas son Python corto y legible.
- Listar, copiar o validar configs de entrenamiento: `tune ls`, `tune cp`, `tune validate`.
- Inspeccionar la arquitectura de un modelo (Llama, Qwen, Gemma, Mistral, Phi) implementada
  en PyTorch puro, sin la capa de Hugging Face.

## Comandos que sí funcionan aquí

```sh
~/workspace/tools/torchtune/venv/bin/python -c "import torchtune, torch"
~/workspace/tools/torchtune/venv/bin/tune --help
~/workspace/tools/torchtune/venv/bin/tune ls
~/workspace/tools/torchtune/venv/bin/tune ls lora_finetune_single_device
~/workspace/tools/torchtune/venv/bin/tune cp lora_finetune_single_device --config llama3_2/3B_lora_single_device /tmp/mi-config.yaml
~/workspace/tools/torchtune/venv/bin/tune validate --config /tmp/mi-config.yaml
```

## Trampas de la instalación (ya resueltas, no repetir el error)

- **torchtune NO instala torch**: no viene en sus dependencias. Instalarlo aparte con la
  rueda CPU: `pip install torch --index-url https://download.pytorch.org/whl/cpu`.
- **`import torchtune` exige torchvision**: `torchtune/data/_utils.py` lo importa al arrancar.
  Instalar `torchvision` CPU igual que torch.
- **torchao** lo usan LoRA/NF4/cuantización: instalarlo CPU también.
- **`torchtune.__version__` viene vacío** (`""`) en este snapshot de main; la versión real es
  0.7.0 según `version.txt` y el commit ef542e4.
- **Extras no instalados:** `dev` (bitsandbytes, wandb, mlflow) y `async_rl` (torchrl, ray,
  vllm) — pesados y orientados a GPU. Si una receta los pide, el error dirá cuál falta.
- **/tmp es tmpfs de 512 MB:** si un `pip install` grande falla con "No space left on device",
  reintentar con `TMPDIR=~/workspace/tools/torchtune/tmp` delante de pip.

## Límites reales en este entorno

- **Sin GPU ni CUDA:** entrenar modelos reales no es viable (CPU lento, RAM 7.7 GB).
  Solo experimentos de juguete y lectura de código.
- Recetas distribuidas/multi-nodo y vLLM no aplican aquí.
- Descargar pesos grandes (Llama 3 8B ≈ 16 GB) no tiene sentido en esta máquina.
- La librería no se mantiene: no esperar correcciones ni modelos nuevos.
