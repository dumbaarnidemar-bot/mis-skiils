#!/usr/bin/env python3
"""Faithful photo enhancement, no invention.

Usage: python3 faithful_enhance.py INPUT.jpg OUTPUT.jpg
Upscales 2x with Lanczos, lifts shadows with gamma 0.82,
applies autocontrast, gentle colour, contrast, brightness
and sharpness, plus unsharp mask. It adds no people,
faces, objects or details. Tested 14 Nov 2026 on the
concert photo 536x837, output 1072x1674.
"""
import sys
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
w, h = im.size
im2 = im.resize((w * 2, h * 2), Image.LANCZOS)
blur = im2.filter(ImageFilter.GaussianBlur(0.6))
im2 = Image.blend(im2, blur, 0.15)
gamma = 0.82
lut = [int(255 * (i / 255) ** gamma) for i in range(256)]
im2 = im2.point(lut * 3)
im2 = ImageOps.autocontrast(im2, cutoff=1)
im2 = ImageEnhance.Color(im2).enhance(1.08)
im2 = ImageEnhance.Contrast(im2).enhance(1.10)
im2 = ImageEnhance.Brightness(im2).enhance(1.04)
im2 = ImageEnhance.Sharpness(im2).enhance(1.5)
im2 = im2.filter(ImageFilter.UnsharpMask(radius=2, percent=110, threshold=2))
im2.save(out, "JPEG", quality=95, subsampling=0)
print(f"saved {out} {im2.size}")
