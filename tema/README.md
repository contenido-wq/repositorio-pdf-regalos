# Temas y reglas para los PDF regalo

## Generar un PDF

```bash
python3 tema/build_portada.py kits/<kit>/spec.json kits/<kit>/<Nombre>.pdf   # oscuro con brillo naranja
python3 tema/build_claro.py   kits/<kit>/spec.json kits/<kit>/<Nombre>.pdf   # fondo crema
python3 tema/verificar_pdf.py kits/<kit>/<Nombre>.pdf                        # siempre antes de enviar
```

Los dos usan la skill `jhei-pdf-regalo` y le agregan su tema y, al final, `compat-pdf.css`.

## Regla de compatibilidad (iPhone / Mac)

El visor de PDF de Apple dibuja como **rectángulos sólidos** las capas con transparencia que Chrome
crea al exportar. Por eso en los PDF no se usa:

- `text-shadow` ni `box-shadow` con difuminado (blur): el "brillo" se hace con un segundo borde sólido (`outline`).
- Degradados con `transparent` o colores `rgba(...)`: los degradados van con colores 100% opacos.
- Capas semitransparentes encima de fotos: el desvanecido se pinta dentro de la imagen (ver `jhei-final.jpg`).
- `filter` (blur, grayscale) sobre elementos.

`compat-pdf.css` aplica esto a cualquier tema. `verificar_pdf.py` falla si el PDF tiene capas con máscara
y avisa si alguna imagen pesa más de 200 KB.
