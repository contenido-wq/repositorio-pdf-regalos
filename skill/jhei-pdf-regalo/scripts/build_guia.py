#!/usr/bin/env python3
"""Spec JSON -> "guía" de páginas fijas 720x1100 (formato premium: misma plantilla en todas las páginas).

Uso: python3 build_guia.py guia.json salida.pdf

Páginas: cover | texto (bloques) | sistema (título, frase, captura con números, pasos, prompt,
"está bien hecho cuando", "necesitas") | final (cierre con botón; el precio es opcional).
Bloques de "texto": p, h2, num, tabla, prompt, checks, nota.
Marcado: ==palabra== (bloque terracota), **negrita**, [hueco] resaltado dentro de prompts.
Las rutas de imagen son relativas a la carpeta del spec. Cada imagen: JPEG plano de menos de 200 KB
(sin transparencias: iPhone/Mac). Falla si una página se desborda o si el PDF trae máscaras.
"""
import html, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_pdf import ASSETS, MAX_IMG, verificar  # noqa: E402

W, H = 720, 1100
HANDLE = "@jheitrujillob"


def md(s):
    s = html.escape(s or "", quote=False)
    s = re.sub(r"==(.+?)==", r"<em>\1</em>", s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


def code(s):
    return re.sub(r"(\[[^\]\n]+\])", r"<i>\1</i>", html.escape(s, quote=False))


CSS = """
@font-face{font-family:S;src:url(%(f)s/instrument-serif.ttf)}
@font-face{font-family:G;src:url(%(f)s/google-sans-flex.woff2)}
@font-face{font-family:M;src:url(%(f)s/google-sans-code.woff2)}
@page{size:720px 1100px;margin:0}
*{margin:0;padding:0;box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:G;color:#120B0A;background:#120B0A}
b{font-weight:700}
.page{width:720px;height:1100px;overflow:hidden;position:relative;background:#F7F0E5;display:flex;flex-direction:column;break-after:page}
.top{display:flex;justify-content:space-between;align-items:center;padding:26px 44px 0;font-size:12.5px;flex:none}
.top b{font-family:S;font-weight:400;font-size:19px}
h1{font-family:S;font-weight:400;font-size:54px;line-height:1.02}
h1 em,h2 em{font-style:normal;background:#C9674E;color:#fff;padding:0 9px 3px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
h2{font-family:S;font-weight:400;font-size:29px;line-height:1.1;margin:20px 0 8px}
.head{display:flex;justify-content:space-between;align-items:center;gap:22px;padding:14px 44px 0;flex:none}
.head .deck{font-size:17px;line-height:1.4;margin-top:16px}
.tile{width:132px;height:132px;border-radius:18px;flex:none;display:block}
.cuerpo{padding:12px 44px 0;flex:1;min-height:0;font-size:17px;line-height:1.5}
.cuerpo p{margin:8px 0}
.shot{text-align:center;padding:16px 44px 0;flex:none}
.marco{display:inline-block;position:relative;max-width:100%%}
.marco img{display:block;max-width:632px;border-radius:12px;border:1px solid #E3D6C4}
.n{display:inline-flex;flex:none;align-items:center;justify-content:center;width:23px;height:23px;border-radius:12px;background:#120B0A;color:#fff;font-size:12px;font-weight:700}
.pin{position:absolute;background:#C9674E;border:2px solid #fff;width:27px;height:27px;border-radius:14px;margin:-13px 0 0 -13px}
.ley{display:flex;justify-content:center;gap:26px;padding:10px 44px 0;font-size:15px;flex:none}
.ley span,.num div{display:flex;gap:9px;align-items:flex-start}
.ley span{align-items:center}
.num{display:flex;flex-direction:column;gap:8px;font-size:16.5px;line-height:1.42}
.pasos{padding:14px 44px 0;flex:none}
.franja{display:block;width:720px;flex:none}
.oscuro{background:#120B0A;color:#F7F0E5;flex:1;min-height:0;padding:4px 44px 52px}
.sistema .relleno{flex:1;min-height:12px}
.sistema .oscuro{flex:none}
.oscuro h2{margin:2px 0 8px;font-size:27px}
pre{font-family:M;font-size:13.2px;line-height:1.55;white-space:pre-wrap}
pre i{font-style:normal;color:#E89A83}
.caja{background:#120B0A;color:#F7F0E5;border-radius:12px;padding:16px 20px;margin:10px 0}
.caja h3{font-family:S;font-weight:400;font-size:21px;color:#E89A83;margin-bottom:6px}
.ok{color:#E89A83;font-size:15.5px;margin-top:11px;line-height:1.4}
.pie{position:absolute;left:44px;right:44px;bottom:18px;display:flex;justify-content:space-between;font-size:12px;color:#CBBEB0}
table{width:100%%;border-collapse:collapse;font-size:15.5px;line-height:1.4;margin:6px 0}
th{font-family:S;font-weight:400;font-size:20px;text-align:left;border-bottom:2px solid #120B0A;padding:5px 10px 5px 0}
td{border-bottom:1px solid #DDCFBC;padding:7px 10px 7px 0;vertical-align:top}
.checks div{display:flex;gap:12px;margin:9px 0;align-items:flex-start}
.checks i{width:18px;height:18px;border:2px solid #120B0A;border-radius:5px;flex:none;margin-top:1px}
.nota{border-left:4px solid #C9674E;padding:2px 0 2px 14px;margin:14px 0;font-size:17px}
.cover{background:#120B0A}
.cover img{display:block;width:720px}
.cover .sub{position:absolute;left:0;right:0;bottom:56px;text-align:center;color:#F7F0E5;font-family:S;font-size:34px;line-height:1.1}
.cover .sub small{display:block;font-family:G;font-size:15px;color:#E89A83;margin-top:10px}
.final{background:#F5EEE1;text-align:center;align-items:center}
.final>img{display:block;width:720px}
.final h1{font-size:56px;margin-top:38px}
.final h1 em{background:#F2590C;display:inline-block;margin-top:6px}
.final p{font-size:18px;line-height:1.5;padding:22px 60px 0}
.final ul{list-style:none;text-align:left;margin-top:26px;font-size:17.5px;line-height:2.1}
.final li b{color:#C2470A}
.precio{font-size:38px;font-weight:800;margin-top:14px;line-height:1.1}
.precio small{display:block;font-size:12px;font-weight:400;color:#6B5D52}
.btn{display:block;width:600px;background:#F2590C;color:#fff;text-decoration:none;font-weight:700;font-size:18px;border-radius:12px;padding:20px;margin-top:36px;font-size:20px}
.tras{font-size:15px;margin-top:14px;color:#6B5D52}
.tras a{color:#C2470A}
"""


def num(items):
    return '<div class="num">' + "".join(f'<div><span class="n">{i}</span><span>{md(t)}</span></div>' for i, t in enumerate(items, 1)) + "</div>"


def precio(p):
    if not p.get("price"):
        return ""
    return f'<div class="precio">{md(p["price"])}<small>{md(p.get("price_note", ""))}</small></div>'


def bloque(b):
    k, v = b[0], b[1:]
    if k == "p":
        return f"<p>{md(v[0])}</p>"
    if k == "h2":
        return f"<h2>{md(v[0])}</h2>"
    if k == "num":
        return num(v[0])
    if k == "nota":
        return f'<div class="nota">{md(v[0])}</div>'
    if k == "checks":
        return '<div class="checks">' + "".join(f"<div><i></i><span>{md(t)}</span></div>" for t in v[0]) + "</div>"
    if k == "tabla":
        th = "".join(f"<th>{md(c)}</th>" for c in v[0])
        tr = "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in f) + "</tr>" for f in v[1])
        return f"<table><tr>{th}</tr>{tr}</table>"
    if k == "prompt":
        return f'<div class="caja"><h3>{md(v[0])}</h3><pre>{code(v[1])}</pre></div>'
    raise SystemExit(f"Bloque desconocido: {k}")


def main():
    spec_path, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    base = spec_path.parent
    spec = json.loads(spec_path.read_text(encoding="utf-8"))

    def src(r):
        p = base / r
        if p.stat().st_size > MAX_IMG or p.suffix.lower() not in (".jpg", ".jpeg"):
            raise SystemExit(f"{r}: debe ser JPEG de menos de 200 KB")
        return p.as_uri()

    franja = f'<img class="franja" src="{src(spec["franja"])}">'
    pages = []
    for n, p in enumerate(spec["pages"], 1):
        top = f'<div class="top"><span>{md(p.get("kicker", ""))}</span><b>{HANDLE}</b></div>'
        pie = f'<div class="pie"><span>{md(p.get("necesitas", ""))}</span><span>{n}</span></div>'
        t = p["type"]
        if t == "cover":
            body = f'<img src="{src(p["image"])}"><div class="sub">{md(p["sub"])}<small>{md(p["small"])}</small></div>'
        elif t == "final":
            body = (f'<img src="{src(p["image"])}"><h1>{md(p["title"])}<br><em>{md(p["title2"])}</em></h1><p>{md(p["text"])}</p>'
                    f'<ul>{"".join(f"<li>{md(x)}</li>" for x in p["bullets"])}</ul>'
                    f'{precio(p)}'
                    f'<a class="btn" href="{p["link"]}">{md(p["button"])}</a>'
                    f'<div class="tras">{md(p["note"])}</div>')
        elif t == "texto":
            tile = f'<img class="tile" src="{src(p["tile"])}">' if p.get("tile") else ""
            body = (top + f'<div class="head"><div><h1>{md(p["title"])}</h1><div class="deck">{md(p["deck"])}</div></div>{tile}</div>'
                    f'<div class="cuerpo">{"".join(bloque(b) for b in p["blocks"])}</div>{franja}'
                    f'<div class="oscuro" style="flex:none;height:54px"></div>' + pie)
        else:  # sistema
            pins = "".join(f'<span class="n pin" style="left:{x}%;top:{y}%">{i}</span>' for i, (x, y, _) in enumerate(p["pins"], 1))
            ley = "".join(f'<span><span class="n">{i}</span>{md(l)}</span>' for i, (_, _, l) in enumerate(p["pins"], 1))
            body = (top + f'<div class="head"><div><h1>{md(p["title"])}</h1><div class="deck">{md(p["deck"])}</div></div><img class="tile" src="{src(p["tile"])}"></div>'
                    f'<div class="shot"><div class="marco"><img src="{src(p["image"])}" style="max-height:{p.get("alto", 270)}px">{pins}</div></div>'
                    f'<div class="ley">{ley}</div><div class="pasos">{num(p["pasos"])}</div><div class="relleno"></div>{franja}'
                    f'<div class="oscuro"><h2>{md(p["prompt_title"])}</h2><pre>{code(p["prompt"])}</pre>'
                    f'<div class="ok"><b>Está bien hecho cuando</b> {md(p["ok"])}</div></div>' + pie)
        pages.append(f'<section class="page {t}">{body}</section>')

    doc = (f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{html.escape(spec["title"])}</title>'
           f'<style>{CSS % {"f": (ASSETS / "fonts").as_uri()}}</style></head><body>{"".join(pages)}</body></html>')
    tmp = out.with_suffix(".html")
    tmp.write_text(doc, encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        try:
            br = pw.chromium.launch()
        except Exception:
            br = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = br.new_page(viewport={"width": W, "height": H})
        pg.goto(tmp.as_uri(), wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        # desborde: un contenido que no cabe en su página fija
        malas = pg.evaluate("""() => [...document.querySelectorAll('.page')].map((s, i) => {
            const c = [...s.querySelectorAll('.cuerpo,.oscuro')].some(e => e.scrollHeight > e.clientHeight + 1);
            const pie = s.querySelector('.pie'), ok = s.querySelector('.ok'), tras = s.querySelector('.tras');
            const choca = ok && pie && ok.getBoundingClientRect().bottom > pie.getBoundingClientRect().top - 4;
            const fuera = tras && tras.getBoundingClientRect().bottom > s.getBoundingClientRect().bottom - 8;
            return (c || choca || fuera || s.scrollHeight > s.clientHeight + 1) ? i + 1 : 0; }).filter(Boolean)""")
        pg.pdf(path=str(out), print_background=True, prefer_css_page_size=True)
        br.close()
    tmp.unlink()
    verificar(out)
    if malas:
        raise SystemExit(f"ERROR: contenido desbordado en las páginas {malas}")
    print(f"OK ({len(pages)} páginas): {out}")


if __name__ == "__main__":
    main()
