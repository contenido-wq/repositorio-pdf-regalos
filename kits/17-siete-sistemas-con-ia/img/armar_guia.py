# Escribe guia.json del regalo 17 (formato guía). Uso: python3 armar_guia.py
import json
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent


def texto(kicker, title, deck, blocks, tile=None):
    return {"type": "texto", "kicker": kicker, "title": title, "deck": deck, "blocks": blocks, "tile": tile}


def sistema(n, nombre, title, deck, tile, image, pins, pasos, prompt_title, prompt, ok, necesitas, alto=270):
    return {"type": "sistema", "kicker": f"Sistema {n} de 7 · {nombre}", "title": title, "deck": deck, "tile": f"img/o_{tile}.jpg",
            "image": f"img/{image}.jpg", "pins": pins, "pasos": pasos, "prompt_title": prompt_title, "prompt": prompt, "ok": ok,
            "necesitas": "Necesitas: " + necesitas, "alto": alto}


pages = [
    {"type": "cover", "image": "portada-pdf.jpg", "sub": "Los 7, paso a paso", "small": "Pásale esta guía a Claude y móntalos contigo"},

    texto("Empieza aquí", "Esta guía no se lee. ==Se ejecuta.==", "Tú decides. Claude te acompaña a montar cada sistema.", [
        ["h2", "Haz esto primero"],
        ["num", ["Crea en tu computador una carpeta llamada **mis-sistemas**.",
                 "Guarda este PDF adentro con el nombre **guia.pdf**.",
                 "Abre Claude en esa carpeta (la app de escritorio o Claude Code).",
                 "Pega el texto de abajo. Después avanza **un sistema por semana**."]],
        ["prompt", "Pega esto en Claude", "Lee guia.pdf completa, incluidas las imágenes. Después dime en palabras\nsencillas:\n1. Qué vamos a montar.\n2. Qué necesitas de mí antes de empezar.\n3. Con qué sistema me conviene arrancar y por qué.\n\nMi negocio es [qué vendes y a quién].\nNo construyas nada todavía."],
        ["h2", "Cómo está hecha cada página"],
        ["tabla", ["Parte", "Para qué sirve"], [["La imagen con números", "Ves a dónde vas a llegar"], ["Los 3 pasos", "Lo que haces tú"],
                   ["El texto para pegar", "Lo que hace la IA"], ["Está bien hecho cuando", "Cómo sabes que funcionó"]]]]),

    texto("El orden", "No montes los 7 ==el mismo día.==", "Primero los que te devuelven tiempo desde la primera semana.", [
        ["tabla", ["Semana", "Sistema", "Qué ganas", "Pág."], [
            ["1", "**Escribir con la voz**", "Le das más contexto a la IA", "9"],
            ["2", "**Edición de video**", "Dejas de editar a mano", "8"],
            ["3", "**Un video, cinco piezas**", "Publicas más sin grabar más", "11"],
            ["4", "**Agenda automática**", "El contenido llena tu calendario", "10"],
            ["5", "**Jefe de contenido**", "Amaneces con un resumen", "6"],
            ["6", "**Banco de ideas**", "No vuelves a quedarte en blanco", "7"],
            ["7", "**Estilo gráfico**", "Tus videos se reconocen", "12"]]],
        ["nota", "¿Poco tiempo? Monta solo los de las semanas **1, 2 y 3**. Ahí ya tienes un video editado y cinco piezas."],
        ["h2", "Antes de automatizar"],
        ["p", "Haz cada tarea **a mano una vez**. Si no te funciona así, automatizarla solo multiplica el problema."]]),

    texto("Preparación", "Lo que ==necesitas.==", "No hace falta todo el primer día. Instala cada cosa la semana que la uses.", [
        ["tabla", ["Herramienta", "Para qué", "Costo"], [
            ["**Claude**", "Escribe, edita y programa tareas", "Claude Code requiere plan pago"],
            ["**Wispr Flow**", "Convierte tu voz en texto", "Tiene opción gratis"],
            ["**Meta AI (Muse)**", "Escoge y le da la vuelta a tus guardados", "Depende de tu país"],
            ["**Gemini**", "Hace tus objetos y gráficos", "Tiene opción gratis"],
            ["**ManyChat o Chatfuel**", "Responde comentarios por DM", "Revisa su plan"],
            ["**Google Calendar**", "Recibe las citas", "Tiene opción gratis"],
            ["**Metricool o Meta Business Suite**", "Programa tus publicaciones", "Tienen opción gratis"]]],
        ["nota", "Los precios y planes cambian. **Revísalos en la página de cada herramienta** antes de pagar."],
        ["h2", "Y tres cosas tuyas"],
        ["checks", ["Cuenta de Instagram profesional (empresa o creador).", "3 videos o textos tuyos que sí suenen a ti.",
                    "Una oferta clara para la que quieras agendar llamadas."]]]),

    texto("La base de todo", "Tu archivo ==cerebro.==", "Un texto sobre ti que la IA lee antes de escribir una sola línea.", [
        ["p", "Sin este archivo, la IA escribe como todo el mundo. **Hazlo antes del primer sistema.** No lo llenes a solas: deja que te entreviste."],
        ["prompt", "Pega esto en Claude", "Entrevístame para escribir cerebro.md. Una pregunta a la vez, máximo 15.\nSi respondo algo vago, pídeme un ejemplo real.\n\nAl final pídeme 3 textos o guiones míos y saca de ahí:\n- las palabras que repito\n- cómo abro y cómo cierro\n- qué nunca diría\n\nEscribe el archivo en frases cortas, con mis palabras, y léemelo."],
        ["h2", "Lo que debe quedar adentro"],
        ["tabla", ["Sección", "Ejemplo de lo que va"], [["Quién te ve", "Qué le duele y cuándo te ve"], ["Cómo hablas", "Palabras que usas y que nunca usas"],
                   ["Tus historias", "3 momentos reales que puedas contar"], ["Lo que funcionó", "Tus mejores publicaciones y por qué"]]],
        ["nota", "No guardes ahí contraseñas, direcciones ni datos privados de tus clientes."]], tile="img/o_fichero.jpg"),

    sistema(1, "Jefe de contenido", "Un jefe que ==no duerme.==", "4 roles en orden: investiga, ordena, escribe y te entrega una sola página.", "reloj", "s1",
            [[2, 24, "Te necesita"], [2, 50, "Listo"], [2, 66, "Vale la pena saber"]],
            ["Ten listo tu **cerebro.md** (página 5).", "En la app de Claude crea una **tarea programada** diaria con este texto.", "Corrige una semana y pídele que **guarde cada corrección**."],
            "Tarea diaria en Claude",
            "Eres mi jefe de contenido. Lee cerebro.md antes de empezar.\n1. Investigador: busca 3 novedades de hoy sobre [tu nicho].\n2. Bibliotecario: revisa mis notas nuevas.\n3. Guionista: escribe 1 reel de 30 segundos.\n4. Entrégame UNA página: Te necesita, Listo, Vale la pena saber.\nNo inventes datos. Lo dudoso va en Te necesita.",
            "en 5 minutos sabes qué grabar hoy.", "Claude y tu cerebro.md", 280),

    sistema(2, "Banco de ideas", "Tus guardados ==sí sirven.==", "Meta AI escoge los mejores y les da la vuelta. Claude los escribe con tu voz.", "camara", "s2",
            [[2, 20, "Guardas"], [31, 58, "Se transforma"], [70, 60, "Salen 3 piezas"]],
            ["Crea en Instagram una colección **Ideas**.", "Cada semana pásale 10 a Meta AI (link, captura o una frase). Pide los 3 mejores.", "Lleva esos 3 a Claude con este texto."],
            "Pega esto en Claude",
            "Estas son 3 ideas inspiradas en contenido que guardé:\n[pega las 3 ideas]\n\nToma solo la estructura, no copies frases ni imágenes.\nLlévala a mi negocio usando cerebro.md.\nPor cada idea: 1 guion de reel, 1 carrusel y 1 post.",
            "nadie reconoce de dónde salió la idea.", "tus guardados, Meta AI y Claude", 270),

    sistema(3, "Edición de video", "Yo no edito. ==Apruebo.==", "Dejas el video en una carpeta. Claude propone y tú decides.", "claqueta", "s3",
            [[0, 36, "Qué se ve"], [0, 90, "En qué segundo"], [99, 2, "Tu aprobación"]],
            ["Instala **Claude Code** y crea la carpeta **videos/recursos**.", "Pon tu video en bruto y pega este texto.", "Revisa el storyboard, pide cambios y aprueba."],
            "Pega esto en Claude Code",
            "Edita [video.mp4] para Reels y TikTok.\nAntes de editar muéstrame un storyboard: segundo, lo que digo\ny lo que aparece en pantalla. Espera mi OK.\n- Corta pausas y repeticiones.\n- Subtítulos de 2 a 4 palabras, letra gruesa.\n- Usa las imágenes de la carpeta recursos.\nInstala lo que te falte y pregúntame antes.",
            "entiendes el video sin sonido.", "Claude Code y tu video en bruto"),

    sistema(4, "Escribir es opcional", "Habla. No ==escribas.==", "Cuando hablas das ejemplos y detalles. Eso mejora lo que la IA te devuelve.", "microfono", "s4",
            [[18, 2, "Dictado"], [88, 2, "Lo instalas"]],
            ["Instala **Wispr Flow** y prueba su atajo de dictado.", "Abre Claude y habla 2 minutos sin ordenar nada.", "Pega este texto antes de empezar a hablar."],
            "Pega esto y luego dicta",
            "Te voy a dictar una idea desordenada.\nOrganízala en: idea principal, a quién le sirve, ejemplo real\ny llamada a la acción.\nDespués hazme máximo 3 preguntas sobre lo que falte.\n\nLa idea: [habla aquí]",
            "le diste un minuto de voz y el borrador suena a ti.", "Wispr Flow y un micrófono", 260),

    sistema(5, "Agenda automática", "Tu post ==agenda solo.==", "Comentan tu palabra, reciben el link por DM y agendan solos.", "calendario", "s5",
            [[2, 11, "Comentario"], [37, 11, "DM automático"], [72, 11, "Cita agendada"]],
            ["En **Google Calendar** crea un horario de citas y copia el link.", "En ManyChat o Chatfuel: si comentan **[PALABRA]**, envía el link.", "Prueba desde otra cuenta antes de publicar."],
            "Pega esto en Claude",
            "Escribe el DM que recibe quien comenta [PALABRA] en mi post\nsobre [tema].\nCorto, cercano y con una sola pregunta antes del botón\npara agendar una llamada de [duración].\nDame 3 versiones.",
            "comentas desde otra cuenta y la cita aparece en tu calendario.", "Instagram profesional, un bot y Google Calendar"),

    sistema(6, "Reutilizar", "Un video ==son cinco.==", "1 reel, 1 carrusel y 3 clips con ganchos distintos. Grabas una sola vez.", "carrete", "s6",
            [[2, 6, "El reel"], [41, 9, "El carrusel"], [70, 19, "Los clips"]],
            ["Pásale a Claude la **transcripción** de tu reel.", "Aprueba el carrusel y los 3 clips, uno por uno.", "Prográmalos con al menos un día entre clips."],
            "Pega esto en Claude",
            "Esta es la transcripción de mi reel: [pegar]\nConviértela en:\n1. Un carrusel de 7 láminas con portada que frene el scroll.\n2. Tres clips: segundo de inicio y fin, y un gancho NUEVO.\nCada pieza se entiende sola. No inventes datos.",
            "cada pieza funciona sin haber visto las otras.", "tu transcripción y un programador"),

    sistema(7, "Estilo gráfico", "Un set que ==es tuyo.==", "Objetos con la misma luz y los mismos colores. Te reconocen antes de ver tu cara.", "paleta", "s7",
            [[2, 6, "Tu video"], [44, 6, "Tu set de objetos"]],
            ["Elige un estilo y no lo cambies.", "Pide los 9 objetos en una sola imagen, sobre fondo liso.", "Guarda cada uno en **recursos** y úsalos al editar."],
            "Pega esto en Gemini",
            "Crea una cuadrícula de 9 objetos sobre [tu tema]:\n[objeto 1], [objeto 2], [objeto 3]...\nEstilo: fotografía vintage realista, misma luz y paleta.\nFondo liso de un solo color, objetos separados, sin texto.",
            "los 9 parecen de la misma familia.", "Gemini", 270),

    texto("Cuando algo falla", "Se va a ==romper.==", "Es normal. Estos son los tropiezos más probables y qué decir.", [
        ["tabla", ["Lo que pasa", "Qué hacer"], [
            ["Claude dice que terminó y no es así", "“Muéstrame el resultado funcionando.”"],
            ["El guion no suena a ti", "Agrega 3 textos tuyos a cerebro.md."],
            ["Los subtítulos traen errores", "Dale una lista con tus nombres y marcas."],
            ["La tarea de la mañana no corrió", "Revisa que el equipo estuviera encendido y la app abierta."],
            ["El DM no llega", "Revisa los permisos de mensajes y prueba con otra cuenta."],
            ["Las citas caen a mala hora", "Revisa zona horaria y disponibilidad."],
            ["Los objetos salen con fondo", "Pide fondo liso y quítalo en Canva."],
            ["Un cambio dañó lo que servía", "“Vuelve a la versión anterior que funcionaba.”"]]],
        ["prompt", "Pega esto cuando algo falle", "Algo falló: [qué hice, qué esperaba y qué pasó].\nNo cambies nada todavía. Encuentra la causa y explícamela\nen 3 frases simples. Luego haz el arreglo más pequeño posible\ny pruébalo repitiendo lo que yo hice."]], tile="img/o_lupa.jpg"),

    texto("Plan de acción", "Tus ==7 semanas.==", "Una casilla por semana. No pases a la siguiente sin marcar la anterior.", [
        ["checks", ["**Semana 1.** Dicté mi primera idea y armé mi cerebro.md.", "**Semana 2.** Aprobé un storyboard y publiqué el video.",
                    "**Semana 3.** Saqué 5 piezas de un solo video.", "**Semana 4.** Alguien comentó la palabra y agendó.",
                    "**Semana 5.** Recibí mi primer resumen de la mañana.", "**Semana 6.** Convertí 3 guardados en piezas mías.",
                    "**Semana 7.** Tengo mi set de objetos en recursos."]],
        ["h2", "Una regla"],
        ["p", "Nada se publica, se envía ni se borra **sin que tú lo apruebes**. La IA hace el trabajo pesado; el criterio es tuyo."],
        ["nota", "Los textos para pegar son un **punto de partida**. Cada respuesta de la IA cambia: revisa, corrige y guarda tu versión."],
        ["h2", "Mide lo que importa"],
        ["tabla", ["Mira esto", "Te dice"], [["Citas agendadas por publicación", "Qué contenido vende"], ["Guardados y compartidos", "Qué repetir con otro ángulo"],
                   ["Horas que te ahorraste", "Qué sistema montar mejor"]]]]),

    {"type": "final", "image": "mapa-visibilidad.jpg", "title": "¿Quieres ver el sistema", "title2": "que uso yo?",
     "text": "Está en **El Mapa de Visibilidad**: la estrategia exacta, para que la ejecutes paso a paso en tu negocio.",
     "bullets": ["✓ Un **perfil que se entiende** en 3 segundos", "✓ **Aparecer** cuando buscan lo que vendes", "✓ **Historias** que generan confianza",
                 "✓ **Videos que llegan** a gente que no te sigue", "✓ Un **plan claro** para cada día"],
     "button": "Sí, quiero ver el Mapa para mi negocio →",
     "link": "https://wa.me/573003979618?text=S%C3%AD%2C%20estoy%20interesado%20en%20ver%20el%20Mapa%20de%20Visibilidad%20para%20mi%20negocio",
     "note": "Se abre WhatsApp con el mensaje listo. Solo dale enviar."},
]

(KIT / "guia.json").write_text(json.dumps({"title": "7 sistemas con IA que manejan mis redes", "franja": "img/franja.jpg", "pages": pages},
                                          ensure_ascii=False, indent=1), encoding="utf-8")
print("guia.json:", len(pages), "páginas")
