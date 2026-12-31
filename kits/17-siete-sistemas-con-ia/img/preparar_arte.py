# Recorta los objetos y la franja a partir de las dos imágenes generadas en Canva.
# Uso: python3 preparar_arte.py cuadricula.png panoramica.png
import sys
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
OSCURO = (18, 11, 10)
NOMBRES = ["reloj", "fichero", "claqueta", "microfono", "calendario", "carrete", "paleta", "camara", "lupa"]

g = Image.open(sys.argv[1]).convert("RGB")
c = g.width // 3
for i, n in enumerate(NOMBRES):
    x, y = (i % 3) * c, (i // 3) * c
    g.crop((x, y, x + c, y + c)).save(HERE / f"o_{n}.jpg", quality=88, optimize=True)

p = Image.open(sys.argv[2]).convert("RGB")
p = p.resize((1080, round(p.height * 1080 / p.width)), Image.LANCZOS)
# fila de objetos: banda donde hay píxeles claros
filas = [y for y in range(p.height) if max(sum(px) for px in p.crop((0, y, p.width, y + 1)).getdata()) > 260]
arriba, abajo = max(0, filas[0] - 24), min(p.height, filas[0] + 190)
f = p.crop((0, arriba, 1080, abajo))
mascara = Image.new("L", f.size, 0)
d = ImageDraw.Draw(mascara)
for y in range(f.height):
    d.line([(0, y), (1080, y)], fill=int(255 * min(1, y / 30, (f.height - 1 - y) / 55)))
Image.composite(f, Image.new("RGB", f.size, OSCURO), mascara).save(HERE / "franja.jpg", quality=86, optimize=True)
print("arte listo", f.size)
