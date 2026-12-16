#!/usr/bin/env python3
"""Genera un PDF regalo con el tema "Portada" (negro + naranja con brillo), usando la skill jhei-pdf-regalo.

Uso: python3 tema/build_portada.py <spec.json> <salida.pdf> [--preview]

Además de lo que trae la skill, el spec acepta:
  página  {"type": "image", "src": "portada.jpg"}           imagen a todo el ancho (clicable al link)
  bloque  {"type": "badges", "items": [...], "solid": 0}     insignias en fila
  bloque  {"type": "grid", "items": [["Término", "texto"]]}  tarjetas en 2 columnas (glosario)
  bloque  {"type": "faq", "items": [["Pregunta", "Respuesta"]]}
  bloque  {"type": "flow", "items": [["Título", "texto"]]}   flujo horizontal con flechas
  En los prompts, "path" cambia el texto de la barra de la ventana.
"""
import html, importlib.util, os, shutil, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_skill():
    env = os.environ.get("JHEI_PDF_SKILL")
    if env:
        return Path(env)
    for p in (Path.home() / ".claude" / "plugins").rglob("skills/jhei-pdf-regalo/scripts/build_pdf.py"):
        return p.parent.parent
    raise SystemExit("No encontré la skill jhei-pdf-regalo. Define JHEI_PDF_SKILL.")


def patch(mod):
    md, esc = mod.md, html.escape
    base_block = mod.block

    def kplate(text):
        if not text:
            return ""
        parts = [md(s.strip()) for s in text.split("·")]
        return f'<div class="kwrap"><div class="kplate">{"<span class=sep>·</span>".join(parts)}</div></div>'

    def block(b, ctx):
        t = b["type"]
        if t == "prompt":
            path = b.get("path") or f'Claude Code &gt; <b>{esc(b.get("label", ""))}</b>'
            return (f'<div class="card term"><div class="head"><span class="dots"><i></i><i></i><i></i></span>'
                    f'<span class="path">{path}</span><span class="chip">{esc(b.get("chip", "Prompt"))}</span></div>'
                    f'<pre>{mod.pre_block(b["code"])}</pre></div>')
        if t == "table":
            cols = b.get("cols", ["Dice", "En", "Escena"])
            th = "".join(f"<div>{esc(c)}</div>" for c in cols)
            rows = "".join(f'<div class="row"><div class="say">{esc(r[0])}</div><div class="at">{esc(r[1])}</div>'
                           f'<div class="what">{md(r[2])}</div></div>' for r in b["rows"])
            return f'<div class="table"><div class="row th">{th}</div>{rows}</div>'
        if t == "badges":
            solid = b.get("solid", -1)
            return '<div class="badges">' + "".join(
                f'<span class="badge{" solid" if i == solid else ""}">{md(x)}</span>' for i, x in enumerate(b["items"])) + "</div>"
        if t == "grid":
            return '<div class="grid">' + "".join(
                f'<div class="gcell"><div class="gt">{md(k)}</div><div class="gd">{md(v)}</div></div>' for k, v in b["items"]) + "</div>"
        if t == "faq":
            return '<div class="faq">' + "".join(
                f'<div class="fq"><div class="q">{md(q)}</div><div class="a">{md(a)}</div></div>' for q, a in b["items"]) + "</div>"
        if t == "flow":
            cells = [f'<div class="fstep"><div class="fn">{i:02d}</div><div class="ft">{md(k)}</div><div class="fd">{md(v)}</div></div>'
                     for i, (k, v) in enumerate(b["items"], 1)]
            return '<div class="flow">' + '<div class="farrow">→</div>'.join(cells) + "</div>"
        return base_block(b, ctx)

    def content(p, ctx):
        if p["type"] == "image":
            href = esc(ctx.get("link") or "#")
            return f'<section class="page img"><a href="{href}"><img src="{mod.data_uri(p["src"])}"></a></section>'
        lede = f'<p class="lede">{md(p["lede"])}</p>' if p.get("lede") else ""
        return f'''<section class="page pf">
  {kplate(p.get("kicker"))}
  <h1 class="title">{md(p["title"])}</h1>
  {lede}
  {"".join(block(b, ctx) for b in p.get("blocks", []))}
</section>'''

    mod.block, mod.content = block, content


def main():
    skill = find_skill()
    spec = importlib.util.spec_from_file_location("build_pdf", skill / "scripts" / "build_pdf.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    patch(mod)
    with tempfile.TemporaryDirectory() as tmp:
        assets = Path(tmp) / "assets"
        shutil.copytree(skill / "assets", assets)
        css = assets / "jhei.css"
        css.write_text(css.read_text(encoding="utf-8") + "\n" + (HERE / "tema-portada.css").read_text(encoding="utf-8")
                       + "\n" + (HERE / "compat-pdf.css").read_text(encoding="utf-8"), encoding="utf-8")
        mod.ASSETS = assets
        mod.main()


if __name__ == "__main__":
    main()
