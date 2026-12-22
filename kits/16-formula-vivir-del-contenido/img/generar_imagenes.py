# Genera la portada y las imágenes del regalo 16 (video Cont07: la fórmula de las notas amarillas).
# Uso: python3 generar_imagenes.py   (lee frame-cover.jpg, frame-escalera.jpg y GochiHand-Regular.ttf de esta carpeta)
import io, os
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image

HERE = Path(__file__).resolve().parent
KIT = HERE.parent
A = KIT.parent.parent / "skill/jhei-pdf-regalo/assets"
AM = "#FAFC36"  # amarillo de las notas del video

FONTS = f"""
@font-face{{font-family:GSF;src:url("file://{A}/fonts/google-sans-flex.woff2");font-weight:100 1000}}
@font-face{{font-family:ISI;src:url("file://{A}/fonts/instrument-serif-italic.woff2")}}
@font-face{{font-family:Hand;src:url("file://{HERE}/GochiHand-Regular.ttf")}}
*{{margin:0;padding:0;box-sizing:border-box}}
.note{{background:{AM};color:#111;font-family:Hand;display:flex;align-items:center;justify-content:center;
  text-align:center;line-height:1.02;border-bottom:3px solid #D9DB1F}}
"""


def page(css, body, w):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
body{{width:{w}px;background:#fff;font-family:GSF}} {css}</style></head><body><div id="c">{body}</div></body></html>"""


def shot(pw, html, out, w, scale, max_kb=195):
    br = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium") if os.path.exists("/opt/pw-browsers/chromium") else pw.chromium.launch()
    pg = br.new_page(viewport={"width": w, "height": 800}, device_scale_factor=scale)
    tmp = HERE / "_tmp.html"
    tmp.write_text(html, encoding="utf-8")
    pg.goto(tmp.as_uri(), wait_until="networkidle")
    pg.evaluate("document.fonts.ready")
    png = pg.locator("#c").screenshot()
    br.close()
    tmp.unlink()
    im = Image.open(io.BytesIO(png)).convert("RGB")
    for q in (84, 78, 72, 66, 60):
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() < max_kb * 1024:
            break
    Path(out).write_bytes(buf.getvalue())
    print(out, im.size, buf.tell() // 1024, "KB")


# ---------- Portada 1080x1440 ----------
def fila(notas, resultado, sub):
    n = "".join(f'<div class="note n" style="transform:rotate({r}deg)">{t}</div>'
                for t, r in zip(notas, (-3, 2, -2, 3)))
    return f'''<div class="row"><div class="ns">{n}</div><div class="eq">=</div>
<div class="res"><span>{sub}</span><b>{resultado}</b></div></div>'''


PORTADA_CSS = f"""
#c{{width:1080px;height:1440px;position:relative;overflow:hidden;background:#0C0908}}
.ph{{position:absolute;left:-108px;top:-196px;width:1296px}}
.top{{position:absolute;inset:0 0 auto 0;height:520px;background:linear-gradient(#0C0908 0,#0C0908 150px,rgba(12,9,8,.85) 290px,rgba(12,9,8,0) 420px)}}
.bot{{position:absolute;left:0;right:0;top:700px;bottom:0;background:linear-gradient(rgba(12,9,8,0) 0,#0C0908 150px)}}
.kick{{position:absolute;top:58px;left:0;right:0;text-align:center}}
.kick span{{display:inline-block;font-weight:800;font-size:25px;letter-spacing:.16em;color:#0C0908;background:{AM};padding:10px 22px}}
h1{{position:absolute;top:118px;left:0;right:0;text-align:center;color:#fff;font-weight:900;font-size:118px;letter-spacing:-.02em;line-height:1}}
h2{{position:absolute;top:232px;left:0;right:0;text-align:center;font-family:ISI;font-weight:400;color:{AM};font-size:88px;line-height:1}}
.lad{{position:absolute;left:44px;right:44px;top:842px}}
.row{{display:flex;align-items:center;margin-bottom:22px}}
.ns{{display:flex;gap:12px;width:620px}}
.n{{width:140px;height:128px;font-size:33px;flex:0 0 140px}}
.eq{{color:#fff;font-weight:900;font-size:54px;width:56px;text-align:center}}
.res{{flex:1;background:#fff;border-radius:16px;padding:14px 20px}}
.res span{{display:block;font-size:20px;color:#6B6B6B;font-weight:600}}
.res b{{display:block;font-size:40px;color:#0C0908;font-weight:900;letter-spacing:-.01em}}
.foot{{position:absolute;left:0;right:0;bottom:44px;text-align:center;color:#fff;font-size:30px;font-weight:700}}
.foot i{{font-family:ISI;font-style:normal;color:{AM};font-size:40px;font-weight:400}}
.foot em{{font-style:normal;color:#BDB5AE;font-weight:500;font-size:24px;display:block;margin-top:8px;letter-spacing:.06em}}
"""
PORTADA = f"""<img class="ph" src="file://{HERE}/frame-cover.jpg"><div class="top"></div><div class="bot"></div>
<div class="kick"><span>GUÍA GRATIS · 4 PASOS</span></div>
<h1>LA FÓRMULA</h1><h2>para vivir de tu contenido</h2>
<div class="lad">
{fila(["publica<br>a diario", "muestra<br>tu cara"], "Vistas", "Consigues")}
{fila(["publica<br>a diario", "muestra<br>tu cara", "enseña<br>algo"], "Seguidores", "Consigues")}
{fila(["publica<br>a diario", "muestra<br>tu cara", "enseña<br>algo", "cuenta tu<br>historia"], "Confianza", "Te ganas la")}
</div>
<div class="foot">Confianza = <i>clientes</i><em>PLAN DE 30 DÍAS · PROMPTS · CHECKLIST · @JHEITRUJILLOB</em></div>"""

# ---------- Imágenes interiores (668 px de ancho, se capturan a 2x = 1336 px) ----------
BASE = """#c{width:668px;padding:22px;background:#fff;color:#1C1410}
.cap{font-size:14px;color:#6B5E52;text-align:center;margin-top:12px}
.board{background:#2A2420;border-radius:18px;padding:22px}
.lbl{font-weight:800;font-size:12px;letter-spacing:.14em;color:#BDB5AE;text-transform:uppercase;margin-bottom:12px}
"""

SEMANA_CSS = BASE + """
.wk{display:grid;grid-template-columns:repeat(7,1fr);gap:10px}
.d{text-align:center;color:#fff;font-weight:800;font-size:13px;margin-bottom:8px}
.wk .note{height:112px;font-size:19px;padding:6px}
.wk .rec{font-size:16px}
.rec{background:#fff;color:#1C1410;border-bottom:3px solid #E4D9C8}
.legend{display:flex;gap:18px;justify-content:center;margin-top:14px;color:#E9E2DA;font-size:13px}
.legend i{display:inline-block;width:14px;height:14px;vertical-align:-2px;margin-right:6px}
"""
dias = ["LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB", "DOM"]
cel = ['<div class="note rec" style="transform:rotate(-2deg)">graba 7<br>videos y<br>publica<br>el 1</div>'] + [
    f'<div class="note" style="transform:rotate({r}deg)">publica<br>video {i}</div>' for i, r in zip(range(2, 8), (2, -2, 3, -1, 2, -3))]
SEMANA = f"""<div class="board"><div class="lbl">Publicar a diario no es grabar a diario</div>
<div class="wk">{"".join(f'<div><div class="d">{d}</div>{c}</div>' for d, c in zip(dias, cel))}</div>
<div class="legend"><span><i style="background:#fff"></i>día de grabación</span><span><i style="background:{AM}"></i>solo publicas (5 min)</span></div></div>
<div class="cap">Un día grabas en bloque. El resto de la semana solo subes lo que ya está listo.</div>"""

CARA_CSS = BASE + """
.wrap{display:flex;gap:22px;align-items:center}
.ph{flex:0 0 250px;height:444px;border-radius:26px;border:7px solid #1C1410;overflow:hidden;background:#000}
.ph img{width:100%;height:100%;object-fit:cover;object-position:50% 8%}
.tips{flex:1}
.t{display:flex;gap:14px;align-items:center;margin-bottom:14px}
.t .note{flex:0 0 46px;height:46px;font-size:26px}
.t b{display:block;font-size:17px;font-weight:800}
.t span{font-size:14px;color:#4A3F36;line-height:1.35}
"""
tips = [("1", "Luz de frente", "Ventana o lámpara delante de ti, nunca detrás."),
        ("2", "Fondo simple", "Una pared limpia. Que lo único que se mire seas tú."),
        ("3", "Celular a la altura de los ojos", "Ni desde abajo ni desde arriba."),
        ("4", "Mira al lente", "No a la pantalla: así sientes que le hablas a una persona."),
        ("5", "Primera frase en 3 segundos", "Arranca directo, sin \"hola, ¿cómo están?\".")]
CARA = f"""<div class="wrap"><div class="ph"><img src="file://{HERE}/_cara.jpg"></div><div class="tips">
{"".join(f'<div class="t"><div class="note">{n}</div><div><b>{a}</b><span>{b}</span></div></div>' for n, a, b in tips)}
</div></div><div class="cap">En este video: fondo simple, buena luz y mirada directa al lente. No necesitas más.</div>"""

GANCHO_CSS = BASE + """
.cmp{display:flex;gap:18px}.cmp>div{flex:1;text-align:center}
.tag{display:inline-block;font-weight:800;font-size:13px;letter-spacing:.08em;padding:6px 14px;border-radius:99px;margin-bottom:10px}
.no{background:#FFE3DF;color:#B42318}.si{background:#1C1410;color:""" + AM + """}
.ph{position:relative;height:500px;border-radius:24px;border:6px solid #1C1410;overflow:hidden;background:#000}
.ph img{width:100%;height:100%;object-fit:cover;object-position:50% 10%}
.tx{position:absolute;left:14px;right:14px;top:34px;font-weight:900;font-size:25px;line-height:1.12;padding:10px 12px}
.w{background:#fff;color:#111}
.gray{color:#fff;font-weight:600;font-size:21px;background:#000}
.sub{position:absolute;left:0;right:0;bottom:120px;text-align:center;font-weight:800;color:#fff;font-size:22px}
.c2{font-size:14px;color:#4A3F36;margin-top:10px;line-height:1.35}
"""
GANCHO = f"""<div class="cmp">
<div><span class="tag no">EVITA</span><div class="ph"><img src="file://{HERE}/_cara.jpg" style="filter:grayscale(1)">
<div class="tx gray">Hola a todos, hoy les quiero hablar un poquito de marketing...</div></div>
<div class="c2">Saludo largo, tema general. Nadie sabe qué va a aprender: desliza.</div></div>
<div><span class="tag si">ASÍ SÍ</span><div class="ph"><img src="file://{HERE}/_cara.jpg">
<div class="tx w">3 errores que hacen que nadie vea tus videos</div><div class="sub">El primero: ...</div></div>
<div class="c2">Promesa concreta en la primera frase. Se queda para saber cuáles son.</div></div>
</div>"""

HIST_CSS = BASE + """
.tl{display:flex;align-items:stretch;gap:8px}
.st{flex:1;display:flex;flex-direction:column;align-items:center}
.st .note{width:100%;height:178px;font-size:19px;padding:10px 8px;flex-direction:column}
.st .note small{display:block;font-family:GSF;font-weight:800;font-size:11px;letter-spacing:.12em;margin-bottom:8px;color:#5C5D00}
.ar{color:#fff;font-weight:900;font-size:26px;align-self:center}
"""
pasos = [("1 · ANTES", "Trabajaba como programador y fotógrafo", -2),
         ("2 · QUIEBRE", "Dejé el mundo corporativo para emprender", 2),
         ("3 · DESPUÉS", "Hoy ayudo a empresarios a crecer en redes", -2),
         ("4 · LECCIÓN", "Lo que ya sabes hacer puede ser tu contenido", 3)]
HIST = f"""<div class="board"><div class="lbl">Estructura de una historia · ejemplo con la mía</div><div class="tl">
{'<div class="ar">→</div>'.join(f'<div class="st"><div class="note" style="transform:rotate({r}deg)"><small>{a}</small>{b}</div></div>' for a, b, r in pasos)}
</div></div><div class="cap">Antes → quiebre → después → lección. Cabe en un video de 40 segundos.</div>"""

MEZ_CSS = BASE + """
.wk{display:grid;grid-template-columns:repeat(7,1fr);gap:10px}
.d{text-align:center;color:#fff;font-weight:800;font-size:13px;margin-bottom:8px}
.wk .note{height:110px;font-size:18px;padding:6px}
.o{background:#FFB27A;border-bottom-color:#E08A4C}
.b{background:#fff;border-bottom-color:#E4D9C8}
.p{background:#1C1410;color:#FAFC36;border-bottom-color:#000}
.legend{display:flex;flex-wrap:wrap;gap:8px 16px;justify-content:center;margin-top:14px;color:#E9E2DA;font-size:13px}
.legend i{display:inline-block;width:14px;height:14px;vertical-align:-2px;margin-right:6px}
"""
mezcla = [("", "enseña<br>algo"), ("o", "cuenta tu<br>historia"), ("", "enseña<br>algo"), ("b", "detrás de<br>cámaras"),
          ("", "enseña<br>algo"), ("o", "historia de<br>un cliente"), ("p", "invita a<br>comprar")]
MEZ = f"""<div class="board"><div class="lbl">Una semana con la fórmula completa</div><div class="wk">
{"".join(f'<div><div class="d">{d}</div><div class="note {c}" style="transform:rotate({r}deg)">{t}</div></div>' for d, (c, t), r in zip(dias, mezcla, (-2, 2, -1, 3, -2, 2, -3)))}
</div><div class="legend"><span><i style="background:{AM}"></i>3 enseñar → seguidores</span><span><i style="background:#FFB27A"></i>2 historias → confianza</span>
<span><i style="background:#fff"></i>1 detrás de cámaras</span><span><i style="background:#1C1410;outline:1px solid #888"></i>1 invitación</span></div></div>
<div class="cap">Siempre con tu cara y todos los días. Solo cambia lo que cuentas.</div>"""

ESC_CSS = BASE + """#c{padding:0} img{display:block;width:668px}"""

if __name__ == "__main__":
    # Recorte del video: la escalera de notas completa (frame del segundo 20,6)
    im = Image.open(HERE / "frame-escalera.jpg").crop((0, 380, 1080, 1720))
    im.save(HERE / "_esc.jpg", quality=90)
    Image.open(HERE / "frame-cover.jpg").crop((250, 130, 830, 860)).save(HERE / "_cara.jpg", quality=92)
    with sync_playwright() as pw:
        shot(pw, page(PORTADA_CSS, PORTADA, 1080), KIT / "portada-pdf.jpg", 1080, 1)
        shot(pw, page(ESC_CSS, f'<img src="file://{HERE}/_esc.jpg">', 668), HERE / "escalera-video.jpg", 668, 1.2)
        shot(pw, page(SEMANA_CSS, SEMANA, 668), HERE / "semana-grabacion.jpg", 668, 2)
        shot(pw, page(CARA_CSS, CARA, 668), HERE / "muestra-tu-cara.jpg", 668, 2)
        shot(pw, page(GANCHO_CSS, GANCHO, 668), HERE / "ganchos-evita-asi-si.jpg", 668, 2)
        shot(pw, page(HIST_CSS, HIST, 668), HERE / "estructura-historia.jpg", 668, 2)
        shot(pw, page(MEZ_CSS, MEZ, 668), HERE / "mezcla-semanal.jpg", 668, 2)
    os.remove(HERE / "_esc.jpg")
    os.remove(HERE / "_cara.jpg")
