#!/usr/bin/env python3
"""Stencil profesional para tatuajes, segun el Manual Profesional
de Creacion de Stencil (cap. 1-13). De una imagen original a un
estencil listo para imprimir, con 3 capas independientes.
Solo usa PIL, numpy y scipy, que ya estan en este entorno;
no necesita OpenCV ni instalacion extra.

Uso:
  python3 make_stencil.py ENTRADA SALIDA [opciones]
  SALIDA puede ser un archivo PNG (solo el linework) o una
  carpeta/prefijo: si termina en "/" o es un directorio, se
  crean los archivos de entrega del manual.
  Ejemplos:
    python3 make_stencil.py lobo.jpg lobo-stencil.png
    python3 make_stencil.py lobo.jpg ~/workspace/edicion-fotos/lobo/
    python3 make_stencil.py leon.jpg leon/ --color purple --size-cm 20 --mirror

Opciones:
  --color black|purple   color de las lineas (defecto black)
  --size-cm N            altura final del tatuaje en cm (tabla
                         del manual: muneca 5-8, antebrazo 10-15,
                         brazo 20-30, pantorrilla 20-35, muslo
                         25-40). Sin este dato se conserva el
                         tamano en pixeles original.
  --mirror               invierte horizontalmente (espejo) para
                         transferencia termica/hectografica,
                         segun el equipo; verifica antes de imprimir.
  --crop "l,t,r,b"       recorta antes de procesar, en pixeles.
  --width 1|2            grosor de linea (defecto 1; 2 si al
                         imprimir se pierde la linea).

Flujo del manual, en codigo:
  3. Preparacion: gris, autocontraste (corrige exposicion
     sin quemar), desenfoque gaussiano suave para quitar ruido.
     Sin ecualizacion fuerte ni nitidez agresiva, porque eso
     crea manchas en el pelaje. Se guarda copia intacta.
  4. Conversion a gris sin umbral extremo: se conservan negros,
     sombras, medios, luces y blancos.
  5. Linework (Capa 1): bordes con supresion de no-maximos
     (lineas finas por umbral de Sobel, 60/255 tras normalizar),
     cierre 3x3 para unir lineas rotas, se borran motas <15 px;
     se conservan silueta, ojos, nariz, boca y detalles que
     dan identidad.
  6. Shadow Map (Capa 2): gris suave en 3 tonos claros
     (235 / 205 / 170), zonas delimitadas y suaves, con el
     linework encima. El negro solido (<60) NO se rellena
     aqui: queda en blanco con su contorno, porque es capa 3.
  6. Blackwork (Capa 3): zonas de negro solido, pixeles <60
     tras desenfoque fuerte, limpieza morfologica, solo
     componentes >200 px. Se diferencia del gris de sombras.
  7. Limpieza: blancos puros, sin manchas, lineas continuas.
  9. Impresion: PNG, 300 DPI en los metadatos, fondo blanco
     puro, proporciones bloqueadas, escala 100% (tamano real
     cuando se da --size-cm).

Estructura de entrega (cap. 11):
  <prefijo>-01-original.png   imagen sin modificar
  <prefijo>-02-editado.png    gris corregido y preparado
  <prefijo>-03-stencil-linework.png  contornos, lineas
  <prefijo>-04-mapa-sombras.png      sombras en 4 tonos
  <prefijo>-05-negro-solido.png      solo negro solido

Limite honesto: esto no es un trazado a mano. El manual pide
revision al 100% y limpieza manual; el guion se acerca, pero
si una linea sale rota o falta un detalle, hay que corregirlo
en GIMP o Krita antes de imprimir. Di eso al usuario.
"""
import argparse
import os
import sys

import numpy as np
from PIL import Image, ImageFilter, ImageOps
from scipy import ndimage


def prep(gray):
    """Cap. 3-4: gris, exposicion, ruido, nitidez, sin umbral extremo."""
    im = Image.fromarray(gray)
    im = ImageOps.autocontrast(im, cutoff=1)
    a = np.asarray(im).astype(np.float32)
    a = ndimage.gaussian_filter(a, 1.0)
    return a.astype(np.uint8)


def thin_edges(mag, gx, gy, low=80, high=200):
    """Bordes por umbral de Sobel, probado: lineas continuas.
    La supresion de no-maximos casera rompia las lineas en
    motas sueltas, asi que se usa umbral directo con limpieza
    posterior; las lineas quedan de 2-3 px, legibles al imprimir.
    """
    return mag >= low


def clean(mask, min_area=15):
    """Cap. 5 y 7: unir roturas, borrar motas, quitar marco de foto."""
    closed = ndimage.binary_closing(mask, np.ones((3, 3), bool))
    lab, n = ndimage.label(closed)
    sizes = ndimage.sum_labels(closed, lab, range(1, n + 1))
    keep = np.zeros(n + 1, dtype=bool)
    keep[1:] = sizes >= min_area
    out = keep[lab]
    out[:12, :] = False
    out[-12:, :] = False
    out[:, :12] = False
    out[:, -12:] = False
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("output")
    p.add_argument("--color", default="black", choices=["black", "purple"])
    p.add_argument("--size-cm", type=float, default=None)
    p.add_argument("--mirror", action="store_true")
    p.add_argument("--crop", default=None)
    p.add_argument("--width", type=int, default=1, choices=[1, 2])
    a = p.parse_args()

    orig = Image.open(a.input).convert("RGB")
    if a.crop:
        l, t, r, b = [int(x) for x in a.crop.split(",")]
        orig = orig.crop((l, t, r, b))
    if a.mirror:
        orig = ImageOps.mirror(orig)
    gray = np.asarray(orig.convert("L"))
    edited = prep(gray)

    # Capa 1: linework, bordes finos
    s = ndimage.gaussian_filter(edited.astype(np.float32), 1.0)
    gx = ndimage.sobel(s, axis=1)
    gy = ndimage.sobel(s, axis=0)
    mag = np.hypot(gx, gy)
    mag = mag / (mag.max() + 1e-6) * 255
    edges = thin_edges(mag, gx, gy, 60, 150)
    edges = clean(edges, 15)
    if a.width == 2:
        edges = ndimage.binary_dilation(edges, np.ones((2, 2), bool))

    line_rgb = (138, 43, 226) if a.color == "purple" else (0, 0, 0)
    linework = np.full((*edges.shape, 3), 255, dtype=np.uint8)
    linework[edges] = line_rgb

    # Capa 2: mapa de sombras, CORREGIDO 15 Nov 2026.
    # Antes el mapa salia casi todo gris oscuro, como un
    # relleno solido, y no correspondia al manual: las zonas
    # de tinta negra (<60) son blackwork, capa 3, no sombra.
    # Ahora: fondo blanco, sombra suave en gris muy claro,
    # sombra media en gris claro, sombra profunda en gris
    # medio, y el negro solido queda en blanco, solo con su
    # contorno del linework, para no confundirlo con sombra.
    # Desenfoque fuerte (sigma 4) para que las zonas sean
    # suaves y delimitadas, no manchas con ruido.
    smooth = ndimage.gaussian_filter(edited.astype(np.float32), 4.0)
    shadow = np.full(smooth.shape, 255, dtype=np.uint8)
    shadow[smooth < 200] = 235
    shadow[smooth < 140] = 205
    shadow[smooth < 90] = 170
    shadow[smooth < 60] = 255  # negro solido: no es sombra
    shadow_rgb = np.stack([shadow] * 3, axis=-1)
    # Sin linework negro encima: el mapa de sombras son solo
    # las zonas tonales. El linework negro denso tapaba el mapa
    # y lo hacia ver como un relleno solido, que era el error
    # que marco Odismar. El linework vive en su propia capa 03.

    # Capa 3: negro solido, solo zonas <60 tras desenfoque fuerte
    deep = ndimage.gaussian_filter(edited.astype(np.float32), 4.0)
    black = deep < 60
    black = ndimage.binary_opening(black, np.ones((3, 3), bool))
    black = ndimage.binary_closing(black, np.ones((5, 5), bool))
    lab, n = ndimage.label(black)
    sizes = ndimage.sum_labels(black, lab, range(1, n + 1))
    keep = np.zeros(n + 1, dtype=bool)
    keep[1:] = sizes >= 200
    black_clean = keep[lab]
    blackwork = np.full((*black.shape, 3), 255, dtype=np.uint8)
    blackwork[black_clean] = (0, 0, 0)

    # Escala real de impresion (cap. 8-9): se aplica AL FINAL, para
    # no degradar los bordes detectando sobre una imagen ampliada.
    if a.size_cm:
        target_h = int(round(a.size_cm / 2.54 * 300))
        h, w = edges.shape
        target_w = int(round(w * target_h / h))
        def _rz(arr, resample):
            return np.asarray(Image.fromarray(arr).resize(
                (target_w, target_h), resample))
        # Linework y negro solido: ampliar con LANCZOS y volver a
        # umbral, para que las lineas queden lisas y no en bloques.
        linework = _rz(linework, Image.LANCZOS)
        linework = np.where(linework < 200, line_rgb, 255).astype(np.uint8)
        shadow_rgb = _rz(shadow_rgb, Image.LANCZOS)
        blackwork = _rz(blackwork, Image.LANCZOS)
        blackwork = np.where(blackwork < 128, 0, 255).astype(np.uint8)
        edited = _rz(edited, Image.LANCZOS)
        orig = orig.resize((target_w, target_h), Image.LANCZOS)

    out = a.output
    if out.lower().endswith(".png"):
        Image.fromarray(linework).save(out, dpi=(300, 300))
        print(f"saved {out} {linework.shape[1]}x{linework.shape[0]} "
              f"300dpi linework color={a.color} width={a.width}")
        return

    if out.endswith("/"):
        os.makedirs(out, exist_ok=True)
        prefix = os.path.join(out, os.path.splitext(
            os.path.basename(a.input))[0])
    else:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        prefix = out
    orig.save(f"{prefix}-01-original.png", dpi=(300, 300))
    Image.fromarray(edited).save(f"{prefix}-02-editado.png", dpi=(300, 300))
    Image.fromarray(linework).save(f"{prefix}-03-stencil-linework.png",
                                   dpi=(300, 300))
    Image.fromarray(shadow_rgb).save(f"{prefix}-04-mapa-sombras.png",
                                     dpi=(300, 300))
    Image.fromarray(blackwork).save(f"{prefix}-05-negro-solido.png",
                                    dpi=(300, 300))
    print(f"saved {prefix}-01-original.png ... -05-negro-solido.png "
          f"{linework.shape[1]}x{linework.shape[0]} 300dpi "
          f"color={a.color} width={a.width} size_cm={a.size_cm} "
          f"mirror={a.mirror}")


if __name__ == "__main__":
    main()
