# -*- coding: utf-8 -*-
"""El recorrido de cada entrega: qué se hace en la plantilla, qué en otra herramienta y qué se sube al aula.

Pedido del 09-12-2026: «más explícito, más gráfico y profesional». Es la única fuente de esos datos:
- armar.py lo dibuja en las ventanas de las misiones (HTML de `html_recorrido`);
- `escribir_js()` deja plantillas/recorridos.js, que usan las plantillas y los videos tutoriales.
Sin logos de herramientas: cada estación lleva un ícono genérico y el nombre en texto.
"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ICONOS = Path.home() / '.claude/skills/presentacion-web-clase/assets/iconos'

LUGAR = {'aqui': 'En la plantilla', 'fuera': 'En otra herramienta', 'aula': 'En el aula'}

# (lugar, dónde, ícono, qué haces)
R = {
    'm4-1': {
        'completa': True,
        'veredicto': 'La plantilla arma toda la ficha. Solo sales a leer los términos de cada herramienta.',
        'pasos': [
            ('aqui', 'Plantilla', 'pen-line', 'Describe tu pieza y compara dos herramientas'),
            ('fuera', 'Sitio de cada herramienta', 'globe', 'Lee sus términos y copia lo que permiten y prohíben'),
            ('aqui', 'Plantilla', 'file-text', 'Escribe tu elección y descarga la ficha'),
            ('aula', 'Aula · Módulo 4 · Tema 1', 'upload', 'Sube la ficha'),
        ],
        'archivos': [('PDF', 'La ficha de tu pieza', 'esta plantilla', 'aqui')],
    },
    'm4-2': {
        'completa': False,
        'veredicto': 'La plantilla arma la nota. El afiche se genera en Gemini y se compone en Canva.',
        'pasos': [
            ('aqui', 'Plantilla', 'pen-line', 'Tu mensaje en seis palabras y el prompt'),
            ('fuera', 'Gemini', 'sparkles', 'Genera 3 versiones, un detalle distinto cada vez'),
            ('aqui', 'Plantilla', 'file-text', 'Anota versiones, prompt final y sesgo; descarga la nota'),
            ('fuera', 'Canva', 'image', 'Compón el afiche y descárgalo en PNG'),
            ('aula', 'Aula · Módulo 4 · Tema 2', 'upload', 'Sube los dos juntos'),
        ],
        'archivos': [('PNG', 'El afiche', 'Canva', 'fuera'), ('PDF', 'La nota de tres líneas', 'esta plantilla', 'aqui')],
    },
    'm4-3': {
        'completa': False,
        'veredicto': 'La plantilla arma el guion y la nota. El audio se hace en ElevenLabs y se mezcla en CapCut.',
        'pasos': [
            ('aqui', 'Plantilla', 'pen-line', 'Tu aviso y el guion para el oído (20 a 40 s)'),
            ('fuera', 'ElevenLabs', 'mic', 'Genera la voz y una pista de música'),
            ('fuera', 'CapCut o Canva', 'audio-lines', 'Junta voz y música; exporta un MP3'),
            ('aqui', 'Plantilla', 'file-text', 'La nota: herramientas, derechos y consentimiento'),
            ('aula', 'Aula · Módulo 4 · Tema 3', 'upload', 'Sube los dos juntos'),
        ],
        'archivos': [('MP3', 'El audio del aviso', 'CapCut o Canva', 'fuera'), ('PDF', 'La nota de tres líneas', 'esta plantilla', 'aqui')],
    },
    'm4-4': {
        'completa': False,
        'veredicto': 'La plantilla arma el guion y la ficha de uso ético. El clip se monta en CapCut o Canva.',
        'pasos': [
            ('aqui', 'Plantilla', 'pen-line', 'Guion de 5 a 7 secuencias que suman 60 s'),
            ('fuera', 'Gemini y ElevenLabs', 'sparkles', 'Imágenes, voz y música (reutiliza las tuyas)'),
            ('fuera', 'CapCut o Canva', 'scissors', 'Monta el clip y expórtalo en MP4'),
            ('aqui', 'Plantilla', 'shield-check', 'La ficha de uso ético de cada recurso'),
            ('aula', 'Aula · Módulo 4 · Tema 4', 'upload', 'Sube el MP4 (o su enlace) y la ficha'),
        ],
        'archivos': [('MP4', 'El clip de 60 s (o su enlace)', 'CapCut o Canva', 'fuera'), ('PDF', 'La ficha de uso ético', 'esta plantilla', 'aqui')],
    },
    'm5-1': {
        'completa': True,
        'veredicto': 'Todo se hace en la plantilla: no necesitas otra herramienta.',
        'pasos': [
            ('aqui', 'Plantilla', 'pen-line', 'Tres tareas y las seis preguntas'),
            ('aqui', 'Plantilla', 'table', 'Tu matriz de impacto y riesgo'),
            ('aqui', 'Plantilla', 'file-text', 'Cuál va primero; descarga la matriz'),
            ('aula', 'Aula · Módulo 5 · Tema 1', 'upload', 'Sube la matriz'),
        ],
        'archivos': [('PDF', 'Tu matriz', 'esta plantilla', 'aqui')],
    },
    'm5-2': {
        'completa': False,
        'veredicto': 'La plantilla arma el documento. El flujo se construye y se prueba en Make, Gemini o ChatGPT.',
        'pasos': [
            ('aqui', 'Plantilla', 'pen-line', 'Tu tarea y los 3 a 5 pasos del flujo'),
            ('fuera', 'Make, Gemini o ChatGPT', 'git-branch', 'Arma el flujo y hazlo correr con datos inventados'),
            ('fuera', 'Tu computador', 'camera', 'Toma 2 capturas: el flujo y un resultado'),
            ('aqui', 'Plantilla', 'file-text', 'La falla corregida; descarga en Word y pega las capturas'),
            ('aula', 'Aula · Módulo 5 · Tema 2', 'upload', 'Sube el Word (o PDF)'),
        ],
        'archivos': [('DOCX', 'El documento con tus 2 capturas', 'esta plantilla + tus capturas', 'aqui')],
    },
    'm5-3': {
        'completa': True,
        'veredicto': 'Todo se hace en la plantilla, con tu flujo o con el de Rosa.',
        'pasos': [
            ('aqui', 'Plantilla', 'git-branch', 'El flujo: el tuyo o el de Rosa'),
            ('aqui', 'Plantilla', 'shield-check', 'Riesgos, controles y responsables'),
            ('aqui', 'Plantilla', 'file-text', 'Plan de contingencia y efecto; descarga'),
            ('aula', 'Aula · Módulo 5 · Tema 3', 'upload', 'Sube el documento'),
        ],
        'archivos': [('PDF', 'Supervisión y contingencia', 'esta plantilla', 'aqui')],
    },
}


# El enunciado del aula («Qué subes» y «Formato» de cada «Entrega y revisión docente», 09-12-2026), lo que NO se sube
# y las herramientas que se usan.
ENUNCIADO = {
    'm4-1': ('Una ficha que compara 2 herramientas para una pieza de tu trabajo (tipo de pieza, licencia y riesgo), con tu elección y su uso ético en 2 líneas.', 'PDF o Word, 1 página.'),
    'm4-2': ('Una imagen o afiche para una campaña interna y una nota de 3 líneas con el mensaje, el prompt final y el sesgo o defecto que corregiste.', 'PNG, JPG o PDF, y nota.'),
    'm4-3': ('Un audio breve con locución y pista musical, y una nota de 3 líneas con la herramienta, los derechos de la voz y la música, y el consentimiento.', 'MP3 o M4A, y nota.'),
    'm4-4': ('Un clip de 60 segundos con guion, voz, música e imagen generados con IA, y su ficha de uso ético de media página.', 'MP4 o enlace, y ficha.'),
    'm5-1': ('Una matriz con 3 tareas repetitivas de tu cargo, con su impacto y riesgo, y 2 líneas que justifican cuál va primero.', 'PDF o Word, 1 página.'),
    'm5-2': ('Una tabla con los 3 a 5 pasos de tu flujo, 2 capturas (el flujo armado y un resultado) y una falla que encontraste y corregiste.', 'PDF o Word, 1 a 2 páginas.'),
    'm5-3': ('Una tabla con los puntos de control humano según el riesgo de un flujo, un plan de contingencia y 2 líneas sobre el efecto de esos controles.', 'PDF o Word, 1 página.'),
}
NO_SUBES = {
    'm4-1': ['Capturas de los sitios de las herramientas', 'Los términos completos copiados', 'La pieza misma: aquí se elige la herramienta'],
    'm4-2': ['Las tres versiones sueltas de Gemini', 'El enlace al diseño editable de Canva', 'Fotos de colegas sin su permiso'],
    'm4-3': ['La voz y la música por separado', 'El guion como archivo aparte (va en la nota)', 'Una voz clonada sin consentimiento escrito'],
    'm4-4': ['Las imágenes, voces y pistas sueltas', 'El proyecto editable de CapCut o Canva', 'Un enlace privado que el facilitador no pueda abrir'],
    'm5-1': ['Una lista de áreas («administración») en vez de tareas', 'Planillas o correos reales de tu trabajo'],
    'm5-2': ['El archivo o enlace del escenario de Make', 'Capturas con correos, nombres o datos reales', 'Las capturas sueltas: van pegadas en el Word'],
    'm5-3': ['El flujo de nuevo (ya lo subiste en la actividad 6)', 'Nombres reales: usa cargos o nombres inventados'],
}
SIEMPRE_NO = 'Nunca subas datos reales (nombres, RUT, montos, correos): la entrega queda en 0 puntos y la reenvías.'
USA = {
    'm4-1': ['terminos'], 'm4-2': ['gemini', 'canva'], 'm4-3': ['elevenlabs', 'elevenmusic', 'capcut'],
    'm4-4': ['gemini', 'elevenlabs', 'capcut', 'notebooklm'], 'm5-1': [], 'm5-2': ['make', 'sheets'], 'm5-3': ['rosa'],
}

# Minitutoriales de las herramientas: pasos con los nombres de los botones. No son capturas: son guías paso a paso.
HERRAMIENTAS = {
    'gemini': {'nombre': 'Gemini · imágenes', 'url': 'https://gemini.google.com/app', 'ico': 'sparkles',
        'para': 'Generar las versiones de la imagen del afiche y las imágenes del clip.',
        'pasos': [('Abre Gemini', 'Entra con tu cuenta de Google en gemini.google.com.'),
                  ('Pega el prompt', 'Copia el prompt de la plantilla y cambia los [corchetes] por tu caso. Pide la imagen sin texto y en formato vertical.'),
                  ('Genera y compara', 'Envía. Para la versión 2 y 3 escribe «cambia solo…» y un detalle: el encuadre, el estilo o quién hace la acción.'),
                  ('Revisa y corrige', 'Busca sesgos y defectos: manos, letras raras, quién actúa y quién mira. Pide que corrija solo esa zona.'),
                  ('Descarga', 'Abre la imagen elegida y usa el botón de descarga. Ese archivo va a Canva.')],
        'ojo': 'Si te pide imágenes de personas reales, no uses fotos de colegas.'},
    'canva': {'nombre': 'Canva · afiche', 'url': 'https://www.canva.com/', 'ico': 'image',
        'para': 'Componer el afiche con tu imagen y el mensaje grande.',
        'pasos': [('Crea un diseño', '«Crear un diseño» → busca «Póster» o «Cartel» (vertical).'),
                  ('Sube tu imagen', '«Subidos» → «Subir archivos» → la imagen de Gemini. Arrástrala al lienzo.'),
                  ('Escribe el mensaje', '«Texto» → «Añadir un título». Tus seis palabras, grandes y con buen contraste.'),
                  ('Mira en chico', 'Aleja el zoom: si el mensaje no se lee, agrándalo o cambia el color.'),
                  ('Descarga en PNG', '«Compartir» → «Descargar» → tipo de archivo PNG → «Descargar».')],
        'ojo': 'Sube el PNG, no el enlace al diseño editable.'},
    'elevenlabs': {'nombre': 'ElevenLabs · voz', 'url': 'https://elevenlabs.io/app/speech-synthesis/text-to-speech', 'ico': 'mic',
        'para': 'Convertir tu guion en una locución.',
        'pasos': [('Entra a «Text to Speech»', 'Crea una cuenta gratuita y abre «Text to Speech».'),
                  ('Pega tu guion', 'El guion para el oído de la plantilla, de 20 a 40 segundos.'),
                  ('Elige una voz', 'Una de la biblioteca. No clones la voz de alguien sin su permiso por escrito.'),
                  ('Genera y escucha', 'Pulsa «Generate». Si lee mal una palabra, cámbiala en el texto y vuelve a generar.'),
                  ('Descarga', 'Descarga el MP3 y anota el plan y las condiciones de uso para tu nota.')],
        'ojo': 'El plan gratuito puede pedir atribución: anótalo en la nota.'},
    'elevenmusic': {'nombre': 'ElevenLabs · música', 'url': 'https://elevenlabs.io/app/music', 'ico': 'audio-lines',
        'para': 'Crear una pista breve de fondo para el aviso o el clip.',
        'pasos': [('Abre «Music»', 'En el menú de ElevenLabs, la sección de música.'),
                  ('Describe la pista', 'Ej.: «pista instrumental tranquila, corporativa, 40 segundos, sin voz».'),
                  ('Genera y elige', 'Escucha las opciones y quédate con la que no tape la voz.'),
                  ('Descarga', 'Descarga el archivo y anota sus condiciones de uso.')],
        'ojo': 'Si prefieres, usa la música libre de Canva o CapCut: anota de dónde salió.'},
    'capcut': {'nombre': 'CapCut · montaje', 'url': 'https://www.capcut.com/editor', 'ico': 'scissors',
        'para': 'Juntar voz y música (audio) o montar el clip de 60 segundos.',
        'pasos': [('Nuevo proyecto', 'Abre el editor en línea y crea un proyecto (vertical u horizontal).'),
                  ('Importa tus archivos', '«Subir» → la voz, la música y las imágenes.'),
                  ('Arma la línea de tiempo', 'Arrastra la voz, luego la música debajo (baja su volumen) y las imágenes en orden.'),
                  ('Ajusta el largo', 'El clip debe durar de 55 a 65 s. No aceleres la voz: acorta el texto.'),
                  ('Exporta', '«Exportar» → MP4 para el clip o solo audio (MP3) para el aviso.')],
        'ojo': 'Si el MP4 pesa más de 100 MB, súbelo a Drive o YouTube «no listado» y pega el enlace.'},
    'notebooklm': {'nombre': 'NotebookLM · minuta a video', 'url': 'https://notebooklm.google.com/', 'ico': 'file-text',
        'para': 'Otra forma de partir: subes una minuta o tu guion y genera un resumen en video para recortar.',
        'pasos': [('Crea un cuaderno', 'Entra con tu cuenta de Google → «Crear» (nuevo cuaderno).'),
                  ('Agrega la fuente', '«Agregar fuente» → sube tu minuta (PDF o Docs) o pega el texto. Con datos inventados.'),
                  ('Pide el video', 'En el panel «Studio», elige «Resumen en video». Puedes indicar el enfoque y el público.'),
                  ('Revisa', 'Mira el video completo: comprueba que lo que dice esté en tu minuta.'),
                  ('Recórtalo a 60 s', 'Descárgalo y llévalo a CapCut para dejar solo un minuto.')],
        'ojo': 'El resumen dura varios minutos: la entrega pide 60 s. Anota NotebookLM en tu ficha de uso ético.'},
    'make': {'nombre': 'Make · flujo', 'url': 'https://www.make.com/', 'ico': 'git-branch',
        'para': 'Armar y hacer correr el flujo con datos inventados.',
        'pasos': [('Crea un escenario', 'Cuenta gratuita → «Create a new scenario».'),
                  ('El disparador', 'Agrega el módulo de Google Sheets «Watch New Rows» con una planilla de práctica.'),
                  ('El paso con IA', 'Agrega el módulo de Gemini u OpenAI y escribe el prompt con los campos de la fila.'),
                  ('El filtro y el envío', 'Entre medio, un filtro (ej. «correo no está vacío»); al final, el módulo de correo.'),
                  ('Pruébalo', '«Run once» con una fila buena y con una hecha para fallar. Mira el historial y toma tus 2 capturas.')],
        'ojo': 'Conecta solo cuentas de práctica y tapa cualquier correo en las capturas.'},
    'sheets': {'nombre': 'Hojas de cálculo · datos de prueba', 'url': 'https://sheets.new', 'ico': 'table',
        'para': 'La planilla con filas inventadas que alimenta el flujo.',
        'pasos': [('Crea la planilla', 'sheets.new abre una hoja nueva.'),
                  ('Pon los encabezados', 'Ej.: nombre, hora, correo, confirmado.'),
                  ('Inventa 3 filas', 'Una buena, una casi vacía y una que el filtro debe detener.')],
        'ojo': 'Ningún correo ni nombre real.'},
    'terminos': {'nombre': 'Leer los términos', 'url': '', 'ico': 'globe',
        'para': 'Saber qué permite y qué prohíbe el plan gratuito.',
        'pasos': [('Busca el enlace', 'Al pie de la página de la herramienta: «Términos», «Condiciones de uso» o «Licencia».'),
                  ('Busca lo generado', 'Ctrl+F: «commercial», «comercial», «license», «output», «attribution».'),
                  ('Copia con fecha', 'Pega en la plantilla lo que permite y lo que prohíbe, entre comillas, con la fecha de hoy.')],
        'ojo': '«Personal y no comercial» no cubre una pieza de tu empresa.'},
    'rosa': {'nombre': 'El flujo de Rosa', 'url': '', 'ico': 'git-branch',
        'para': 'Si tu flujo no funcionó, haz la actividad con este.',
        'pasos': [('Los pasos', 'Disparador → lee la planilla → la IA redacta → filtro → envía el correo.'),
                  ('Dónde puede fallar', 'Fila vacía, dato mal escrito, texto inventado por la IA, correo a quien no corresponde.'),
                  ('Dónde revisa una persona', 'Antes de que el correo salga: es lo que llega a otras personas.')],
        'ojo': 'Nombra cargos, no «el equipo».'},
}


def html_tira(id_):
    """Versión mínima para las tarjetas del índice: dónde se hace cada paso."""
    return '<ol class="rc-tira" aria-label="Recorrido">' + ''.join(
        f'<li class="rc-{l}" title="{q}">{svg(ic)}{d}</li>' for l, d, ic, q in R[id_]['pasos']) + '</ol>'


def html_subes(id_):
    r = R[id_]
    si = ''.join(f'<li class="rc-arch rc-{l}"><span class="rc-tipo">{t}</span><span><b>{n}</b><small>sale de: {de}</small></span></li>'
                 for t, n, de, l in r['archivos'])
    no = ''.join(f'<li>{x}</li>' for x in NO_SUBES[id_])
    return (f'<div class="rc-sino"><div class="rc-si"><p class="rc-sino-t">✔ Subes</p><ul>{si}</ul></div>'
            f'<div class="rc-no"><p class="rc-sino-t">✕ No subes</p><ul>{no}</ul></div>'
            f'<p class="rc-nunca">⚠ {SIEMPRE_NO}</p></div>')


def html_herramientas(id_):
    """Cada herramienta: «Abrir» (enlace) y «Cómo se usa», que despliega su minitutorial ahí mismo."""
    out = []
    for k in USA[id_]:
        h = HERRAMIENTAS[k]
        abrir = (f'<a class="rh-abrir" href="{h["url"]}" target="_blank" rel="noopener">Abrir ↗</a>' if h['url'] else '')
        out.append(f'<li><details class="rh-det"><summary class="rh">{svg(h["ico"])}<span class="rh-t"><b>{h["nombre"]}</b>'
                   f'<small>{h["para"]}</small></span><span class="rh-como">Cómo se usa</span>{abrir}</summary>'
                   f'{html_minitutorial(k)}</details></li>')
    return f'<ul class="rh-lista">{"".join(out)}</ul>' if out else ''


def html_minitutorial(k):
    h = HERRAMIENTAS[k]
    pasos = ''.join(f'<li style="--k:{i}"><span class="mt-n">{i + 1}</span><b>{t}</b><span>{d}</span></li>' for i, (t, d) in enumerate(h['pasos']))
    abrir = (f'<a class="btn" href="{h["url"]}" target="_blank" rel="noopener">Abrir {h["nombre"].split(" · ")[0]} ↗</a>' if h['url'] else '')
    return (f'<div class="mt" style="--n:{len(h["pasos"])}"><p class="kicker">Minitutorial · {h["nombre"]}</p>'
            f'<p class="mt-para">{h["para"]}</p><ol class="mt-pasos">{pasos}</ol>'
            f'<p class="mt-ojo">⚠ {h["ojo"]}</p>{abrir}</div>')


def svg(nombre, clase='rc-i'):
    t = (ICONOS / f'{nombre}.svg').read_text(encoding='utf-8')
    cuerpo = t[t.index('>', t.index('<svg')) + 1:t.rindex('</svg>')].strip()
    cuerpo = ' '.join(l.strip() for l in cuerpo.splitlines())
    return (f'<svg class="{clase}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{cuerpo}</svg>')


def cuenta(r):
    aqui = sum(1 for p in r['pasos'] if p[0] == 'aqui')
    return aqui, len(r['pasos']) - 1   # el aula no cuenta como paso de trabajo


def html_recorrido(id_, compacto=False, archivos=True):
    """El recorrido dibujado: estaciones numeradas y, debajo, los archivos que se suben."""
    r = R[id_]
    est = ''.join(
        f'<li class="rc-est rc-{l}" style="--k:{k}"><span class="rc-n">{k + 1}</span>{svg(ic)}'
        f'<span class="rc-lugar">{LUGAR[l]}</span><b class="rc-donde">{d}</b><span class="rc-que">{q}</span></li>'
        for k, (l, d, ic, q) in enumerate(r['pasos']))
    arch = ''.join(
        f'<li class="rc-arch rc-{l}"><span class="rc-tipo">{t}</span><span><b>{n}</b><small>sale de: {de}</small></span></li>'
        for t, n, de, l in r['archivos'])
    aqui, total = cuenta(r)
    sello = ('✔ La plantilla resuelve toda la entrega' if r['completa']
             else f'◐ La plantilla resuelve {aqui} de {total} pasos: el resto, en otra herramienta')
    return (f'<div class="rc{" rc-compacto" if compacto else ""}">'
            f'<p class="rc-sello{" completa" if r["completa"] else ""}">{sello}</p>'
            f'<ol class="rc-ruta" style="--n:{len(r["pasos"])}">{est}</ol>'
            + (f'<div class="rc-sube"><p class="rc-sube-t">{svg("upload")}Lo que subes en «Entrega y revisión docente»</p><ul>{arch}</ul></div>' if archivos else '')
            + '</div>')


def escribir_js():
    usados = {p[2] for r in R.values() for p in r['pasos']} | {'upload'}
    datos = {k: {'completa': v['completa'], 'veredicto': v['veredicto'], 'pasos': [list(p) for p in v['pasos']],
                 'archivos': [list(a) for a in v['archivos']], 'cuenta': list(cuenta(v)),
                 'enunciado': ENUNCIADO[k][0], 'formato': ENUNCIADO[k][1], 'noSubes': NO_SUBES[k], 'usa': USA[k]} for k, v in R.items()}
    usados |= {h['ico'] for h in HERRAMIENTAS.values()}
    js = ('/* Generado por datos/recorridos.py: no editar a mano. El recorrido de cada entrega (pedido del 09-12-2026). */\n'
          'window.RECORRIDOS = ' + json.dumps(datos, ensure_ascii=False, indent=1) + ';\n'
          'window.RECORRIDOS_LUGAR = ' + json.dumps(LUGAR, ensure_ascii=False) + ';\n'
          'window.RECORRIDOS_HERRAMIENTAS = ' + json.dumps(HERRAMIENTAS, ensure_ascii=False, indent=1) + ';\n'
          'window.RECORRIDOS_SIEMPRE_NO = ' + json.dumps(SIEMPRE_NO, ensure_ascii=False) + ';\n'
          'window.RECORRIDOS_HTML = ' + json.dumps({k: {'recorrido': html_recorrido(k, archivos=False), 'subes': html_subes(k),
              'herramientas': html_herramientas(k), 'tira': html_tira(k)} for k in R}, ensure_ascii=False) + ';\n'
          'window.RECORRIDOS_ICONOS = ' + json.dumps({n: svg(n) for n in usados}, ensure_ascii=False) + ';\n')
    (RAIZ / 'plantillas' / 'recorridos.js').write_text(js, encoding='utf-8')


if __name__ == '__main__':
    escribir_js()
    print('plantillas/recorridos.js escrito')
