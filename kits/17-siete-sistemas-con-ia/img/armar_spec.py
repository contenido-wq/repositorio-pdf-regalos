# Escribe el spec.json del regalo 17. Uso: python3 armar_spec.py
import json
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
UTM = "https://jheitrujillo.com/pv-bio-ig/?utm_source=pdf&utm_medium=lead_magnet&utm_campaign=7-sistemas-con-ia"


def img(n, cap): return {"type": "img", "src": f"img/s{n}.jpg", "caption": cap}
def steps(*i): return {"type": "numbered", "items": list(i)}
def prompt(chip, label, code, path="Claude"): return {"type": "prompt", "chip": chip, "label": label, "path": path, "code": code}
def tip(label, t): return {"type": "tip", "label": label, "text": t}
def done(t): return {"type": "done", "label": "Listo cuando", "text": t}
def tabla(cols, rows): return {"type": "table", "cols": cols, "rows": rows}


def sis(n, nombre, title, lede, blocks):
    return {"type": "content", "kicker": f"Sistema {n:02d} · {nombre}", "title": title, "lede": lede, "blocks": blocks}


pages = [
    {"type": "image", "src": "portada-pdf.jpg"},
    {"type": "content", "kicker": "Antes de empezar · Léelo", "title": "No montes los 7 ==el mismo día.==",
     "lede": "El error más común es automatizar todo de una vez y terminar sin nada funcionando. **Monta uno por semana**, en este orden: primero los que te ahorran tiempo desde el primer día.",
     "blocks": [
         tabla(["Primero monta", "Semana", "Qué ganas"], [
             ["04 · Voz", "1", "Le das más contexto a la IA"],
             ["03 · Edición", "2", "Dejas de editar a mano"],
             ["06 · Reutilizar", "3", "Publicas más sin grabar más"],
             ["05 · Agenda", "4", "El contenido llena tu calendario"],
             ["01 · Jefe", "5", "Amaneces con un resumen"],
             ["02 · Ideas", "6", "No vuelves a quedarte en blanco"],
             ["07 · Estilo", "7", "Tus videos se reconocen"]]),
         {"type": "grid", "items": [
             ["Claude", "La app o Claude Code: escribe, edita y programa tareas."],
             ["Wispr Flow", "Dictado: hablas y escribe texto limpio."],
             ["Meta AI (Muse)", "Para escoger y darle la vuelta a tus guardados."],
             ["Gemini", "Para tus stickers, íconos y gráficos."],
             ["Bot de DM", "ManyChat, Chatfuel u otro que responda comentarios."],
             ["Agenda y programador", "Google Calendar y Metricool o Meta Business Suite."]]},
         tip("Ojo", "Algunas funciones dependen de tu plan y de tu país. Revisa antes de pagar y **empieza con las versiones gratis** donde existan.")]},
    sis(1, "Jefe de contenido", "Un jefe de contenido ==que no duerme.==",
        "No es un solo robot: son **4 roles** que trabajan en orden. Cuando te levantas, ya hay una página que dice qué está listo y qué necesita tu decisión.",
        [img(1, "Mi resumen real de la mañana, acortado."),
         tabla(["Rol", "Hora", "Qué hace"], [
             ["Investigador", "6:00", "Busca noticias de tu nicho"],
             ["Bibliotecario", "6:45", "Ordena tus notas y guardados"],
             ["Guionista", "Luego", "Escribe borradores de reels"],
             ["Jefe", "8:00", "Te entrega una sola página"]])]),
    {"type": "content", "kicker": "Sistema 01 · Cómo montarlo", "title": "Ármalo ==en 3 pasos.==",
     "lede": "Empieza solo con el resumen diario. Cuando funcione una semana, separas los roles.", "blocks": [
         steps("Crea una carpeta **Segundo cerebro** con 3 archivos: tu cliente ideal, tus historias y tus mejores guiones.",
               "En la app de Claude (Cowork) crea una **tarea programada** diaria con el prompt de abajo. Verifica que se pueda ejecutar a esa hora.",
               "Durante una semana corrige lo que no te guste y pídele que **guarde la corrección** en la carpeta."),
         prompt("Tarea diaria", "jefe-de-contenido", "Eres mi jefe de contenido. Mi nicho es [nicho] y le vendo a [cliente ideal].\n\n1. Busca las 3 novedades de hoy que le importan a mi cliente.\n2. Lee la carpeta [Segundo cerebro] y usa mis historias y mi forma de hablar.\n3. Escribe 1 borrador de reel de 30 segundos.\n4. Entrégame UNA página con 3 secciones: Te necesita, Listo y Vale la pena saber.\n\nNo inventes datos. Si algo hay que confirmar, ponlo en Te necesita."),
         done("A las 8 abres **una sola página** y en 5 minutos sabes qué grabar hoy.")]},
    sis(2, "Banco de ideas", "Tus guardados ==no son un cementerio.==",
        "Guardas reels que te gustan y nunca vuelves. La idea es sencilla: **Meta AI escoge los mejores** y le da la vuelta a la idea; **Claude la escribe con tu voz**.",
        [{"type": "img", "src": "img/s2.jpg"},
         steps("Crea en Instagram una colección llamada **Ideas** y guarda ahí solo lo que te haga pensar \"yo quiero hacer esto\".",
               "Una vez por semana pásale a Meta AI los links o capturas de 10 guardados. Si no puede abrirlos, **describe cada uno en una frase**.",
               "Pídele los 3 mejores y un ángulo distinto para cada uno.",
               "Pasa esos 3 a Claude con el prompt de abajo."),
         prompt("En Claude", "banco-de-ideas", "Estas son 3 ideas inspiradas en contenido que me gustó:\n[pega las 3 ideas]\n\nNo copies al creador original. Toma solo la estructura y llévala a mi negocio: [qué vendo y a quién].\nPor cada idea dame: 1 guion de reel, 1 carrusel de 7 láminas y 1 post corto.\nEscribe como hablo yo: [pega 2 textos tuyos como ejemplo]."),
         tip("Importante", "Inspírate en la **estructura**, no copies frases, imágenes ni videos de otra persona.")]),
    sis(3, "Edición de video", "Yo no edito. ==Apruebo.==",
        "Dejas tu video en bruto en una carpeta, Claude propone el **storyboard** y tú solo dices que sí o pides cambios. Después corta, subtitula y arma el video.",
        [img(3, "El storyboard esperando mi OK antes de editar."),
         steps("Instala **Claude Code** y crea una carpeta **Mis videos** con una subcarpeta **recursos** (capturas, logos, fotos).",
               "Pon el video dentro, abre Claude Code en esa carpeta y pega el prompt.",
               "Revisa el storyboard: gancho, textos y dónde va cada gráfico.",
               "Aprueba y revisa el video final antes de publicarlo."),
         prompt("En Claude Code", "editar-video", "Edita [video.mp4] para Reels y TikTok.\n\nAntes de editar, muéstrame un storyboard con el segundo, lo que se dice y lo que aparece en pantalla. Espera mi OK.\n\nReglas: corta pausas y repeticiones, subtítulos de 2 a 4 palabras, letra sans serif gruesa, imágenes a pantalla completa, sin animarlas, y sonidos suaves solo en lo importante. Usa mis archivos de la carpeta recursos.", "Claude Code")]),
    sis(4, "Escribir es opcional", "Habla desordenado. ==Entrega detalle.==",
        "Cuando escribes, resumes. Cuando hablas, cuentas el ejemplo, el cliente y lo que sentiste. **Más contexto de entrada, mejor resultado** de la IA.",
        [img(4, "Wispr Flow convierte lo que dices en texto limpio en cualquier app."),
         steps("Instala **Wispr Flow** en tu computador o celular y prueba su atajo para dictar.",
               "Abre Claude y habla 2 minutos sin ordenar nada: a quién le hablas, qué pasó, qué quieres lograr.",
               "Termina diciendo: **\"Ordena esto y hazme preguntas si te falta algo\"**."),
         prompt("Para empezar", "dictado", "Te voy a dictar una idea desordenada. Organízala en: idea principal, a quién le sirve, ejemplo real y llamada a la acción. Después hazme máximo 3 preguntas sobre lo que falte.\n\nLa idea: [habla aquí]"),
         done("Le das a Claude **un minuto de voz** en vez de una frase escrita, y el borrador ya suena a ti.")]),
    sis(5, "Agenda automática", "Cada post ==llena tu agenda.==",
        "Los seguidores no pagan las cuentas: las **conversaciones** sí. Alguien comenta tu palabra clave, recibe el link por DM y agenda solo en tu calendario.",
        [img(5, "Comentario → DM automático → cita en Google Calendar."),
         steps("En **Google Calendar** crea un horario de citas y copia el link de reserva.",
               "En tu bot (ManyChat, Chatfuel u otro) conecta Instagram y crea la regla: si comentan **[PALABRA]**, envía el DM con el botón **Agendar**.",
               "Publica un post que termine con: \"Comenta [PALABRA] y te envío el link\".",
               "Prueba comentando desde otra cuenta antes de publicar en grande."),
         prompt("Para el DM", "mensaje-dm", "Escribe el DM que recibe quien comenta [PALABRA] en mi post sobre [tema].\nQue sea corto, cercano, sin sonar a robot, con UNA sola pregunta antes del botón para agendar una llamada de [duración] sobre [problema que resuelvo]."),
         tip("Lo que casi nadie hace", "Mide **citas agendadas por post**, no likes. El post que más llena la agenda se repite con otro ángulo.")]),
    sis(6, "Reutilizar", "Un video ==se vuelve cinco.==",
        "Grabas una vez y sacas **1 reel, 1 carrusel y 3 clips**, cada clip con un gancho distinto. Menos tiempo grabando y más oportunidades de que te descubran.",
        [img(6, "Mi reel convertido en carrusel y clips nuevos."),
         {"type": "flow", "items": [["El reel", "La grabación completa, tal cual."], ["El carrusel", "La misma idea en láminas, para guardar."], ["3 clips", "Fragmentos con ganchos diferentes."]]},
         steps("Pásale a Claude la **transcripción** del video (Claude Code puede sacarla de la grabación).",
               "Pide las piezas y aprueba cada una.",
               "Prográmalas en **Metricool** o Meta Business Suite en los siguientes espacios libres, con al menos un día entre clips."),
         prompt("Reutilizar", "un-video-cinco", "Esta es la transcripción de mi reel: [pegar]\n\nConviértela en:\n1. Un carrusel de 7 láminas con portada que detenga el scroll.\n2. Tres clips: dime segundo de inicio y fin y un gancho NUEVO para cada uno.\nCada pieza debe entenderse sola. No repitas ganchos ni inventes datos.")]),
    sis(7, "Estilo gráfico", "Un set de gráficos ==que sea tuyo.==",
        "Los stickers de la galería los usa todo el mundo. Si tus íconos salen de **un mismo estilo**, la gente reconoce tu video antes de ver tu cara.",
        [img(7, "Los objetos de mis videos, hechos con Gemini como un solo set."),
         steps("Elige un estilo y no lo cambies: por ejemplo, **objetos vintage realistas**.",
               "Pide en Gemini 9 objetos en una sola imagen sobre **fondo blanco liso**.",
               "Quita el fondo (Canva u otra herramienta) y guarda cada objeto en la carpeta **recursos**.",
               "Dile a Claude que use esos archivos cuando edite tus videos."),
         prompt("En Gemini", "set-de-graficos", "Crea una cuadrícula de 9 objetos relacionados con [tu tema]: [objeto 1], [objeto 2], [objeto 3]...\nEstilo: fotografía realista vintage, misma luz y misma paleta en todos.\nFondo blanco liso, objetos separados, sin texto y sin sombras sobre el fondo.", "Gemini")]),
    {"type": "content", "kicker": "Plan de acción · Tus 7 semanas", "title": "Primero a mano. ==Luego automático.==",
     "lede": "Un sistema solo multiplica lo que ya haces. Prueba cada paso tú una vez y **después** lo dejas automático.",
     "blocks": [
         {"type": "checklist", "items": [
             "Semana 1: dicté mi primera idea a Claude.",
             "Semana 2: aprobé un storyboard y publiqué un video editado así.",
             "Semana 3: saqué 5 piezas de un solo video.",
             "Semana 4: alguien comentó la palabra clave y agendó una llamada.",
             "Semana 5: recibí mi primer resumen de la mañana.",
             "Semana 6: convertí 3 guardados en 3 piezas mías.",
             "Semana 7: tengo mi set de gráficos en la carpeta recursos."]},
         {"type": "faq", "items": [
             ["¿Necesito saber programar?", "No. Se trata de explicarle bien a la IA lo que quieres. Claude Code usa la Terminal, pero puedes copiar y pegar los comandos."],
             ["¿Publica todo solo, sin que yo revise?", "No lo recomiendo. Tú apruebas: un dato inventado o una frase rara daña la confianza."],
             ["¿Vale la pena si tengo pocos seguidores?", "Sí. Los sistemas 4, 3 y 6 te ahorran tiempo desde el primer video."]]}]},
    {"type": "final", "link": "https://app.wemany.com/pay/7fQOVcr80jQneTBD", "kicker": "Siguiente paso · Mapa de Visibilidad",
     "title": "¿Publicas y nadie te ve?", "title_italic": "Te doy el mapa.",
     "text": "Ya tienes los sistemas. Ahora falta que **te vean las personas correctas**. **El Mapa de Visibilidad** es el paso a paso para que tu negocio aparezca en Instagram y TikTok en 7 días.",
     "bullets": ["Un **perfil que se entiende** en 3 segundos", "**Aparecer** cuando buscan lo que vendes", "**Historias** que generan confianza",
                 "**Videos que llegan** a gente que no te sigue", "Un **plan claro** para cada día"],
     "price": "$9 USD", "price_note": "Pago único", "button": "Quiero el Mapa por $9 →", "note": "Toca el botón para comprarlo",
     "image": "mapa-visibilidad.jpg", "fondo": "venta"},
]

(KIT / "spec.json").write_text(json.dumps({"title": "7 sistemas con IA que manejan mis redes", "tema": "terracota",
                                           "fondos": ["beige", "celeste"], "link": UTM, "pages": pages},
                                          ensure_ascii=False, indent=1), encoding="utf-8")
print("spec.json:", len(pages), "páginas")
