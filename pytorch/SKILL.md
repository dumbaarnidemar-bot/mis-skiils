# PyTorch: tensores y redes neuronales

## Instalación local (ya hecha, 16 nov 2026)

- Entorno: `~/workspace/tools/pytorch/venv` (Python 3.12.3). Actívalo con
  `source ~/workspace/tools/pytorch/venv/bin/activate` o llama directo al python del venv.
- Versión: **torch 2.15.0+cpu** (rueda oficial CPU, no compilado desde fuente).
- Repo (fuente + docs): `~/workspace/repos/pytorch` (v2.16.0a0 en main, commit 7d191ca).
- Análisis completo: `~/workspace/your_files/analisis-pytorch.md`.
- Licencia BSD-3-Clause.

## Cuándo usarlo

- Odismar pide trabajar con tensores, entrenar o probar una red neuronal, o procesar imágenes
  con un modelo que corra sobre torch (casi todos).
- Base de Transformers, LlamaFactory y torchtune: sin torch, nada de eso funciona.

## Comandos que sí funcionan aquí

```sh
~/workspace/tools/pytorch/venv/bin/python -c "import torch; print(torch.__version__)"
~/workspace/tools/pytorch/venv/bin/python -c "
import torch
x = torch.randn(3, 4)
m = torch.nn.Sequential(torch.nn.Linear(4, 8), torch.nn.ReLU(), torch.nn.Linear(8, 2))
print(m(torch.randn(1, 4)).shape)"
```

- Verificado 16 nov 2026: tensores, red 4→8→2, autograd — todo OK.
- `numpy` está instalado en el venv (torch lo necesita para interoperar).

## Límites reales en este entorno

- **Solo CPU, sin GPU.** `torch.cuda.is_available()` es False. Entrenar modelos grandes es
  lento; inferencia de modelos pequeños, bien.
- No compilar PyTorch desde fuente aquí (exige CUDA, horas y mucha RAM): la rueda CPU es el
  camino correcto.
- El código que pida `.cuda()` falla; usa siempre `device='cpu'`.
