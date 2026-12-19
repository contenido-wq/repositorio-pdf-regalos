# Genera las imágenes del regalo 15 (mockups y recortes del video Cont03). Uso: python3 generar_imagenes.py <carpeta_salida>
import os, sys
from playwright.sync_api import sync_playwright
from PIL import Image
A="/home/user/repositorio-pdf-regalos/skill/jhei-pdf-regalo/assets"
F="/tmp/claude-0/s/499596886944/scratchpad/c03"
OUT=sys.argv[1]
os.makedirs(OUT,exist_ok=True)
HEAD=f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:GSF;src:url("file://{A}/fonts/google-sans-flex.woff2");font-weight:100 1000}}
@font-face{{font-family:GSC;src:url("file://{A}/fonts/google-sans-code.woff2");font-weight:300 800}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#fff;font-family:GSF;color:#0B1F3A;width:668px}}
#c{{width:668px;padding:22px;background:#FFFFFF}}
.term{{background:#0D1626;border-radius:14px;overflow:hidden;border:1px solid #1E2C44}}
.bar{{display:flex;align-items:center;gap:7px;padding:11px 14px;background:#16223A;border-bottom:1px solid #22324F}}
.bar i{{width:11px;height:11px;border-radius:50%;display:block}}
.bar i:nth-child(1){{background:#FF5F57}}.bar i:nth-child(2){{background:#FEBC2E}}.bar i:nth-child(3){{background:#28C840}}
.bar span{{margin-left:10px;font-family:GSC;font-size:12.5px;color:#8FA3BF}}
pre{{font-family:GSC;font-size:13.5px;line-height:1.65;color:#E6EEF8;padding:16px 18px;white-space:pre-wrap}}
.p{{color:#5FE3F5}} .ok{{color:#3DDC84}} .m{{color:#7F93AE}} .hl{{background:#FFE08A;color:#0B1F3A;border-radius:4px;padding:0 4px}}
.tag{{display:inline-block;font-weight:800;font-size:13px;letter-spacing:.06em;text-transform:uppercase;border-radius:99px;padding:6px 12px}}
.no{{background:#FFE3DF;color:#B42318}} .si{{background:#DDF6E8;color:#0F7A3D}}
.step{{display:flex;gap:10px;align-items:center;margin:14px 2px 0;font-size:14px;color:#2A3A50}}
.num{{flex:0 0 26px;height:26px;border-radius:50%;background:#0B1F3A;color:#fff;font-weight:800;font-size:13px;display:flex;align-items:center;justify-content:center}}
.cmp{{display:flex;gap:16px}} .cmp>div{{flex:1;text-align:center}}
.ph{{border-radius:22px;overflow:hidden;border:6px solid #0B1F3A;background:#000;aspect-ratio:9/16;position:relative}}
.ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.cap{{margin-top:10px;font-size:14px;line-height:1.35;color:#2A3A50}}
.mark{{position:absolute;top:10px;left:10px}}
</style></head><body><div id="c">"""
END="</div></body></html>"
P={}
P["paso1-instala"]="""
<div class="term"><div class="bar"><i></i><i></i><i></i><span>Terminal — Mac</span></div>
<pre><span class="m"># 1. Pega esta línea y presiona Enter</span>
<span class="p">$</span> curl -fsSL https://claude.ai/install.sh | bash
<span class="m"># espera a que termine (1 o 2 minutos)</span>

<span class="m"># 2. Comprueba que quedó listo</span>
<span class="p">$</span> claude --version
<span class="ok">→ si te muestra un número de versión, ya está</span></pre></div>
<div class="step"><div class="num">W</div><div>En <b>Windows</b> abre <b>PowerShell</b> y pega: <span style="font-family:GSC;background:#EEF3F9;border-radius:6px;padding:2px 6px">irm https://claude.ai/install.ps1 | iex</span></div></div>
"""
P["paso2-carpeta"]="""
<div style="display:flex;gap:16px;align-items:stretch">
<div style="flex:1;border:1px solid #D9E3EE;border-radius:14px;overflow:hidden">
 <div style="background:#F1F5F9;padding:10px 14px;font-weight:700;font-size:13px;color:#5A6A7E;border-bottom:1px solid #D9E3EE">Documentos › <b style="color:#0B1F3A">Mis videos</b></div>
 <div style="padding:14px;display:grid;grid-template-columns:1fr 1fr;gap:14px;text-align:center;font-size:13px">
  <div><div style="font-size:46px;line-height:1">📁</div><b>recursos</b><div style="color:#5A6A7E;font-size:11.5px">capturas y grabaciones</div></div>
  <div><div style="font-size:46px;line-height:1">🎬</div><b>video-bruto.mp4</b><div style="color:#5A6A7E;font-size:11.5px">tu grabación vertical</div></div>
 </div></div>
<div class="term" style="flex:1.15"><div class="bar"><i></i><i></i><i></i><span>Terminal</span></div>
<pre><span class="m"># entra a tu carpeta</span>
<span class="p">$</span> cd Documentos/"Mis videos"

<span class="m"># abre Claude Code ahí</span>
<span class="p">$</span> claude
<span class="m"># se abre Claude Code dentro de esta carpeta</span></pre></div></div>
<div class="step"><div class="num">i</div><div>La primera vez te pide <b>iniciar sesión</b> con tu cuenta de Claude (plan Pro o Max).</div></div>
"""
P["paso3-pega"]="""
<div class="term"><div class="bar"><i></i><i></i><i></i><span>Claude Code · Mis videos</span></div>
<pre><span class="p">&gt;</span> Vas a editar este video vertical para Reels y TikTok: <span class="hl">video-bruto.mp4</span>
  El tema del video es: <span class="hl">cómo conseguir clientes por Instagram</span>
  Sigue estas 5 reglas sin excepción:
  1. TÍTULOS ESTILO TIKTOK ...
  <span class="m">[pegaste el prompt completo]</span>

<span class="ok">●</span> Voy a transcribir el video, buscar los silencios y armar
  la lista de cortes, textos y recursos. Te la muestro antes
  de exportar.</pre></div>
<div class="step"><div class="num">✓</div><div>Cambia solo lo <b>resaltado</b>: el nombre de tu archivo y el tema.</div></div>
"""
P["paso4-revisa"]="""
<div class="term"><div class="bar"><i></i><i></i><i></i><span>Claude Code · plan de edición</span></div>
<pre><span class="ok">●</span> Plan de edición (0:58 → 0:41)

  0:00  Gancho arriba: "Edita sin que parezca IA"  caja negra
  0:03  Corte de 3 silencios
  0:09  Grabación de pantalla: recursos/perfil.png   pantalla completa
  0:14  Zoom suave en "la regla más importante"
  0:22  Dato en grande: "0,1 s"
  ...
  ¿Apruebas o quieres cambios?

<span class="p">&gt;</span> <span class="hl">Quita el zoom del 0:14 y exporta</span></pre></div>
<div class="step"><div class="num">✓</div><div>Pide cambios con frases cortas. Cuando digas <b>"exporta"</b>, Claude guarda el video final en tu carpeta.</div></div>
"""
P["r1-titulos"]=f"""
<div class="cmp">
<div><div class="ph"><img src="file://{F}/F14.png"><span class="tag no mark">✗ Evita</span></div><div class="cap"><b>Serifa en cursiva:</b> se ve elegante, pero grita "hecho con IA".</div></div>
<div><div class="ph"><img src="file://{F}/F2.png"><span class="tag si mark">✓ Así sí</span></div><div class="cap"><b>Estilo TikTok:</b> sans serif gruesa, se lee en 1 segundo.</div></div>
</div>"""
P["r3-imagenes"]=f"""
<div class="cmp">
<div><div class="ph"><img src="file://{F}/F33.png"><span class="tag no mark">✗ Evita</span></div><div class="cap"><b>Flotando</b> con esquinas redondeadas y borde.</div></div>
<div><div class="ph"><img src="file://{F}/card.png" style="object-fit:cover;object-position:20% 50%"><span class="tag si mark">✓ Así sí</span></div><div class="cap"><b>A pantalla completa</b>, vertical y sin bordes. Entra con un corte seco.</div></div>
</div>"""
im=Image.open(f"{F}/F33.png"); im.crop((90,315,990,780)).save(f"{F}/card.png")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':668,'height':800},device_scale_factor=2)
    for name,body in P.items():
        path=f"{OUT}/_{name}.html"; open(path,'w').write(HEAD+body+END)
        pg.goto('file://'+path); pg.wait_for_timeout(500)
        pg.locator('#c').screenshot(path=f"{OUT}/_{name}.png"); os.remove(path)
    b.close()
def jpg(src,dst,maxw=1336):
    im=Image.open(src).convert('RGB')
    if im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)),Image.LANCZOS)
    for q in (85,80,75,70,65,60):
        im.save(dst,quality=q,optimize=True,progressive=True)
        if os.path.getsize(dst)<190_000: break
    print(os.path.basename(dst),im.size,q,os.path.getsize(dst))
for name in P: jpg(f"{OUT}/_{name}.png",f"{OUT}/{name}.jpg"); os.remove(f"{OUT}/_{name}.png")
# recortes de frames del video
for name,t,box in [("ejemplo-basura-vs-edicion",5,(0,40,1080,1000)),("r2-recursos",26,(140,250,940,960)),("r4-cortes",37,(160,200,1080,960))]:
    Image.open(f"{F}/F{t}.png").crop(box).save(f"{OUT}/_{name}.png"); jpg(f"{OUT}/_{name}.png",f"{OUT}/{name}.jpg",1080); os.remove(f"{OUT}/_{name}.png")
