#!/usr/bin/env python3
"""Genera el tema terracota a partir del tema portada (estilo de los carruseles de Jhei:
fondo café oscuro, bloques terracota #C9674E y titulares en serif recta).
Escribe jhei-terracota.css, tema-terracota.css y fondos-claros-terracota.css.
Los títulos en serif viven en assets/tema-terracota-extra.css (ese sí se edita a mano)."""
import colorsys, re
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
KEEP = {"FF5F57", "FEBC2E", "28C840"}
TONO = 12 / 360


def terracota(hexs):
    if hexs.upper() in KEEP:
        return hexs
    r, g, b = (int(hexs[i:i + 2], 16) / 255 for i in (0, 2, 4))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if s < 0.03 or not (h < 50 / 360 or h > 0.97):
        return hexs
    if s > 0.6 and 0.3 < l < 0.85:  # naranjas -> terracota
        h, s = TONO, 0.54
        if 0.45 < l < 0.62:
            l = 0.546
    elif l < 0.3:
        s *= 0.6
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return "".join(f"{round(c * 255):02X}" for c in (r, g, b))


def convertir(css):
    css = re.sub(r"(#|%23)([0-9A-Fa-f]{6})\b", lambda m: m.group(1) + terracota(m.group(2)), css)
    return "/* GENERADO por scripts/make_tema_terracota.py: no lo edites a mano. */\n" + css


if __name__ == "__main__":
    (ASSETS / "jhei-terracota.css").write_text(convertir((ASSETS / "jhei.css").read_text()))
    (ASSETS / "tema-terracota.css").write_text(convertir((ASSETS / "tema-portada.css").read_text()))
    # la hoja final de venta conserva los colores de la portada del producto
    claros = (ASSETS / "fondos-claros.css").read_text().split("/* Hoja final de venta")[0]
    claros += (ASSETS / "fondos-claros-portada.css").read_text()
    (ASSETS / "fondos-claros-terracota.css").write_text(convertir(claros))
    print("OK tema terracota · FF7A1A ->", terracota("FF7A1A"), "· fondo", terracota("0C0908"))
