# Repositorio de PDF regalo de Jhei Trujillo

Aquí viven los lead magnets (PDF regalo) de @jheitrujillob: un `spec.json` por kit en `kits/NN-nombre/`, junto al PDF, la portada del reel y el copy.

## Número consecutivo (obligatorio)

Cada regalo nuevo lleva el siguiente número de `REGALOS.md` (ahí dice cuál sigue).

1. Carpeta `kits/NN-titulo-corto/` y PDF `NN_Titulo_Con_Guiones_Bajos_Jhei.pdf`.
2. Sube el PDF a Drive, carpeta **2026 → Regalos** (id `1tuIa_VXCmDiDujsXTfDKf8tkcA6mLeVu`), con ese mismo nombre.
3. Agrega la fila en `REGALOS.md` con el link de Drive y sube el "siguiente" en 1.
4. Antes de numerar, revisa esa carpeta de Drive por si se subió un regalo fuera del repo; el número es el mayor que exista + 1.
5. Una versión corregida conserva su número: reemplaza el archivo, no crea uno nuevo.
6. **Al entregar, termina SIEMPRE con el link de Drive solo, en su propio bloque de código** (sin texto alrededor), listo para copiarlo y pegarlo en Chavi, la herramienta que automatiza la entrega. Confirma que el archivo esté compartido como "cualquiera con el link: lector"; si no, compártelo así.

7. **Entrega también la portada del regalo** como archivo aparte para Chavi: JPEG de la página 1, de menos de 150 KB, guardado en el kit como `NN_Portada_Titulo_Chavi.jpg` y enviado en el chat.

## Cómo se genera un PDF

Usa SIEMPRE la skill de este repo (es la versión actualizada de `jhei-pdf-regalo`):

```bash
python3 skill/jhei-pdf-regalo/scripts/build_pdf.py kits/NN-nombre/spec.json kits/NN-nombre/NN_Titulo_Jhei.pdf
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
