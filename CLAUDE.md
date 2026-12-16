# Repositorio de PDF regalo de Jhei Trujillo

Aquí viven los lead magnets (PDF regalo) de @jheitrujillob: un `spec.json` por kit en `kits/<nombre>/`, junto al PDF, la portada del reel y el copy.

## Cómo se genera un PDF

Usa SIEMPRE la skill de este repo (es la versión actualizada de `jhei-pdf-regalo`):

```bash
python3 skill/jhei-pdf-regalo/scripts/build_pdf.py kits/<nombre>/spec.json kits/<nombre>/<Nombre>.pdf
```

Lee `skill/jhei-pdf-regalo/SKILL.md` antes de armar un spec. Tema por defecto: `portada` (negro con brillo naranja).

## Reglas obligatorias para todos los PDF

1. **Compatibles con iPhone y Mac.** Nada de `text-shadow`, `box-shadow` con blur, `filter`, ni degradados con `transparent`/`rgba()`: el visor de Apple los dibuja como rectángulos sólidos. El brillo se hace con bordes sólidos y degradados opacos. `assets/compat-pdf.css` se carga siempre al final.
2. **El script debe terminar con `capas con máscara=0 · imágenes de más de 200 KB=0`.** Si falla, el PDF no se entrega.
3. **Cada imagen pesa menos de 200 KB** (JPEG, 1080 px de ancho máximo para portadas).
4. Revisa las páginas renderizadas (`pdftoppm -r 50 -png`) antes de entregar.
5. Si cambias algo de la skill aquí, regenera `jhei-pdf-regalo.zip` (ver abajo) para que Jhei la suba a claude.ai.

## Actualizar la skill en claude.ai

```bash
cd skill && rm -f ../jhei-pdf-regalo.zip && zip -qr ../jhei-pdf-regalo.zip jhei-pdf-regalo -x "*/__pycache__/*"
```
