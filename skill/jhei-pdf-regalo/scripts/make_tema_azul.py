#!/usr/bin/env python3
"""Genera el tema azul (assets/jhei-azul.css y assets/tema-azul.css) a partir del tema portada.

Rota el tono de todos los colores cálidos (naranjas, marrones, grises tibios) hacia
cian/azul marino conservando su luminosidad y saturación. Los semáforos de la
ventana de Claude Code se conservan. Vuelve a correrlo si cambias jhei.css o tema-portada.css.
"""
import colorsys, re
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
KEEP = {"FF5F57", "FEBC2E", "28C840"}          # semáforo de la ventana
CIAN, MARINO = 192 / 360, 218 / 360             # acentos claros / fondos oscuros


def azul(hexs):
    if hexs.upper() in KEEP:
        return hexs
    r, g, b = (int(hexs[i:i + 2], 16) / 255 for i in (0, 2, 4))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if s < 0.03:
        return hexs
    h = CIAN if l > 0.38 else MARINO
    if l > 0.38:
        s = min(1, s * 1.05)
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return "".join(f"{round(c * 255):02X}" for c in (r, g, b))


def convertir(css):
    css = re.sub(r"(#|%23)([0-9A-Fa-f]{6})\b", lambda m: m.group(1) + azul(m.group(2)), css)
    return "/* GENERADO por scripts/make_tema_azul.py: no lo edites a mano. */\n" + css


def bg_rgb():
    h = azul("0C0908")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


if __name__ == "__main__":
    (ASSETS / "jhei-azul.css").write_text(convertir((ASSETS / "jhei.css").read_text()))
    (ASSETS / "tema-azul.css").write_text(convertir((ASSETS / "tema-portada.css").read_text()))
    print("OK tema azul · fondo", bg_rgb(), "· naranja FF7A1A ->", azul("FF7A1A"), "· FF8A33 ->", azul("FF8A33"))
