#!/usr/bin/env python3
"""Revisa que un PDF regalo se vea bien en iPhone / Mac (visor de Apple).

Uso: python3 tema/verificar_pdf.py archivo.pdf

Falla si encuentra lo que el visor de Apple dibuja como rectángulos sólidos:
capas con máscara suave (sombras difuminadas, degradados con transparencia).
También avisa si alguna imagen pesa más de 200 KB.
"""
import sys
import pikepdf

pdf = pikepdf.open(sys.argv[1])
smask = groups = heavy = 0
for n, page in enumerate(pdf.pages, 1):
    imgs = page.get_images() if hasattr(page, "get_images") else page.images
    for name, obj in imgs.items():
        if "/SMask" in obj:
            smask += 1
        size = len(obj.read_raw_bytes())
        if size > 200 * 1024:
            heavy += 1
            print(f"Página {n}: imagen de {size // 1024} KB (más de 200 KB)")
    res = page.obj.get("/Resources", {})
    for gs in res.get("/ExtGState", {}).values():
        if "/SMask" in gs and gs.SMask != pikepdf.Name.None_:
            groups += 1
print(f"Imágenes con máscara: {smask} · Máscaras de transparencia: {groups} · Imágenes de más de 200 KB: {heavy}")
if smask or groups:
    raise SystemExit("MAL: este PDF se va a ver con rectángulos en iPhone/Mac. Quita sombras con blur y degradados transparentes.")
print("OK: compatible con iPhone, Mac, Android y computador.")
