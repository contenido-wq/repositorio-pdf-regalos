---
name: "jhei-pdf-regalo"
description: "Crea los PDF regalo / lead magnets de Jhei Trujillo (@jheitrujillob) en su estilo propio: negro con brillo naranja (tema portada, por defecto), negro clásico o crema claro; titulares en mayúscula + serif cursiva naranja, prompts en ventana tipo Claude Code, formato vertical para celular sin espacios muertos, botones centrados con link clicable y la foto real de Jhei. Todos los PDF salen compatibles con iPhone/Mac (sin sombras con blur ni transparencias) y con imágenes de menos de 200 KB. Úsala siempre que Jhei pida un PDF regalo, kit, guía, recurso descargable, repositorio de prompts, checklist o lead magnet para SU marca personal o AIVI, aunque no diga \"skill\" ni \"PDF\". No la uses para clientes con marca propia (por ejemplo Daisy López tiene su skill)."
---

# PDF regalo de Jhei Trujillo

Formato: vertical, 720 px de ancho, pensado para leerse en el celular. Cada página mide exactamente lo que mide su contenido: **cero espacios muertos**. Un spec JSON → PDF con Chromium.
Las fuentes (Google Sans Flex, Instrument Serif Italic, Google Sans Code) y la foto de Jhei (`assets/jhei.jpg`)
van incrustadas. Nunca uses emojis ni ilustraciones de personas: la cara siempre es la foto real de Jhei.

## Archivos
- `scripts/build_pdf.py` — spec JSON a PDF. Detecta desbordes, `--preview` (PNG por página) y **verifica compatibilidad al final**.
- `assets/jhei.css` — base. `assets/tema-portada.css` y `assets/tema-claro.css` — temas. `assets/compat-pdf.css` — reglas de compatibilidad (se carga siempre al final).
- `assets/fonts/` — tipografías. `assets/jhei.jpg` — foto oficial.
- `assets/ejemplo-kit-reels.json`, `assets/ejemplo-codigos-chatgpt.json`, `assets/ejemplo-100-comandos.json` — specs de ejemplo.

## Temas
| tema | cómo se ve | cuándo |
|---|---|---|
| `portada` (por defecto) | negro cálido con brillo naranja, títulos en MAYÚSCULA + cursiva naranja subrayada, placas con borde naranja, prompts en ventana tipo Claude Code, esquinas de visor | todos los PDF salvo que Jhei pida otro |
| `negro` | plantilla original: negro, tarjetas de prompt tipo papel | si pide "el estilo de antes" |
| `claro` | fondo crema, texto casi negro, acentos naranja | si pide fondo blanco o claro |
| `azul` | igual que `portada` pero en azul marino (#01162C, como el fondo de la portada azul) con acentos cian eléctrico (#1AF0FF) | cuando la portada diseñada de Jhei es azul: el PDF debe combinar con su portada |
| `terracota` | estilo de sus carruseles: café oscuro, bloques terracota #C9674E y titulares en serif recta (Instrument Serif) | cuando la portada o el carrusel usan serif blanca y terracota |

Se elige con `--tema=portada|negro|claro|azul` o con `"tema"` en el spec.

**La portada sale del video.** Si Jhei no entrega portada, hazla tú en HTML (Playwright, 1080x1440, JPEG < 200 KB) con un frame real del video (su cara, ampliada) y los mismos elementos gráficos que aparecen en pantalla (ej. notas amarillas, tarjetas de resultado, la palabra clave). El título repite la promesa que dice en el video. Guarda el script en `kits/NN/img/generar_imagenes.py`.

**El PDF combina con la portada.** Si Jhei entrega una portada diseñada, mira su color dominante: naranja → `portada`, azul → `azul`. La foto de las páginas interiores (`photo` en el spec) sale de esa misma portada: recórtala (cara y pecho, sin tarjetas flotantes) y guárdala en la carpeta del kit. La imagen de cierre (por ejemplo, la invitación al taller) también va en el color del tema.

**Fondos que alternan (para descansar la vista).** En los temas `portada` y `azul`, un PDF todo oscuro cansa. Por defecto alterna páginas claras con `"fondos": ["beige", "celeste"]` en el spec, y deja oscura solo la página del prompt principal con `"fondo": "oscuro"` en esa página (así la portada, el prompt y el cierre llevan el color de la marca). Valores por página: `beige`, `celeste`, `beige-celeste` (beige con tarjetas celeste), `oscuro`. Los estilos viven en `assets/fondos-claros.css`. Jhei aprobó esta combinación en el regalo #15. En el tema `portada`, `assets/fondos-claros-portada.css` cambia esas páginas a crema cálido con tinta café y acentos naranja (sin azul).

El tema `terracota` se genera con `scripts/make_tema_terracota.py` (córrelo si cambias `jhei.css`, `tema-portada.css` o los `fondos-claros*.css`); sus titulares se editan en `assets/tema-terracota-extra.css`. Cuando la portada es un carrusel, usa la primera lámina como `image` y recorta las tarjetas de las demás láminas para las páginas interiores (sin las fotos de fondo donde salen terceros).

`assets/jhei-azul.css` y `assets/tema-azul.css` se generan con `scripts/make_tema_azul.py` a partir de `jhei.css` y `tema-portada.css`: si cambias esos dos, vuelve a correrlo.

## Número consecutivo
Cada regalo lleva un número consecutivo para saber en qué regalo va Jhei.
- Antes de generar, busca en Google Drive la carpeta **2026 → Regalos** (id `1tuIa_VXCmDiDujsXTfDKf8tkcA6mLeVu`) y en el repo `contenido-wq/repositorio-pdf-regalos` el archivo `REGALOS.md`. El número nuevo es el mayor que exista + 1 (los archivos `_ANTERIOR` y `_v2` no son regalos nuevos).
- Nombre del archivo: `NN_Titulo_Con_Guiones_Bajos_Jhei.pdf` (ej. `14_Editor_de_Video_Claude_Code_Jhei.pdf`).
- Al terminar, sube el PDF a esa carpeta de Drive con ese nombre y, si estás en el repo, agrega la fila en `REGALOS.md`.
- Una versión corregida conserva su número.
- **Al entregar, termina SIEMPRE con el link de Drive solo, en su propio bloque de código** (sin texto alrededor), para que Jhei lo copie y lo pegue en Chavi, su herramienta de automatización. Verifica que el archivo esté compartido como "cualquiera con el link: lector"; si no, compártelo así.

## Flujo
1. Define la idea del regalo: una promesa concreta en el título ("Tu Editor de Video / que aprende tu estilo").
   Copy directo, práctico, en español neutro-colombiano. **Muy explicativo**: si el lector es principiante, agrega glosario, requisitos, qué esperar en cada paso, ejemplo del resultado y preguntas frecuentes.
2. Arma el spec copiando un ejemplo.
3. Genera:
   ```bash
   python3 <carpeta-skill>/scripts/build_pdf.py spec.json salida.pdf --preview
   ```
   Si falta Playwright: `pip install playwright pillow`. Si no encuentra Chromium, el script usa `/opt/pw-browsers/chromium`.
4. El script termina con `Verificación: capas con máscara=0 · imágenes de más de 200 KB=0`. **Si falla, no entregues el PDF**: corrige el CSS o la imagen y vuelve a generar.
5. Revisa el PDF real (no solo el preview): `pdftoppm -r 50 -png salida.pdf chk` y abre los PNG. Si una página pasa de 1500 px, sale ADVERTENCIA: pártela en dos.
6. Entrega con SendUserFile y sube el PDF numerado a Drive (ver Número consecutivo).

## Spec
```json
{ "title": "...", "tema": "portada", "photo": "jhei.jpg", "link": "https://jheitrujillo.com/pv-bio-ig/?utm_source=pdf&utm_medium=lead_magnet&utm_campaign=<nombre-del-pdf>", "author": {"bio": "opcional"},
  "pages": [ {"type": "cover", ...}, {"type": "content", ...}, {"type": "final", ...} ] }
```
Marcado en textos: `==palabras==` → serif cursiva naranja (una por titular, al final), `**negrita**`. En los prompts, `[texto]` se resalta como campo a reemplazar.

**Páginas**
- `cover`: `kicker`, `title`, `title_italic`, `subtitle`, `hero` (opcional) y `blocks`. `hero`: `tag`, `pre`, `big`, `italic`, `side` (2 líneas), `before`, `after`, `arrow`, `button`, `over`. La foto "antes" se convierte a gris automáticamente.
- `image`: `src` — imagen a todo el ancho y clicable al link. Úsala cuando Jhei entregue una portada diseñada aparte: va como página 1 en lugar de `cover`.
- `content`: `kicker` (en tema portada, separa con `·` y sale en placa), `dot`, `title`, `lede`, `dense`, `blocks`.
- `final`: **última hoja obligatoria** (ver reglas). Campos: `kicker`, `title`, `title_italic`, `text`, `bullets`, `price`, `price_note`, `button`, `note`. Opcionales: `link` (por ejemplo, el link de pago del producto; reemplaza el link general), `photo` (foto horizontal con la cara en la mitad de arriba, solo para esta hoja) e `image` (imagen completa arriba, sin recortar ni desvanecer: úsala cuando Jhei entregue la portada del producto que se vende).

**Bloques**
| type | campos | uso |
|---|---|---|
| `img` | src, caption, width (% opcional) | imagen dentro de la página: paso a paso, captura o ejemplo antes/después |
| `lede` | text | párrafo gris |
| `numbered` | items | pasos 1-2-3 con círculo naranja |
| `checklist` | items | casillas |
| `prompt` | chip, label, code, path (opcional) | prompt copiable. Tema portada: ventana de Claude Code con barra `Claude Code > label` (cámbiala con `path`) |
| `done` | text, label | caja destacada "Listo cuando" |
| `tip` | text, label | caja "Si te atascas" / "Tu sello" / "Importante" |
| `table` | rows [[a, b, c]], cols | tabla de 3 columnas |
| `snips` | items | notas para copiar con borde naranja |
| `badges` | items, solid (índice relleno) | insignias en fila: "CORTES · B-ROLL · SUBTÍTULOS" |
| `grid` | items [["Término", "explicación"]] | tarjetas en 2 columnas (glosario, beneficios) |
| `flow` | items [["Título", "texto"]] (3) | flujo horizontal con flechas |
| `faq` | items [["Pregunta", "Respuesta"]] | preguntas frecuentes |
| `cta` | title, text, button | llamada a la acción dentro de una página |
| `commands` | title, items [["/cmd", "descripción con [TEMA]"]] | lista compacta de comandos (2 categorías de 10 por página) |
| `footer` | credit, button | pie con foto y "Sigue a @jheitrujillob" |

## Reglas
- **Con imágenes, no solo texto.** Un PDF de puro texto cansa. Cada regla o paso importante lleva una imagen (bloque `img`): frames del video de Jhei (ffmpeg), comparaciones "Evita / Así sí" en dos celulares, y mockups del paso a paso (Terminal, carpeta, Claude Code con el prompt pegado, el plan para aprobar) hechos en HTML y capturados con Playwright a 1336 px de ancho, JPEG de menos de 200 KB. Si es para principiantes, incluye las páginas "Paso 1 de 4 · Instala", "Paso 2 · Prepara tu carpeta", "Paso 3 · Pega el prompt", "Paso 4 · Revisa y aprueba". En los mockups no inventes mensajes de salida de un programa: usa comentarios ("# espera a que termine"). Guarda el script que genera las imágenes en `kits/NN/img/`.
- **Hoja final de venta en beige** (`"fondo": "venta"` en la página `final`): fondo crema, texto casi negro, naranja de producto, con la portada del producto arriba (`image`). Úsala cuando el cierre venda un producto con portada propia (ej. El Mapa de la Visibilidad).
- **Compatibilidad iPhone / Mac (obligatoria).** El visor de PDF de Apple dibuja como rectángulos sólidos las capas con transparencia que Chromium crea al exportar. En el CSS nunca uses `text-shadow`, `box-shadow` con blur, `filter`, `backdrop-filter`, `mix-blend-mode` ni degradados con `transparent` o `rgba()`. El "brillo" se hace con bordes sólidos (`outline`) y degradados 100% opacos. Si una foto necesita desvanecido o gris, se pinta dentro de la imagen con Pillow (el script ya lo hace con la foto final y el "antes"). `compat-pdf.css` anula todo esto aunque un tema lo traiga, y `build_pdf.py` verifica el resultado.
- **Imágenes de menos de 200 KB**, cada una. El script comprime a JPEG automáticamente; si entregas una portada aparte, déjala en JPEG de 1080 px de ancho, calidad 70–80.
- **Botones**: todos van centrados y clicables con el `link` del spec. Por defecto: https://jheitrujillo.com/pv-bio-ig con UTM `utm_source=pdf&utm_medium=lead_magnet&utm_campaign=<nombre>`.
- **Títulos, kicker y lede centrados.** Las tarjetas de contenido quedan alineadas a la izquierda.
- **Sin espacios muertos**: la altura de cada página se ajusta sola. No metas relleno.
- Etiquetas cortas en el hero y en las tablas (una o dos palabras): no se parten.
- Nada de degradados en texto: el naranja de las cursivas es sólido.
- Paleta: fondo #0C0908 (portada) / #0A0A0A (negro) / #FAF7F2 (claro); naranja #FF7A1A (botones), #FF7F24–#FF8A33 (cursivas), #FFB27A (detalles). Nada de rosa ni morado.
- Si el contenido es adaptado de otro creador, deja el crédito en `footer.credit`.
- **Cierra siempre con una página `final`** y nada más en ella: un solo botón, sin `footer` ni `cta` en la hoja anterior. Antes de escribirla, lee la página del `link` (curl) para que la oferta, el precio y las fechas coincidan con lo que la persona va a encontrar. Si las fechas ya pasaron, quítalas y avísale a Jhei para que confirme la oferta vigente.

## Formato "guía" (premium, páginas fijas 720x1100)

Para regalos de "paso a paso" o sistemas: `python3 scripts/build_guia.py guia.json salida.pdf`.

- Estructura: portada, "empieza aquí" (la persona le pasa el PDF a Claude), orden de montaje, requisitos, archivo cerebro, una página por sistema, errores comunes, plan y cierre (en el #17 no vende directo: pregunta si quiere ver el Mapa y el botón lleva a la página del Mapa, sin mostrar precio).
- Cada página de sistema repite la misma plantilla: título corto, una frase, captura con números, 3 pasos, texto para pegar, "Está bien hecho cuando" y "Necesitas".
- Un solo mundo visual por guía: una franja de objetos en todas las páginas y un objeto por sistema (imágenes generadas, fondo oscuro plano, JPEG < 200 KB). Ejemplo completo: `kits/17-siete-sistemas-con-ia/img/armar_guia.py` y `preparar_arte.py`.
- No inventes capturas ni digas que un prompt está probado si no lo está.
- Landing del Mapa de Visibilidad (para los botones de los regalos): `https://monetizatutalento.net/mapa/`, con `utm_source=pdf&utm_medium=lead_magnet&utm_campaign=<kit>`. No mandes directo al link de pago.
