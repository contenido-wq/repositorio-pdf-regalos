#!/usr/bin/env python3
"""Spec JSON -> PDF regalo de Jhei Trujillo (720 px de ancho, alto según contenido).

Uso: python3 build_pdf.py spec.json salida.pdf [--tema=portada|negro|claro] [--preview]
  --tema     portada (por defecto): negro con brillo naranja, títulos en mayúscula, prompts en ventana.
             negro: plantilla original con tarjetas papel.  claro: fondo crema.
             También se puede poner "tema" en el spec.
  --preview  deja un PNG por página junto al PDF para revisarlo a ojo.

Marcado en cualquier texto: ==palabra== (serif cursiva naranja), **negrita**.

Compatibilidad: todos los temas cargan assets/compat-pdf.css al final (sin sombras con blur ni
degradados transparentes, que el visor de Apple dibuja como rectángulos). Al terminar, el script
revisa el PDF y falla si encuentra capas con máscara o imágenes de más de 200 KB.
"""
import base64, html, io, json, re, sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
ASSETS = SKILL / "assets"
PAGE_H = 1280
MAX_H = 1500
MAX_IMG = 200 * 1024
TEMAS = {"portada": ("tema-portada.css", (12, 9, 8)), "negro": (None, (10, 10, 10)), "claro": ("tema-claro.css", (250, 247, 242)),
         "azul": ("tema-azul.css", (1, 22, 44)),
         "terracota": ("tema-terracota.css", (18, 11, 10))}
FONDOS_CLAROS = ("beige", "celeste", "beige-celeste")  # fondos claros por página (temas con estructura de portada)
PF = ("portada", "azul", "terracota")  # temas con estructura de portada (esquinas, ventana de Claude Code, placas)
TEMA = "portada"


def md(s):
    s = html.escape(s or "", quote=False)
    s = re.sub(r"==(.+?)==", r'<span class="em">\1</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return s


def asset_path(path):
    p = Path(path)
    if not p.is_absolute():
        p = (SPEC_DIR / p) if (SPEC_DIR / p).exists() else ASSETS / p
    return p


def img_uri(im, quality=80):
    """Imagen PIL -> data URI JPEG, bajando calidad hasta quedar por debajo de 200 KB."""
    for q in range(quality, 40, -6):
        buf = io.BytesIO()
        im.convert("RGB").save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() <= MAX_IMG:
            break
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def data_uri(path):
    from PIL import Image
    p = asset_path(path)
    if p.stat().st_size <= MAX_IMG and p.suffix.lower() in (".jpg", ".jpeg"):
        return "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode()
    im = Image.open(p)
    if im.width > 1440:
        im = im.resize((1440, round(im.height * 1440 / im.width)), Image.LANCZOS)
    return img_uri(im)


def gray_uri(path):
    """Foto en gris para el 'antes' del hero (sin filter CSS, que se rasteriza mal)."""
    from PIL import Image, ImageEnhance
    im = Image.open(asset_path(path)).convert("L").convert("RGB")
    im = ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(.88)).enhance(.75 if TEMA != "claro" else .95)
    im.thumbnail((600, 900))
    return img_uri(im)


def fade_uri(path, bg):
    """Foto de la hoja final recortada a 720x520 (foco 50% 12%) con el desvanecido pintado dentro."""
    from PIL import Image
    im = Image.open(asset_path(path)).convert("RGB")
    W, H = 1440, 1040
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, round((im.height - H) * .12)
    im = im.crop((x, y, x + W, y + H))
    mask = Image.new("L", (1, H))
    for j in range(H):
        t = j / H
        a = 0 if t < .45 else (.78 * (t - .45) / .33 if t < .78 else .78 + .22 * (t - .78) / .22)
        mask.putpixel((0, j), round(255 * a))
    im = Image.composite(Image.new("RGB", (W, H), bg), im, mask.resize((W, H)))
    return img_uri(im)


def button(text, ctx, cls="pill orange"):
    href = ctx.get("link")
    tag = f'<a class="{cls}" href="{html.escape(href)}">{md(text)}</a>' if href else f'<span class="{cls}">{md(text)}</span>'
    return f'<div class="btn-row">{tag}</div>'


def bracket(s):
    return re.sub(r"\[([^\]]+)\]", r'<span class="ph">[\1]</span>', md(s))


def kicker(text, dot=False, accent=False):
    if not text:
        return ""
    if TEMA in PF:
        parts = [md(s.strip()) for s in text.split("·")]
        return f'<div class="kwrap"><div class="kplate">{"<span class=sep>·</span>".join(parts)}</div></div>'
    cls = "kicker" + (" dot" if dot else "") + (" accent" if accent else "")
    return f'<div class="{cls}">{md(text)}</div>'


def pre_block(code):
    out = []
    for line in code.split("\n"):
        esc = html.escape(line, quote=False)
        esc = re.sub(r"\[([^\]]+)\]", r'<span class="ph">[\1]</span>', esc)
        cls = "ln hang" if line.startswith("- ") else "ln"
        out.append(f'<span class="{cls}">{esc or "&nbsp;"}</span>')
    return "".join(out)


def block(b, ctx):
    t = b["type"]
    if t == "img":
        # Imagen dentro de una página: captura, paso a paso o ejemplo antes/después.
        cap = f'<figcaption>{md(b["caption"])}</figcaption>' if b.get("caption") else ""
        w = f' style="width:{int(b["width"])}%"' if b.get("width") else ""
        return f'<figure class="fig"{w}><img src="{data_uri(b["src"])}">{cap}</figure>'
    if t == "lede":
        return f'<p class="lede">{md(b["text"])}</p>'
    if t == "checklist":
        return '<ul class="checklist">' + "".join(f"<li><span>{md(i)}</span></li>" for i in b["items"]) + "</ul>"
    if t == "numbered":
        return '<ol class="numbered">' + "".join(
            f'<li><span class="n">{n}</span><span>{md(i)}</span></li>' for n, i in enumerate(b["items"], 1)) + "</ol>"
    if t == "prompt":
        if TEMA in PF:
            path = b.get("path") or f'Claude Code &gt; <b>{html.escape(b.get("label", ""))}</b>'
            return (f'<div class="card term"><div class="head"><span class="dots"><i></i><i></i><i></i></span>'
                    f'<span class="path">{path}</span><span class="chip">{html.escape(b.get("chip", "Prompt"))}</span></div>'
                    f'<pre>{pre_block(b["code"])}</pre></div>')
        chip_cls = "chip orange" if b.get("accent") else "chip"
        return (f'<div class="card paper"><div class="head"><span class="{chip_cls}">{html.escape(b.get("chip", "Prompt"))}</span>'
                f'<span class="file">{html.escape(b.get("label", ""))}</span></div><pre>{pre_block(b["code"])}</pre></div>')
    if t == "done":
        return f'<div class="note paper"><div class="lbl">{html.escape(b.get("label", "Listo cuando"))}</div><div>{md(b["text"])}</div></div>'
    if t == "tip":
        return f'<div class="note dark"><div class="lbl">{html.escape(b.get("label", "Si te atascas"))}</div><div>{md(b["text"])}</div></div>'
    if t == "table":
        cols = b.get("cols", ["Dice", "En", "Escena"])
        q = ("", "") if TEMA in PF else ("“", "”")
        rows = "".join(f'<div class="row"><div class="say">{q[0]}{html.escape(r[0])}{q[1]}</div><div class="at">{html.escape(r[1])}</div>'
                       f'<div class="what">{md(r[2])}</div></div>' for r in b["rows"])
        th = "".join(f"<div>{html.escape(c)}</div>" for c in cols)
        return f'<div class="table"><div class="row th">{th}</div>{rows}</div>'
    if t == "snips":
        return '<div class="snips">' + "".join(f'<div class="snip">{md(i)}</div>' for i in b["items"]) + "</div>"
    if t == "cta":
        btn = button(b["button"], ctx) if b.get("button") else ""
        return f'<div class="cta"><div class="t">{md(b["title"])}</div><div class="p">{md(b.get("text", ""))}</div>{btn}</div>'
    if t == "commands":
        rows = "".join(f'<div class="cmd"><div class="k">{html.escape(c)}</div><div class="d">{bracket(d)}</div></div>'
                       for c, d in b["items"])
        return (f'<div class="cmds"><div class="cmds-head"><span>{md(b["title"])}</span>'
                f'<span class="count">{len(b["items"])} comandos</span></div>{rows}</div>')
    if t == "badges":
        solid = b.get("solid", -1)
        return '<div class="badges">' + "".join(
            f'<span class="badge{" solid" if i == solid else ""}">{md(x)}</span>' for i, x in enumerate(b["items"])) + "</div>"
    if t == "grid":
        return '<div class="grid">' + "".join(
            f'<div class="gcell"><div class="gt">{md(k)}</div><div class="gd">{md(v)}</div></div>' for k, v in b["items"]) + "</div>"
    if t == "faq":
        return '<div class="faq">' + "".join(
            f'<div class="fq"><div class="q">{md(qq)}</div><div class="a">{md(a)}</div></div>' for qq, a in b["items"]) + "</div>"
    if t == "flow":
        cells = [f'<div class="fstep"><div class="fn">{i:02d}</div><div class="ft">{md(k)}</div><div class="fd">{md(v)}</div></div>'
                 for i, (k, v) in enumerate(b["items"], 1)]
        return '<div class="flow">' + '<div class="farrow">→</div>'.join(cells) + "</div>"
    if t == "footer":
        a = ctx["author"]
        credit = f'<div class="credit">{md(b["credit"])}</div>' if b.get("credit") else ""
        return (f'<div class="footer"><div class="who">'
                f'<img class="avatar sm" src="{ctx["photo"]}">Hecho por {html.escape(a["name"])} · {html.escape(a["handle"])}</div>'
                f'{button(b.get("button", "Sigue a " + a["handle"]), ctx, "follow")}{credit}</div>')
    raise SystemExit(f"Bloque desconocido: {t}")


def cover(p, ctx):
    a, h = ctx["author"], p.get("hero")
    hero = ""
    if h:
        side = "".join(f"<span>{md(s)}</span>" if i else md(s) for i, s in enumerate(h.get("side", [])))
        over = f'<div class="over">{md(h["over"])}</div>' if h.get("over") else ""
        hero = f'''<div class="hero">
  <div class="tag">{md(h.get("tag", ""))}</div>
  <div class="pre">{md(h.get("pre", ""))}</div>
  <div class="big">{md(h.get("big", ""))}</div>
  <div class="it">{md(h.get("italic", ""))}</div>
  <div class="stage">
    <div class="side" style="position:absolute;left:0;top:0">{side}</div>
    <div class="shot before"><img src="{ctx["photo_gray"]}"><div class="label">{md(h.get("before", "Antes"))}</div></div>
    <div class="arrow"><span>{md(h.get("arrow", ""))}</span></div>
    <div class="shot after"><img src="{ctx["photo"]}">{over}<div class="label">{md(h.get("after", "Después"))}</div></div>
  </div>
  {button(h["button"], ctx, "pill") if h.get("button") else ""}
</div>'''
    return f'''<section class="page glow{" pf" if TEMA in PF else ""}">
  {kicker(p.get("kicker"), dot=True)}
  <div class="cover-title">{md(p["title"])}<span class="line2">{md(p["title_italic"])}</span></div>
  <p class="cover-sub">{md(p.get("subtitle", ""))}</p>
  <div class="author"><img class="avatar" src="{ctx["photo"]}"><div>
    <div class="name">{html.escape(a["name"])}</div><div class="meta">{md(a.get("bio", a["handle"]))}</div></div></div>
  {hero}
  {"".join(block(b, ctx) for b in p.get("blocks", []))}
</section>'''


def image_page(p, ctx):
    """Imagen a todo el ancho (por ejemplo, una portada diseñada aparte), clicable al link."""
    href = html.escape(p.get("link") or ctx.get("link") or "#")
    return f'<section class="page img"><a href="{href}"><img src="{data_uri(p["src"])}"></a></section>'


def content(p, ctx):
    lede = f'<p class="lede">{md(p["lede"])}</p>' if p.get("lede") else ""
    dense = " dense" if p.get("dense") else ""
    pf = " pf" if TEMA in PF else ""
    # Fondo de la página: "fondo" en la página, o el ciclo "fondos" del spec (ej. ["beige", "celeste"]).
    fondo = p.get("fondo")
    ciclo = ctx.get("fondos_ciclo")
    if ciclo and not fondo:
        i = ctx.setdefault("_i", 0)
        fondo, ctx["_i"] = ciclo[i % len(ciclo)], i + 1
    fcls = f" f-{fondo}" + (" f-claro" if fondo in FONDOS_CLAROS else "") if fondo and fondo != "oscuro" else ""
    return f'''<section class="page{dense}{pf}{fcls}">
  {kicker(p.get("kicker"), dot=p.get("dot", False), accent=p.get("dot", False))}
  <h1 class="title">{md(p["title"])}</h1>
  {lede}
  {"".join(block(b, ctx) for b in p.get("blocks", []))}
</section>'''


def final(p, ctx):
    """Última hoja: una sola acción. Foto grande, oferta, un botón gigante y toda la hoja clicable.
    "link" en la página (por ejemplo, un link de pago) reemplaza el link general del spec.
    "photo" en la página usa otra foto (horizontal, la cara en la mitad de arriba) solo para esta hoja.
    "image" muestra una imagen completa arriba, sin recortar ni desvanecer (por ejemplo, la portada del producto)."""
    href = html.escape(p.get("link") or ctx.get("link") or "#")
    bullets = "".join(f'<div class="fb"><span class="ck">✓</span><span>{md(b)}</span></div>' for b in p.get("bullets", []))
    kick = f'<div class="fbadge{{}}">{md(p["kicker"])}</div>' if p.get("kicker") else ""
    if p.get("image"):
        top = f'<div class="fphoto full"><img src="{data_uri(p["image"])}"></div>'
        badge_in = kick.format(" inline")
    else:
        foto = fade_uri(p["photo"], ctx["bg"]) if p.get("photo") else ctx["photo_fade"]
        top = f'<div class="fphoto"><img src="{foto}">{kick.format("")}</div>'
        badge_in = ""
    price = (f'<div class="fprice"><span class="amt">{md(p["price"])}</span>'
             f'<span class="pn">{md(p.get("price_note", ""))}</span></div>') if p.get("price") else ""
    venta = f" f-{p['fondo']}" if p.get("fondo") else ""
    return f'''<section class="page final{venta}">
  <a class="whole" href="{href}" aria-label="{html.escape(p["button"])}"></a>
  {top}
  <div class="fbody">{badge_in}
    <div class="ftitle">{md(p["title"])}<span class="it">{md(p.get("title_italic", ""))}</span></div>
    <p class="ftext">{md(p.get("text", ""))}</p>
    <div class="fbullets">{bullets}</div>
    {price}
    <div class="btn-row"><a class="bigbtn" href="{href}">{md(p["button"])}</a></div>
    <p class="fnote">{md(p.get("note", ""))}</p>
  </div>
</section>'''


def verificar(pdf_path):
    """Falla si el PDF tiene capas con máscara (rectángulos en iPhone/Mac) o imágenes de más de 200 KB."""
    raw = Path(pdf_path).read_bytes()
    smask = raw.count(b"/SMask")
    heavy = [int(m) for m in re.findall(rb"/Subtype\s*/Image.*?/Length\s+(\d+)", raw, re.S) if int(m) > MAX_IMG]
    print(f"Verificación: capas con máscara={smask} · imágenes de más de 200 KB={len(heavy)}")
    if smask or heavy:
        raise SystemExit("ERROR: el PDF no es compatible (iPhone/Mac dibujan rectángulos) o trae imágenes pesadas. "
                         "Quita sombras con blur, degradados transparentes y filtros, y comprime las imágenes.")


def main():
    global SPEC_DIR, TEMA
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        raise SystemExit(__doc__)
    spec_path, out = Path(args[0]), Path(args[1]).resolve()
    SPEC_DIR = spec_path.resolve().parent
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    flag = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--tema=")), None)
    TEMA = flag or spec.get("tema", "portada")
    if TEMA not in TEMAS:
        raise SystemExit(f"Tema desconocido: {TEMA}. Usa: {', '.join(TEMAS)}")
    tema_css, bg = TEMAS[TEMA]
    author = {"name": "Jhei Trujillo", "handle": "@jheitrujillob",
              "bio": "@jheitrujillob · Estratega digital · +2.000 clientes · Creador de AIVI"}
    author.update(spec.get("author", {}))
    photo = spec.get("photo", "jhei.jpg")
    ctx = {"author": author, "photo": data_uri(photo), "photo_gray": gray_uri(photo),
           "photo_fade": fade_uri(photo, bg), "link": spec.get("link"), "fondos_ciclo": spec.get("fondos"), "bg": bg}
    render = {"cover": cover, "final": final, "image": image_page}
    pages = "".join(render.get(p["type"], content)(p, ctx) for p in spec["pages"])
    base = {"azul": "jhei-azul.css", "terracota": "jhei-terracota.css"}.get(TEMA, "jhei.css")
    css = f'<link rel="stylesheet" href="{base}">'
    if tema_css:
        css += f'<link rel="stylesheet" href="{tema_css}">'
    if TEMA in PF:
        css += '<link rel="stylesheet" href="fondos-claros.css">'
        if TEMA == "portada":
            css += '<link rel="stylesheet" href="fondos-claros-portada.css">'
    if TEMA == "terracota":
        css += '<link rel="stylesheet" href="fondos-claros-terracota.css">'
        css += '<link rel="stylesheet" href="tema-terracota-extra.css">'
    css += '<link rel="stylesheet" href="compat-pdf.css">'
    doc = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{html.escape(spec["title"])}</title>
<base href="{ASSETS.as_uri()}/">{css}</head><body>{pages}</body></html>'''
    html_path = out.with_suffix(".html")
    html_path.write_text(doc, encoding="utf-8")

    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        try:
            br = pw.chromium.launch()
        except Exception:
            br = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = br.new_page(viewport={"width": 720, "height": PAGE_H})
        pg.goto(html_path.as_uri(), wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        # Cada página mide exactamente lo que su contenido: cero espacios muertos.
        heights = pg.evaluate("""() => {
            const pages = [...document.querySelectorAll('.page')];
            const hs = pages.map(el => Math.ceil(el.getBoundingClientRect().height));
            const css = hs.map((h, i) => `@page p${i} { size: 720px ${h}px; margin: 0 }
                .page:nth-of-type(${i+1}) { page: p${i}; }`).join('\\n');
            const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
            return hs; }""")
        for n, h in enumerate(heights, 1):
            if h > MAX_H:
                print(f"ADVERTENCIA: la página {n} mide {h}px (máx. recomendado {MAX_H}). Pártela en dos.")
        pg.pdf(path=str(out), print_background=True, prefer_css_page_size=True)
        if "--preview" in sys.argv:
            n = pg.evaluate("document.querySelectorAll('.page').length")
            for i in range(n):
                el = pg.locator(".page").nth(i)
                el.screenshot(path=str(out.with_name(f"{out.stem}_p{i+1:02d}.png")))
        br.close()
    html_path.unlink()
    verificar(out)
    print(f"OK ({TEMA}): {out}")


if __name__ == "__main__":
    main()
