# Genera las imágenes del regalo 17 a partir de las láminas del carrusel "7 sistemas" (palabra SOCIAL).
# Uso: python3 generar_imagenes.py <l0.jpg> <l1.jpg> ... <l8.jpg>  (las 9 láminas en orden)
# Recorta solo las tarjetas (sin las fotos de fondo, donde salen otras personas).
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
KIT = HERE.parent


def guardar(im, out, w, max_kb=195):
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    for q in (86, 80, 74, 68, 60):
        im.save(out, "JPEG", quality=q, optimize=True, progressive=True)
        if out.stat().st_size < max_kb * 1024:
            break
    print(out.name, im.size, out.stat().st_size // 1024, "KB")


# cajas en coordenadas de la lámina de 1600x2000
CAJAS = {1: (328, 618, 1272, 1198), 2: (282, 492, 1318, 1162), 3: (270, 617, 1332, 1130),
         4: (269, 493, 1332, 940), 5: (135, 616, 1466, 972), 6: (164, 492, 1262, 1103),
         7: (238, 615, 1362, 1349)}

if __name__ == "__main__":
    laminas = [Image.open(p).convert("RGB") for p in sys.argv[1:10]]
    laminas = [im.resize((1600, 2000), Image.LANCZOS) for im in laminas]
    guardar(laminas[0], KIT / "portada-pdf.jpg", 1080)
    for i, caja in CAJAS.items():
        im = laminas[i].crop(caja)
        if i == 6:  # el recorte deja fuera el tercer clip: se rehace la etiqueta cortada
            zona = (734, 436, im.width, 482)
            im.paste(im.crop(zona).filter(ImageFilter.GaussianBlur(18)), zona)
            fuente = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
            ImageDraw.Draw(im).text((766, 446), "+ CLIPS DE REELS", font=fuente, fill="white")
        guardar(im, HERE / f"s{i}.jpg", 1336)
