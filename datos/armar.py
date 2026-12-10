# -*- coding: utf-8 -*-
"""Arma clase-3/index.html: taller 3 del curso «IA generativa para entornos laborales» (módulos 4 y 5,
aprendizajes esperados 13 a 19), 4 horas, lunes 14-12-2026, 18:00 a 22:00.

Uso (desde clase-3):  python datos/armar.py

Estructura aprobada el 09-12-2026: la de la clase 2, con menos láminas. La lámina de interacción del inicio y las
cuatro de hacks van vacías (solo su título y su número): se llenan después.
Las láminas comunes (bienvenida, portada, equipo, ¿dónde estamos?, salas, receso, gracias) salen de la clase 2
(datos/base-clase2.html, copia de clase-2/index.html al 09-12) con sus textos cambiados aquí.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
BASE = (AQUI / 'base-clase2.html').read_text(encoding='utf-8')
SECS = re.findall(r'<section class="slide.*?</section>', BASE, flags=re.S)
POR_TITULO = {re.search(r'data-titulo="([^"]+)"', s).group(1): s for s in SECS}

PLANTILLAS_URL = 'plantillas/'          # relativo: funciona en local y en Vercel
PLANTILLAS_TXT = 'esta presentación → /plantillas'   # se cambia por el dominio cuando se publique
AULA = 'https://formacion.empoderatech.com/course/view.php?id=2'

B = {
    'ap': 'Apertura',
    'm4t1': 'M4 · Tema 1 · Ecosistema multimedia con IA',
    'm4t2': 'M4 · Tema 2 · Imágenes y gráficos',
    'm4t3': 'M4 · Tema 3 · Audio y música',
    'm4t4': 'M4 · Tema 4 · Clips y video breve',
    's1': 'Salas 1 · Entregas del módulo 4',
    'p1': 'Plenaria 1',
    'rec': 'Receso',
    'm5t1': 'M5 · Tema 1 · Potencial de automatización',
    'm5t2': 'M5 · Tema 2 · Flujos simples con IA',
    'm5t3': 'M5 · Tema 3 · Supervisión humana y riesgos',
    's2': 'Salas 2 · Entregas del módulo 5',
    'p2': 'Plenaria 2',
    'ci': 'Cierre',
}
PLAN = [
    {"bloque": B['ap'], "min": 10},
    {"bloque": B['m4t1'], "min": 9, "corto": "M4 · Tema 1"},
    {"bloque": B['m4t2'], "min": 9, "color": "p2", "corto": "M4 · Tema 2"},
    {"bloque": B['m4t3'], "min": 9, "color": "p4", "corto": "M4 · Tema 3"},
    {"bloque": B['m4t4'], "min": 9, "color": "p2", "corto": "M4 · Tema 4"},
    {"bloque": B['s1'], "min": 70, "color": "p3", "tipo": "actividad", "corto": "Salas 1"},
    {"bloque": B['p1'], "min": 4, "color": "p3", "corto": "Plenaria"},
    {"bloque": B['rec'], "min": 20, "tipo": "receso", "corto": "Receso"},
    {"bloque": B['m5t1'], "min": 9, "corto": "M5 · Tema 1"},
    {"bloque": B['m5t2'], "min": 9, "color": "p2", "corto": "M5 · Tema 2"},
    {"bloque": B['m5t3'], "min": 9, "color": "p4", "corto": "M5 · Tema 3"},
    {"bloque": B['s2'], "min": 63, "color": "p3", "tipo": "actividad", "corto": "Salas 2"},
    {"bloque": B['p2'], "min": 4, "color": "p3", "corto": "Plenaria"},
    {"bloque": B['ci'], "min": 6},
]
assert sum(p['min'] for p in PLAN) == 240, sum(p['min'] for p in PLAN)

# ------------------------------------------------------------------ logos (svg en img/logos o monograma)
H = {
    'gemini': ('Gemini', 'https://gemini.google.com/app', 'googlegemini', '#A98BE0', ''),
    'canva': ('Canva', 'https://www.canva.com', None, '#00C4CC', 'Ca'),
    'designer': ('Designer', 'https://designer.microsoft.com', None, '#2B88D8', 'De'),
    'eleven': ('ElevenLabs', 'https://elevenlabs.io', None, '#E8E8E8', '11'),
    'capcut': ('CapCut', 'https://www.capcut.com', None, '#F2F2F2', 'Cc'),
    'flow': ('Flow', 'https://labs.google/fx/tools/flow', None, '#5B9BF8', 'Fl'),
    'make': ('Make', 'https://www.make.com', None, '#A259FF', 'Mk'),
    'chatgpt': ('ChatGPT', 'https://chatgpt.com', None, '#10A37F', 'GPT'),
    'sheets': ('Hojas de cálculo', 'https://sheets.google.com', 'googlesheets', '#34A853', ''),
    'gmail': ('Gmail', 'https://mail.google.com', 'gmail', '#EA4335', ''),
    'docs': ('Documentos', 'https://docs.google.com', 'googledocs', '#5B9BF8', ''),
}


def logo(k):
    n, url, svg, color, mono = H[k]
    marca = (f'<span class="lg-ic"><img src="img/logos/{svg}.svg" alt=""></span>' if svg
             else f'<span class="lg-mono" aria-hidden="true">{mono}</span>')
    return (f'<a class="lg" href="{url}" target="_blank" rel="noopener" style="--c:{color}" '
            f'title="Abrir {n}">{marca}<span class="lg-n">{n}</span></a>')


def ico(n):
    return f'<svg class="i"><use href="#i-{n}"/></svg>'


def notas(*ps):
    return '<aside class="notas">' + ''.join(f'<p>{p}</p>' for p in ps) + '</aside>'


def cab(kicker, titulo):
    return (f'<header class="cab"><p class="kicker anim">{kicker}</p>'
            f'<h1 class="anim" style="--d:1">{titulo}</h1></header>')


def fuente(txt):
    return f'<p class="fuente">Fuentes: {txt}</p>'


# ------------------------------------------------------------------ las siete entregas (textos del aula)
# (id, módulo, tema, nombre del tema, práctica evaluada, ícono, qué hacer, qué entregar, criterios 45/45/10, tips)
ACT = [
    ('4-1', 4, 1, 'Ecosistema multimedia con IA', 'La ficha de una pieza de tu cargo', 'scan-eye',
     ['Elige una pieza visual o sonora de tu cargo: qué tipo es, para quién y dónde se verá o escuchará.',
      'Compara dos herramientas gratuitas en una tabla: tipo de pieza que producen, licencia de lo generado y un riesgo.',
      'Lee los términos de la que más te sirva: qué permite y qué prohíbe su plan gratuito, con la fecha en que los leíste.',
      'Tu elección en dos líneas: con cuál te quedas, por qué y qué cuidarás para usarla bien.'],
     'Una ficha de <b>1 página</b>, en <b>PDF o Word</b>: la tabla que compara dos herramientas (tipo de pieza, licencia y riesgo), '
     'lo que permite y prohíbe la elegida con su fecha, y tu elección con su uso ético en dos líneas.',
     ['Compara las dos herramientas con los mismos tres puntos.', 'Cita lo que permite y lo que prohíbe la licencia, con fecha.',
      'Sin nombres, RUT, montos ni documentos reales.'],
     ['Busca «términos», «condiciones de uso» o «licencia» al pie de la página de la herramienta.',
      '«Personal y no comercial» no cubre una pieza de la empresa, aunque no se venda.',
      'Anota la fecha: los planes gratuitos cambian.']),
    ('4-2', 4, 2, 'Imágenes y gráficos', 'Una pieza para una campaña de tu área', 'image',
     ['Escribe el mensaje de tu campaña interna en no más de seis palabras.',
      'En Gemini, arma el prompt con sujeto, contexto, estilo y formato vertical, y genera tres versiones cambiando un solo detalle.',
      'Revisa cada versión: quién hace la acción, quién mira, diversidad, texto mal escrito y elementos sin sentido. Corrige y elige una.',
      'En Canva, compón el afiche con el mensaje como título grande y buen contraste.'],
     'La <b>imagen o afiche</b> en <b>PNG, JPG o PDF</b>, y en la misma entrega una <b>nota de tres líneas</b>: '
     'el mensaje, el prompt final y el sesgo o defecto que corregiste.',
     ['El mensaje es lo primero que se ve, se lee bien y la imagen lo apoya.',
      'La nota nombra un sesgo o defecto concreto y la pieza final ya no lo tiene.',
      'Sin datos reales ni la cara de un colega sin su permiso.'],
     ['Cambia un solo detalle por versión: así sabes qué produjo el cambio.',
      'Pide la imagen sin texto y escribe el mensaje en Canva: la IA suele escribir mal las letras.',
      'Míralo en chico, como se verá en el celular o de lejos en el diario mural.']),
    ('4-3', 4, 3, 'Audio y música', 'La locución de un aviso de tu trabajo', 'mic',
     ['Elige un aviso de tu cargo que funcione mejor escuchado que leído: quién lo escuchará, dónde y para qué.',
      'Escribe el guion para el oído, de 20 a 40 segundos, y genera la locución en ElevenLabs con una voz prediseñada.',
      'Genera una pista en Eleven Music (o en Canva) y júntalas en CapCut, con la música baja bajo la voz.',
      'Revisa las condiciones de uso de la voz y de la música, y escribe la nota.'],
     '<b>Un solo audio</b> de <b>20 a 40 segundos</b>, en <b>MP3 o M4A</b>, con locución y pista juntas, y una <b>nota de tres líneas</b>: '
     'la herramienta y el uso, los derechos de la voz y la música, y el consentimiento.',
     ['Se escuchan la locución y la pista, la voz se entiende completa y calzan con el uso.',
      'La nota revisa las condiciones de la voz y de la música, y dice si hay una voz real y con qué consentimiento.',
      'Sin nombres, RUT, montos ni documentos reales.'],
     ['Oraciones cortas, una idea por oración y los números como se dicen.',
      'Escucha la locución completa: lo que se lee mal se corrige en el texto, no en el audio.',
      'Si publicas lo hecho con el plan gratuito de ElevenLabs, va «elevenlabs.io» en el título.']),
    ('4-4', 4, 4, 'Clips y video breve', 'Un clip de 60 segundos para tu equipo', 'video',
     ['Escribe con Gemini un guion por secuencias: apertura, puntos clave, llamado a la acción y cierre, con texto, imagen y duración.',
      'Genera imágenes en Gemini, la voz en ElevenLabs y la música en Eleven Music. Puedes reutilizar las de los temas 2 y 3.',
      'Monta el clip en CapCut o Canva y ajústalo a 60 segundos sin acelerar la voz. Exporta en MP4.',
      'Completa la ficha de uso ético: herramientas con su plan, licencias de cada recurso y consentimiento.'],
     'El <b>clip en MP4</b> de <b>60 segundos</b> (se acepta de 55 a 65) y su <b>ficha de uso ético</b> de <b>media página</b> en '
     '<b>PDF o Word</b>. Si el clip pesa más de lo que admite el aula, súbelo a Drive o a YouTube «no listado» y pega el enlace.',
     ['Dura de 55 a 65 segundos e integra guion, voz, música e imagen, con apertura, puntos clave, llamado a la acción y cierre.',
      'La ficha trae herramientas con su plan, licencias y consentimiento de todos los recursos del clip.',
      'Sin datos reales ni la cara o la voz de un colega sin su consentimiento.'],
     ['Cronometra la locución antes de montar: ella manda la duración.',
      'Una sola idea por secuencia; el llamado a la acción, dicho y escrito en pantalla.',
      'Con imágenes fijas basta: el movimiento de Flow es opcional.']),
    ('5-1', 5, 1, 'Potencial de automatización', 'La matriz de tu propio cargo', 'table',
     ['Elige 3 tareas de tu cargo que se repiten, siguen reglas y trabajan con información. Escríbelas con verbo y objeto.',
      'Para cada una, responde sí o no a las 3 preguntas de impacto y a las 3 de riesgo. Dos o tres «sí» = alto.',
      'Arma la matriz: una fila por tarea con su impacto, su riesgo y su cuadrante.',
      'Debajo, 2 líneas: qué tarea va primero, con su cuadrante, una razón de impacto y otra de riesgo.'],
     'Una <b>matriz con 3 tareas</b> de tu cargo, con impacto, riesgo y cuadrante, y <b>2 líneas</b> que justifican cuál va primero. '
     '<b>1 página</b>, en <b>PDF o Word</b>.',
     ['3 tareas de tu cargo, con verbo y objeto, que se repiten, siguen reglas y usan información.',
      'Cada tarea con impacto, riesgo y cuadrante coherente, y 2 líneas con una razón de impacto y otra de riesgo.',
      'Sin nombres, RUT, montos ni documentos reales.'],
     ['«Registrar facturas» sirve; «administración» no: es un área, no una tarea.',
      'Lo que va primero suele estar en «Empieza aquí»: impacto alto y riesgo bajo.',
      'Esta tarea es la que automatizas en el tema 2.']),
    ('5-2', 5, 2, 'Flujos simples con IA', 'Un flujo para una tarea de tu cargo', 'workflow',
     ['Elige una tarea de tu cargo que se repita (puede ser la que priorizaste en la matriz).',
      'Diséñala en una tabla de 3 a 5 pasos, con lo que recibe y entrega cada uno: uno con IA y otro con correo, planilla o calendario.',
      'Constrúyela y hazla correr: Make en el computador; en el celular, acciones programadas de Gemini o tareas programadas de ChatGPT. Toma 2 capturas.',
      'Pruébala con un caso pensado para que falle, ubica el paso, corrige la causa y repite la prueba.'],
     'Una <b>tabla de 3 a 5 pasos</b>, <b>2 capturas</b> (el flujo armado y un resultado) y <b>una falla corregida</b>: qué probaste, '
     'qué falló, en qué paso, qué cambiaste y cómo salió. <b>1 a 2 páginas</b>, en <b>PDF o Word</b>.',
     ['De 3 a 5 pasos con lo que recibe y entrega cada uno; las capturas muestran el flujo y una ejecución.',
      'Describes la prueba, la falla, el paso, el cambio y el resultado al repetir.',
      'Tabla y capturas solo con datos inventados.'],
     ['Conecta solo tu cuenta de práctica y lee qué permisos pide antes de aceptar.',
      'Un caso casi vacío es la mejor prueba: muestra si la IA inventa.',
      'Si nada funciona en tu plan gratuito, pregunta en el foro del módulo antes de entregar.']),
    ('5-3', 5, 3, 'Supervisión humana y riesgos', 'Supervisión y contingencia para tu flujo', 'shield-check',
     ['Usa tu flujo del tema 2 o el de Rosa. Arma una tabla con una fila por paso: qué puede salir mal, tipo de riesgo y si es bajo o alto.',
      'A cada riesgo alto, un punto de control: dónde revisa una persona y quién es responsable.',
      'Plan de contingencia en seis respuestas: cómo lo notas, cómo lo detienes, cómo sigues a mano, cómo recuperas, a quién avisas y quién decide.',
      'Debajo, 2 líneas: qué errores detendrían tus controles y si valen el tiempo que piden.'],
     'Una <b>tabla de puntos de control</b> según el riesgo, un <b>plan de contingencia</b> y <b>2 líneas</b> sobre el efecto de los '
     'controles. <b>1 página</b>, en <b>PDF o Word</b>.',
     ['Cada paso cubierto; cada riesgo alto con su control y su responsable; 2 líneas sobre el efecto.',
      'Plan con acciones concretas para las seis preguntas.', 'Solo datos inventados; responsables con su cargo.'],
     ['Lo que sale hacia otras personas se revisa antes de salir.',
      '«El equipo» o «el sistema» no son responsables: nombra un cargo.',
      'Seguir a mano significa sin la herramienta que falló.']),
]


# ------------------------------------------------------------------ láminas reutilizadas de la clase 2
def reusar(titulo, cambios=(), regex=()):
    s = POR_TITULO[titulo]
    for a, b in cambios:
        assert a in s, (titulo, a[:60])
        s = s.replace(a, b)
    for a, b in regex:
        s2 = re.sub(a, b, s, flags=re.S)
        assert s2 != s, (titulo, a[:60])
        s = s2
    return s


def bienvenida():
    return reusar('Bienvenida', [
        ('Taller 2 · Redactar e investigar con IA', 'Taller 3 · Crear contenido y automatizar con IA'),
        ('Lunes 7 de diciembre · 18:00 a 22:00', 'Lunes 14 de diciembre · 18:00 a 22:00'),
    ], [(r'\s*<button type="button" class="v3-noticias.*?</button>', ''),
        (r'\s*<template id="pop-noticias">.*?</template>', '')])


def portada():
    return reusar('Portada', [
        ('Taller 2 · Módulos 2 y 3', 'Taller 3 · Módulos 4 y 5'),
        ('Redactar e investigar con IA', 'Crear contenido y automatizar con IA'),
        ('Textos, presentaciones, planillas e informes con IA, revisados antes de usarlos',
         'Imágenes, audio, clips y flujos con IA, con licencias claras y una persona que revisa'),
    ], [(r'<aside class="notas">.*?</aside>', notas(
        'Bienvenida. Avisa que la sesión se graba y para qué se usa la grabación.',
        'Hoy son 4 horas: los siete temas de los módulos 4 y 5, y sus siete entregas en el aula. Pide que tengan el chat a mano.',
        '<b>Logo:</b> al llegar a la portada se enciende solo. Para dar la bienvenida, haz clic en el logo de arriba o en el del '
        'video (o presiona E).'))])


def equipo():
    return POR_TITULO['El equipo del taller']


def interaccion():
    return f'''<section class="slide vacia" data-titulo="Actividad de interacción" data-parte="{B['ap']}">
  {cab('Apertura', 'Actividad de interacción')}
  <div class="vacio crece" aria-hidden="true"></div>
  {notas('Lámina reservada para la actividad de interacción del inicio. Por definir.')}
</section>'''


def donde():
    temas = ''.join(f'<li class="hoy"><span class="tema-n">{m}.{t}</span><p>{n}</p></li>'
                    for (_, m, t, n, *_r) in ACT)
    return reusar('¿Dónde estamos?', [
        ('<li class="activo"><span class="mod-n">2</span><p>Comunicación y redacción profesional</p><span class="aqui">Hoy</span></li>',
         '<li><span class="mod-n">2</span><p>Comunicación y redacción profesional</p></li>'),
        ('<li class="activo"><span class="mod-n">3</span><p>Investigación y análisis de información</p><span class="aqui">Hoy</span></li>',
         '<li><span class="mod-n">3</span><p>Investigación y análisis de información</p></li>'),
        ('<li><span class="mod-n">4</span><p>Contenido visual, sonoro y audiovisual</p></li>',
         '<li class="activo"><span class="mod-n">4</span><p>Contenido visual, sonoro y audiovisual</p><span class="aqui">Hoy</span></li>'),
        ('<li><span class="mod-n">5</span><p>Automatización de tareas repetitivas</p></li>',
         '<li class="activo"><span class="mod-n">5</span><p>Automatización de tareas repetitivas</p><span class="aqui">Hoy</span></li>'),
        ('Hoy · Módulos 2 y 3', 'Hoy · Módulos 4 y 5'),
        ('Comunicar e investigar con IA', 'Crear contenido y automatizar con IA'),
        ('¿Puede la IA ayudarte a escribir mejor, y no solo más rápido? ¿Y cómo sabes qué fuente creerle?',
         '¿De quién son la voz, la música y las imágenes que genera? ¿Y en qué paso tiene que revisar una persona?'),
    ], [(r'<ul class="temas temas-8">.*?</ul>', f'<ul class="temas temas-8">{temas}</ul>'),
        (r'<aside class="notas">.*?</aside>', notas(
            '<b>El curso en un vistazo:</b> clic en un módulo (o 1 a 6; Enter pasa al siguiente). En los módulos 4 y 5 (hoy), '
            'cada tema trae su imagen, qué se hace, sus herramientas y su entrega; un clic en el tema lleva a su portadilla.',
            'Dilo en simple: seis módulos y 22 aprendizajes esperados, una entrega por cada uno. Los talleres 1 y 2 vieron los '
            'módulos 1 a 3; hoy, los módulos 4 y 5: siete temas y siete entregas. El taller 4 es el módulo 6, el proyecto final.'))])


def ruta():
    def est(c, parte, h3, bloques, items, ini, d):
        lis = ''.join(f'<li>{x}</li>' for x in items)
        return f'''<article class="estacion {c} anim" style="--d:{d}">
      <span class="punto" aria-hidden="true"></span>
      <p class="est-parte">{parte}</p>
      <h3>{h3}</h3>
      <p class="est-min">{ico('clock')}<span data-min="{' + '.join(bloques)}">min</span></p>
      <ol class="est-lista" style="--ini:{ini}">{lis}</ol>
    </article>'''
    m4 = [B[k] for k in ('m4t1', 'm4t2', 'm4t3', 'm4t4', 's1', 'p1')]
    m5 = [B[k] for k in ('m5t1', 'm5t2', 'm5t3', 's2', 'p2')]
    return f'''<section class="slide" data-titulo="La ruta de hoy" data-parte="{B['ap']}">
  <header class="cab"><p class="kicker">Índice · Los puntos que vamos a abordar</p><h1>La ruta de hoy</h1></header>
  <div class="ruta ruta-6 crece" style="--n:5">
    <div class="ruta-linea no-pptx" aria-hidden="true"></div>
    {est('c1', 'Apertura', 'Bienvenida', [B['ap']], ['Equipo y método'], 1, 1).replace('<ol class="est-lista" style="--ini:1"><li>Equipo y método</li></ol>', '<ol class="est-lista"><li>Equipo y método</li></ol>')}
    {est('c2', 'Primera parte', 'Módulo 4', m4, ['Ecosistema multimedia', 'Imágenes y gráficos', 'Audio y música', 'Clips de 60 segundos', 'Sala y plenaria'], 1, 2)}
    <article class="estacion pausa anim" style="--d:3">
      <span class="punto" aria-hidden="true"></span>
      <p class="est-parte">Receso</p>
      <h3>Pausa</h3>
      <p class="est-min">{ico('coffee')}<span data-min="{B['rec']}">20 min</span></p>
    </article>
    {est('c3', 'Segunda parte', 'Módulo 5', m5, ['Qué automatizar', 'Flujos simples', 'Supervisión humana', 'Sala y plenaria'], 6, 4)}
    {est('c4', 'Cierre', 'Lo que nos llevamos', [B['ci']], ['Encargo para el taller 4'], 10, 5)}
  </div>
  {notas('Recorre la ruta en un minuto: primero el módulo 4 (cuatro temas y una sala de 70 minutos), receso de 20, después '
         'el módulo 5 (tres temas y una sala de una hora) y el cierre.')}
</section>'''


def siete():
    def tarjeta(a, d):
        i, m, t, _n, titulo, ic, *_ = a
        fra = ' fra' if t % 2 == 0 else ''
        return (f'<article class="card obj ent8 anim" style="--d:{d}"><span class="ico{fra}">{ico(ic)}</span>'
                f'<p class="num no-pptx" aria-hidden="true">{t}</p><p class="txt">{titulo}</p><p class="tema-de">Tema {t}</p></article>')
    m4 = ''.join(tarjeta(a, k + 1) for k, a in enumerate(ACT[:4]))
    m5 = ''.join(tarjeta(a, k + 5) for k, a in enumerate(ACT[4:]))
    return f'''<section class="slide" data-titulo="Hoy trabajaremos en 7 actividades" data-parte="{B['ap']}">
  <header class="cab"><p class="kicker">Apertura · La dinámica de hoy</p><h1>Hoy trabajaremos en 7 actividades</h1></header>
  <div class="ocho crece">
    <p class="ocho-mod anim">Módulo 4</p>
    <div class="grid-4">{m4}</div>
    <p class="ocho-mod m3 anim" style="--d:5">Módulo 5</p>
    <div class="grid-4 de-3">{m5}</div>
  </div>
  <div class="banda anim" style="--d:9"><span class="ico-b">🔁</span><p><b>Cada actividad:</b> abres su plantilla guiada → sigues los pasos con el prompt listo → descargas y subes a «Entrega y revisión docente» de su tema.</p></div>
  <div class="chat anim" style="--d:10">{ico('message-circle')}<span>¿Cuál crees que te va a costar más? Escríbela en el chat.</span></div>
  {notas('Son las siete prácticas evaluadas de los módulos 4 y 5, con su nombre en el aula. Reglas de siempre: rúbrica de tres '
         'criterios (45, 45 y 10 %), nota y comentario en hasta 3 días hábiles, se aprueba con 60 puntos; con datos reales queda '
         'en 0 y se reenvía.',
         'Idea que une el módulo 4: <b>una campaña, cuatro piezas</b>. Cada persona elige un mensaje para su equipo y lo usa en la '
         'ficha, el afiche, el audio y el clip; el clip reutiliza el afiche y el audio. El módulo 5 sigue igual: la tarea de la '
         'matriz es la del flujo, y el flujo es el que se controla en el tema 3.',
         'Cada actividad se explica en detalle en la lámina «Misión», justo antes de su sala.')}
</section>'''


def seccion(clave, num, kicker, titulo, pregunta, img, logos_k, extra=''):
    flotas = ''.join(f'<span class="v3-flota" style="--k:{k}">{logo(x)}</span>' for k, x in enumerate(logos_k))
    return f'''<section class="slide seccion v3-sec {extra}" data-titulo="{titulo}" data-parte="{B[clave]}" data-pie="no">
  <img class="fondo-img v3-sec-img" src="img/{img}" alt="">
  <div class="v3-sec-velo" aria-hidden="true"></div>
  <div class="v3-aurora no-pptx" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="sec-cont">
    <p class="sec-num v3-num no-pptx anim" aria-hidden="true">{num:02d}</p>
    <div class="sec-txt">
      <p class="kicker anim" style="--d:1">{kicker}</p>
      <h1 class="titulo-xl anim" style="--d:2">{titulo}</h1>
      <p class="lead sec-pregunta anim" style="--d:3">{pregunta}</p><p class="ps-chat sec-chat anim" style="--d:4">{ico('message-circle')}<span>Responde en el chat</span></p>
    </div>
  </div>
  <div class="v3-flotas">{flotas}</div>
  {notas('<b>Abre con la pregunta:</b> que respondan en el chat; lee dos o tres respuestas y conversa un par de minutos antes de explicar.',
         'Los logos de la derecha abren las herramientas del tema.')}
</section>'''


def hack(n, clave, tema):
    return f'''<section class="slide vacia" data-titulo="Hack {n}" data-parte="{B[clave]}">
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack {n} de 4</span> {tema}</p><h1 class="anim" style="--d:1">Hack {n}</h1></header>
  <div class="vacio crece" aria-hidden="true"></div>
  {notas(f'Lámina reservada para el hack {n} ({tema}). Por definir.')}
</section>'''


# ------------------------------------------------------------------ contenido · módulo 4
def m4_herramientas():
    filas = [
        ('🖼️ Imagen o afiche', 'Gemini · Canva · Designer', 'Designer: licencia <b>personal y no comercial</b>: no cubre una pieza de la empresa.'),
        ('🎙️ Voz', 'ElevenLabs · Voz con IA de Canva', 'ElevenLabs gratis: <b>sin licencia comercial</b>; al publicar, «elevenlabs.io» en el título.'),
        ('🎵 Música', 'Eleven Music · Canva', 'Al publicar con el plan gratuito, «Eleven Music» en el título.'),
        ('🎬 Clip', 'CapCut · Canva · Flow', 'Cada recurso del clip trae su propia licencia: anótalas todas.'),
    ]
    tr = ''.join(f'<tr><td><p class="tp-n">{a}</p></td><td>{b}</td><td class="ej">{c}</td></tr>' for a, b, c in filas)
    return f'''<section class="slide" data-titulo="Elige por pieza, licencia y riesgo" data-parte="{B['m4t1']}">
  {cab('Módulo 4 · Tema 1 · Ecosistema multimedia', 'Primero la pieza; después, la licencia')}
  <table class="tabla anim" style="--d:2">
    <thead><tr><th>Tipo de pieza</th><th>Herramientas gratuitas</th><th>Qué revisar en sus términos</th></tr></thead>
    <tbody>{tr}</tbody>
  </table>
  <div class="banda anim" style="--d:3"><span class="ico-b">💡</span><p><b>Tres preguntas a los términos:</b> ¿de quién es el resultado? ¿qué uso permite? ¿qué prohíbe? Y anota la fecha.</p></div>
  {fuente('Microsoft (s. f.), «Preguntas frecuentes sobre Microsoft Designer»; ElevenLabs (s. f.), «Can I publish the content I generate on the platform?».')}
  {notas('Orden de la elección: tipo de pieza (imagen, audio o video), para quién y dónde se verá; después la licencia de lo '
         'generado; al final, un riesgo. Es la tabla que piden en la ficha de la actividad 1.',
         'Caso del aula (Camila, campaña de reciclaje): Designer es gratis, pero su licencia es personal y no comercial; un afiche '
         'que pone la empresa en su oficina no es uso personal aunque no se venda. ElevenLabs gratis sirve para la reunión '
         'interna, pero si el audio se publica va «elevenlabs.io» o «11.ai» en el título.',
         'Los planes gratuitos cambian: por eso la fecha en que se leyeron los términos es parte de la entrega.')}
</section>'''


def giro(ic, frente, dorso, d):
    return (f'<button type="button" class="giro anim" style="--d:{d}"><span class="giro-int">'
            f'<span class="cara frente"><span class="giro-ico">{ic}</span><span class="giro-t">{frente}</span>'
            f'<span class="giro-pista">{ico("repeat")}Clic para girar</span></span>'
            f'<span class="cara dorso"><span class="giro-t">{frente}</span><span class="giro-d">{dorso}</span></span>'
            f'</span></button>')


def m4_sepuede():
    return f'''<section class="slide" data-titulo="¿Se puede o no se puede?" data-parte="{B['m4t1']}">
  <header class="cab"><p class="kicker">Interactivo · Responde «se puede» o «no se puede» en el chat antes de que gire</p><h1>¿Se puede o no se puede?</h1></header>
  <div class="grid-3 crece">
    {giro('🖼️', 'Hacer el afiche de la oficina en Designer, porque es gratis', '<b>No.</b> Su licencia es personal y no comercial: una pieza que pone la empresa no es uso personal, aunque no se venda.', 1)}
    {giro('♻️', 'Cambiarle el color a un ícono con licencia CC BY-ND', '<b>No.</b> ND es «sin derivadas»: no se puede modificar la obra. Úsalo tal cual o busca otro.', 2)}
    {giro('🎙️', 'Clonar la voz de la gerenta con audios de reuniones', '<b>No sin su consentimiento</b> explícito e informado, por escrito. Usa una voz prediseñada o la tuya.', 3)}
  </div>
  {fuente('Creative Commons (s. f.), «About CC licenses»; Microsoft (s. f.), «Preguntas frecuentes sobre Microsoft Designer»; ElevenLabs (2026), «Prohibited use policy».')}
  {notas('Lee cada tarjeta, pide «se puede» o «no se puede» en el chat y gírala cuando lleguen respuestas. Son los tres casos de '
         'Camila en las prácticas del aula.',
         'Cierra: la regla no es «gratis = libre». Cada herramienta y cada recurso trae condiciones que hay que leer.')}
</section>'''


def m4_imagen():
    return f'''<section class="slide" data-titulo="Del prompt al afiche" data-parte="{B['m4t2']}">
  {cab('Módulo 4 · Tema 2 · Imágenes y gráficos', 'Del prompt al afiche, en cuatro pasos')}
  <div class="etapas de-4 crece">
    <article class="card etapa anim" style="--d:2"><p class="etapa-n">1</p><h3>Mensaje</h3><p class="mono">«Apaga la luz al salir»: seis palabras como máximo.</p></article>
    <div class="etapa-flecha no-pptx" aria-hidden="true"></div>
    <article class="card etapa anim" style="--d:3"><p class="etapa-n">2</p><h3>Prompt</h3><p class="mono">Sujeto + contexto + estilo + formato vertical. Tres versiones: un detalle distinto en cada una.</p></article>
    <div class="etapa-flecha no-pptx" aria-hidden="true"></div>
    <article class="card etapa anim" style="--d:4"><p class="etapa-n">3</p><h3>Revisión</h3><p class="mono">¿Quién hace la acción y quién mira? ¿Hay diversidad? ¿Texto mal escrito o algo sin sentido?</p></article>
    <div class="etapa-flecha no-pptx" aria-hidden="true"></div>
    <article class="card etapa clave anim" style="--d:5"><p class="etapa-n">4</p><h3>Canva</h3><p class="mono">El mensaje como título grande y con buen contraste.</p><p class="etapa-nota">👉 Tu actividad 2</p></article>
  </div>
  {fuente('Google (2026), «Guía de atributos de imágenes y mensajes (Vertex AI)»; Canva (s. f.), «Comprender el uso de la IA».')}
  {notas('Muestra en vivo en Gemini un prompt con las cuatro partes, por ejemplo: «Ilustración plana de una oficina al '
         'atardecer, una persona apaga la luz de la sala al salir, colores cálidos, formato vertical 4:5, sin texto». Cambia '
         'un solo detalle (el estilo, el encuadre o quién hace la acción) y compara.',
         'Paso 3: es el criterio de 45 % de la rúbrica. Busca sesgos (siempre la misma persona hace la tarea, otro tipo de '
         'persona solo mira) y defectos (letras inventadas, manos raras, objetos sin sentido). Se corrige cambiando el prompt '
         'o editando solo esa zona, y se anota en la nota de tres líneas.',
         'Pedir la imagen sin texto y poner el mensaje en Canva evita las letras mal escritas.')}
</section>'''


def m4_audio():
    return f'''<section class="slide" data-titulo="Escribe para el oído" data-parte="{B['m4t3']}">
  {cab('Módulo 4 · Tema 3 · Audio y música', 'Escribe para el oído, no para el ojo')}
  <div class="grid-2 sino crece">
    <article class="card no anim" style="--d:2">
      <div class="sino-cab"><span class="ico fra">{ico('eye')}</span><h2>Para leer</h2></div>
      <p class="mono">«En nuestra organización, el cuidado del medioambiente es un valor fundamental que todos debemos compartir día a día.»</p>
    </article>
    <article class="card si anim" style="--d:3">
      <div class="sino-cab"><span class="ico">{ico('headphones')}</span><h2>Para escuchar</h2></div>
      <p class="mono">«¿Sabías que casi todo el papel de la oficina se recicla? El contenedor azul está junto a la impresora.»</p>
    </article>
  </div>
  <div class="banda anim" style="--d:4"><span class="ico-b">🎚️</span><p><b>Voz prediseñada o la tuya.</b> La voz de otra persona, solo con su consentimiento por escrito. La música, baja bajo la voz.</p></div>
  {fuente('ElevenLabs (2026), «Prohibited use policy»; ElevenLabs (s. f.), «Can I publish the content I generate on the platform?».')}
  {notas('Lee en voz alta las dos frases: la primera es la apertura que Gemini le dio a Camila en el caso del aula; se entiende '
         'leída, pero cuesta decirla y escucharla. La segunda: oraciones cortas, una idea por oración, una pregunta para '
         'enganchar y un dato concreto.',
         'Para la actividad 3: guion de 20 a 40 segundos, locución en ElevenLabs con una voz prediseñada, pista en Eleven Music '
         'o Canva, y CapCut para juntar las dos con la música baja. La nota de tres líneas revisa los derechos de la voz y de la '
         'música, y el consentimiento.',
         'Si se publica lo hecho con el plan gratuito, va «elevenlabs.io» o «11.ai» en el título, y «Eleven Music» si es música.')}
</section>'''


def m4_clip():
    return f'''<section class="slide" data-titulo="Un clip de 60 segundos" data-parte="{B['m4t4']}">
  {cab('Módulo 4 · Tema 4 · Clips y video breve', 'Un clip de 60 segundos, en cuatro tramos')}
  <div class="etapas de-4 crece">
    <article class="card etapa anim" style="--d:2"><p class="etapa-n">1</p><h3>Apertura · ~10 s</h3><p class="mono">Una pregunta o un dato que se entiende al escucharlo una vez.</p></article>
    <div class="etapa-flecha no-pptx" aria-hidden="true"></div>
    <article class="card etapa anim" style="--d:3"><p class="etapa-n">2</p><h3>Puntos clave · ~30 s</h3><p class="mono">De dos a cuatro secuencias, una idea por secuencia.</p></article>
    <div class="etapa-flecha no-pptx" aria-hidden="true"></div>
    <article class="card etapa anim" style="--d:4"><p class="etapa-n">3</p><h3>Llamado a la acción · ~12 s</h3><p class="mono">Qué hacer, dicho y escrito en pantalla.</p></article>
    <div class="etapa-flecha no-pptx" aria-hidden="true"></div>
    <article class="card etapa clave anim" style="--d:5"><p class="etapa-n">4</p><h3>Cierre · ~8 s</h3><p class="mono">El mensaje de la campaña.</p><p class="etapa-nota">👉 Tu actividad 4</p></article>
  </div>
  <div class="banda anim" style="--d:6"><span class="ico-b">🧾</span><p><b>Ficha de uso ético:</b> cada herramienta con su plan, la licencia de cada recurso y el consentimiento (o «no aparecen personas ni voces reales»).</p></div>
  {fuente('OMPI (2024), «IA generativa: cómo abordar la propiedad intelectual»; Universidad Simón Bolívar (s. f.), «Guía para la creación de videos educativos».')}
  {notas('Los segundos son una guía, no una regla: lo que se pide es que sumen 60 (se acepta de 55 a 65). Se cronometra la '
         'locución antes de montar y no se acelera la voz para que quepa.',
         'El clip reutiliza lo que ya hicieron: el afiche (tema 2) como imagen y el audio (tema 3) como base de la locución. '
         'Basta con imágenes fijas; el movimiento con Flow es opcional.',
         'Si el MP4 pesa más de lo que admite el aula, se sube a Drive o a YouTube como «no listado» y se pega el enlace.')}
</section>'''


# ------------------------------------------------------------------ contenido · módulo 5
def m5_matriz():
    cuad = [('Empieza aquí', 'Impacto alto · riesgo bajo', 'si', '🚀'), ('Con supervisión', 'Impacto alto · riesgo alto', '', '👀'),
            ('Si sobra tiempo', 'Impacto bajo · riesgo bajo', '', '🕒'), ('No automatices', 'Impacto bajo · riesgo alto', 'no', '⛔')]
    tarjetas = ''.join(f'<article class="card cuad {c} anim" style="--d:{k + 3}"><span class="idea-ico">{e}</span>'
                       f'<h3>{t}</h3><p>{d}</p></article>' for k, (t, d, c, e) in enumerate(cuad))
    return f'''<section class="slide" data-titulo="¿Qué automatizo primero?" data-parte="{B['m5t1']}">
  {cab('Módulo 5 · Tema 1 · Potencial de automatización', '¿Qué automatizo primero?')}
  <div class="dos-col crece" style="--cols:minmax(0,.9fr) minmax(0,1.1fr);--gap:30px;--alinea:center">
    <div class="preguntas6 anim" style="--d:2">
      <p class="mini-et">Impacto · tres preguntas</p>
      <ul class="lista"><li>¿Se repite cada día o cada semana?</li><li>¿Me quita tiempo para algo más valioso?</li><li>¿Mejora algo para otras personas?</li></ul>
      <p class="mini-et">Riesgo · tres preguntas</p>
      <ul class="lista"><li>¿Usa datos personales o confidenciales?</li><li>Si sale mal, ¿afecta a una persona, a dinero o a un plazo?</li><li>¿Sería difícil notar el error a tiempo?</li></ul>
    </div>
    <div class="grid-2 matriz">{tarjetas}</div>
  </div>
  <div class="banda anim" style="--d:7"><span class="ico-b">✅</span><p><b>Dos o tres «sí» = alto.</b> Sirven las tareas que se repiten, siguen reglas y trabajan con información.</p></div>
  {fuente('University of Bath (s. f.), «Automation standards for Microsoft Power Automate».')}
  {notas('Pide una tarea en el chat («registrar facturas», «agendar reuniones», «responder la misma consulta») y pásala en vivo '
         'por las seis preguntas. Ubícala en el cuadrante.',
         'Es la actividad 5: tres tareas de su cargo, su impacto y su riesgo, su cuadrante y dos líneas sobre cuál va primero, '
         'con una razón de impacto y otra de riesgo. La que va primero es la que automatizan en el tema 2.')}
</section>'''


def m5_flujo():
    pasos = [('clock', 'Se inicia', 'Todos los días a las 16:00.'), ('table', 'Lee la planilla', 'Nombre, correo y hora de cada persona.'),
             ('sparkles', 'La IA redacta', 'Un mensaje por fila.'), ('mail', 'Se envía', 'Un correo a cada uno.')]
    li = ''.join(f'<li class="h4-paso{" fin" if k == 3 else ""}"><span class="h4-n">{k + 1}</span><span class="h4-ico">{ico(i)}</span>'
                 f'<div><p class="h4-t">{t}</p><p class="h4-d">{d}</p></div></li>' for k, (i, t, d) in enumerate(pasos))
    return f'''<section class="slide" data-titulo="Un flujo de 3 a 5 pasos" data-parte="{B['m5t2']}">
  {cab('Módulo 5 · Tema 2 · Flujos simples con IA', 'Un flujo: cada paso recibe algo y entrega algo')}
  <div class="dos-col crece" style="--cols:minmax(0,1.1fr) minmax(0,.9fr);--gap:30px;--alinea:center">
    <ol class="h4-flujo anim" style="--d:2">{li}</ol>
    <div class="anim" style="--d:3">
      <p class="mini-et">Dónde se arma</p>
      <div class="lg-fila">{logo('make')}{logo('gemini')}{logo('chatgpt')}</div>
      <p class="mono">Make en el computador · acciones programadas de Gemini o tareas programadas de ChatGPT en el celular.</p>
    </div>
  </div>
  <div class="banda anim" style="--d:4"><span class="ico-b">🧪</span><p><b>Pruébalo para que falle:</b> una fila casi vacía muestra si la IA inventa. Ubica el paso, corrige y repite.</p></div>
  {fuente('Make (s. f.), «Pricing»; Zapier (2026), «Send data between steps by mapping fields».')}
  {notas('Es el flujo de Rosa, la secretaria del centro médico del aula: recordatorios de hora. Muestra en vivo un flujo '
         'parecido en Make o una acción programada de Gemini.',
         'Para la actividad 6: tabla de 3 a 5 pasos con lo que recibe y entrega cada uno, al menos un paso con IA y otro con '
         'correo, planilla o calendario; dos capturas (el flujo armado y un resultado) y una falla corregida.',
         'Recuerda: conectar solo la cuenta de práctica y leer los permisos que pide. Si en su empresa hay una herramienta de '
         'automatización, preguntar antes a la jefatura.')}
</section>'''


def m5_control():
    return f'''<section class="slide" data-titulo="¿Dónde revisa una persona?" data-parte="{B['m5t3']}">
  {cab('Módulo 5 · Tema 3 · Supervisión humana · Vota en el chat', 'En el flujo de Rosa, ¿dónde pondrías el control?')}
  <article class="card contra-reloj votacion crece anim" style="--d:2" data-segundos="20">
    <div class="opciones">
      <button type="button" class="opcion"><span class="op-l">A</span><span class="op-t">Al final del día, revisando los correos ya enviados.</span></button>
      <button type="button" class="opcion" data-correcta><span class="op-l">B</span><span class="op-t">Entre «la IA redacta» y «se envía»: una persona aprueba antes de que salga.</span></button>
      <button type="button" class="opcion"><span class="op-l">C</span><span class="op-t">En ninguna parte: si la planilla está bien, el flujo está bien.</span></button>
    </div>
    <div class="respuesta" hidden><p class="veredicto-chip chip-si">La B</p><p class="explica">Lo que sale hacia otras personas se revisa antes de salir. Un error en la planilla se repite en cada correo.</p></div>
  </article>
  {fuente('NIST (2024), «AI risk management framework: Generative AI profile»; Grupo independiente de expertos de alto nivel sobre IA (2019), «Directrices éticas para una IA fiable».')}
  {notas('Inicia el reloj (clic o T) y pide que voten A, B o C. Marca la que eligió la mayoría.',
         'Explica el error en cadena: si la planilla trae una hora mal escrita, la IA la copia en el recordatorio y el correo la '
         'envía a todos. La A llega tarde (ya salió); la C confía en un solo punto.',
         'Para la actividad 7: una fila por paso con qué puede salir mal, tipo de riesgo (error en cadena, privacidad o sesgo) y '
         'si es bajo o alto; cada riesgo alto con su control y su responsable.')}
</section>'''


def m5_contingencia():
    seis = [('🔔', 'Cómo lo notas'), ('⏸️', 'Cómo lo detienes'), ('✍️', 'Cómo sigues a mano'),
            ('♻️', 'Cómo recuperas lo que falló'), ('📣', 'A quién avisas'), ('🧑‍⚖️', 'Qué persona decide')]
    t = ''.join(f'<article class="card idea anim" style="--d:{k + 2}"><span class="idea-ico">{e}</span><p><b>{x}</b></p></article>'
                for k, (e, x) in enumerate(seis))
    return f'''<section class="slide" data-titulo="Si el flujo falla" data-parte="{B['m5t3']}">
  {cab('Módulo 5 · Tema 3 · Plan de contingencia', 'Si el flujo falla: seis respuestas')}
  <div class="grid-3 crece">{t}</div>
  <div class="banda anim" style="--d:8"><span class="ico-b">⚠️</span><p><b>Seguir a mano es sin la herramienta que falló.</b> Y quien decide es una persona con cargo, no «el equipo» ni «el sistema».</p></div>
  {fuente('NIST (2024), «AI risk management framework: Generative AI profile».')}
  {notas('Pide que respondan en el chat, para el flujo de Rosa, la pregunta 3: ¿cómo siguen los recordatorios mañana si el '
         'flujo se cae? (Por ejemplo: la secretaria llama a los pacientes de la planilla impresa.)',
         'Son las seis respuestas cortas del plan de contingencia de la actividad 7. Debajo de la tabla van dos líneas sobre el '
         'efecto de los controles: qué errores detendrían y si valen el tiempo que piden.')}
</section>'''


# ------------------------------------------------------------------ salas
def mision(mod, acts, clave, minutos):
    def tarjeta(a, d):
        i, m, t, n, titulo, ic, hacer, entregar, crit, tips = a
        resumen = ''.join(f'<li>{x}</li>' for x in hacer[:2])
        return (f'<article class="card tarjeta-ico mis4 v3-mis-b anim" style="--d:{d}" role="button" tabindex="0" data-popup="act-{i}" '
                f'aria-label="Actividad {t}: {titulo}. Abrir qué hacer, qué entregar y dónde se sube"><span class="pipe-ico">{ico(ic)}</span>'
                f'<p class="mis4-n">Actividad {t}</p><h3>{titulo}</h3><ul><li>{hacer[0].split(":")[0].split(".")[0]}.</li></ul>'
                f'<span class="v3-mis-ver">{ico("mouse-pointer-click")}Abrir la actividad</span></article>')

    def pop(a, k):
        i, m, t, n, titulo, ic, hacer, entregar, crit, tips = a
        pasos = ''.join(f'<li>{x}</li>' for x in hacer)
        crs = ''.join(f'<span class="act-cr"><b>{p} %</b>{c}</span>' for p, c in zip((45, 45, 10), crit))
        tp = ''.join(f'<li>{x}</li>' for x in tips)
        return f'''<template id="pop-act-{i}"><div class="pop-ancho pa">
    <p class="kicker">Actividad {k} de 7 · Módulo {m} · Tema {t} · {n}</p>
    <h3>{titulo}</h3>
    <ol class="pa-pasos">
      <li><p class="pa-et"><b>1</b>Qué hacer</p><ol class="pa-lista">{pasos}</ol>
        <a class="btn sec" href="{PLANTILLAS_URL}entrega-m{m}-{t}.html" target="_blank" rel="noopener">{ico('pen-line')}<span>Abrir la plantilla guiada</span></a></li>
      <li><p class="pa-et"><b>2</b>Qué entregar</p><p class="pa-txt">{entregar}</p><div class="act-crs"><p class="mini-et">Cómo se evalúa · se aprueba con 60 puntos</p>{crs}</div><div class="pa-tips"><p class="mini-et">Tips</p><ul>{tp}</ul></div></li>
      <li><p class="pa-et"><b>3</b>Dónde se sube</p><p class="pa-ruta">Módulo {m} → Tema {t} → «Entrega y revisión docente»</p><p class="pa-txt">Ahí: «Agregar entrega» → adjunta tu archivo → «Guardar cambios». Con datos reales queda en 0 puntos y se reenvía.</p></li>
    </ol>
  </div></template>'''
    base = 0 if mod == 4 else 4
    cards = ''.join(tarjeta(a, k + 1) for k, a in enumerate(acts))
    pops = ''.join(pop(a, base + k + 1) for k, a in enumerate(acts))
    grid = 'grid-4' if len(acts) == 4 else 'grid-3'
    por = minutos // len(acts)
    return f'''<section class="slide v3-mis" data-titulo="Misión: entregas del módulo {mod}" data-parte="{B[clave]}">
  <header class="cab"><p class="kicker">Salas · Módulo {mod} · {len(acts)} actividades, una por tema · Clic en cada una</p><h1>Misión: tus {'cuatro' if len(acts) == 4 else 'tres'} entregas del módulo {mod}</h1></header>
  <div class="{grid} crece">
    {cards}
  </div>
  <div class="mis4-pie anim" style="--d:5">
    <p>{ico('clock')}<span>{minutos} minutos: unos {por} por actividad</span></p>
    <div class="acciones"><a class="btn" href="{AULA}" target="_blank" rel="noopener">{ico('graduation-cap')}<span>Abrir el aula</span></a><a class="btn sec" href="https://gemini.google.com/app" target="_blank" rel="noopener"><img class="btn-logo" src="img/gemini.svg" alt=""><span>Abrir Gemini</span></a></div>
  </div>
  <p class="mis4-roles">En la sala: una persona facilita, otra comparte su avance y otra revisa con la rúbrica.</p>
  {pops}
  {notas('Clic en cada tarjeta: se abre qué hacer (los pasos del aula), qué entregar (formato y extensión), cómo se evalúa, '
         'tips y dónde se sube. Recórrelas todas antes de abrir las salas.',
         'Módulo 4: la misma campaña en las cuatro piezas; el clip reutiliza el afiche y el audio.' if mod == 4 else
         'Módulo 5: la tarea de la matriz es la del flujo, y el flujo es el que se controla en la actividad 7. Quien no logre '
         'armar el flujo puede hacer la actividad 7 con el flujo de Rosa.')}
</section>'''


def abre(mod, acts, clave):
    bot = ''.join(f'<a class="btn{" sec" if k % 2 else ""}" href="{PLANTILLAS_URL}entrega-m{a[1]}-{a[2]}.html" target="_blank" rel="noopener">{ico("pen-line")}<span>Actividad {a[2]}</span></a>'
                  for k, a in enumerate(acts))
    return f'''<section class="slide" data-titulo="Abre tus plantillas: módulo {mod}" data-parte="{B[clave]}">
  <div class="abre">
    <div class="col">
      <p class="kicker anim">Salas · Entregas del módulo {mod}</p>
      <h1 class="titulo-xl anim" style="--d:1">Abre tus plantillas</h1>
      <p class="lead anim" style="--d:2">Cada una dice <b>qué pide la actividad, cómo se entrega y cómo se evalúa</b>, con tips, un ejemplo y el prompt listo.</p>
      <a class="url-grande anim" style="--d:2" href="{PLANTILLAS_URL}" target="_blank" rel="noopener">{ico('link')}<span>{PLANTILLAS_TXT}</span></a>
      <p class="ds-pasos anim" style="--d:3">Se suben en el aula: <b>Módulo {mod} → su tema → «Entrega y revisión docente»</b> → «Agregar entrega» → «Guardar cambios».</p>
      <div class="acciones anim" style="--d:3">{bot}</div>
    </div>
  </div>
  {notas('Muestra una plantilla en vivo: el primer paso «Lo que pide esta actividad» (requisitos, formato, rúbrica y tips), el '
         'ejemplo en gris, los datos de prueba, el prompt con «Copiar y abrir Gemini», la cuenta regresiva y la descarga en '
         'Word o PDF. Lo que escriben queda solo en su navegador.',
         'En el módulo 4 la plantilla arma el documento que acompaña a la pieza (la ficha, la nota de tres líneas, la ficha de '
         'uso ético): la imagen, el audio y el clip se hacen en sus herramientas y se suben junto con el documento.' if mod == 4 else
         'En el módulo 5 la plantilla arma el documento completo de cada entrega; las capturas del flujo se pegan en el Word '
         'descargado.')}
</section>'''


def trabajar(mod, acts, clave, cuenta):
    ent = ''.join(f'<div class="de-ent"><p class="de-t"><span>{a[2]}</span>{a[4]}</p></div>' for a in acts)
    por = cuenta // len(acts)
    return f'''<section class="slide" data-titulo="A trabajar: módulo {mod}" data-parte="{B[clave]}">
  <div class="dos-col crece" style="--cols:minmax(0,1fr) 470px;--gap:44px;--alinea:center">
    <div class="col">
      <p class="kicker anim">Salas · Entregas del módulo {mod}</p>
      <h1 class="anim" style="--d:1">A trabajar: módulo {mod}</h1>
      <div class="dos-ent cuatro-ent anim" style="--d:2">{ent}</div>
      <div class="chat anim" style="--d:3">{ico('message-circle')}<span>Unos {por} minutos por actividad. ¿Te trabaste? Escribe en el chat.</span></div>
    </div>
    <div class="cuenta anim" style="--d:2" data-minutos="{cuenta}" data-rotulo="Entregas del módulo {mod}" data-sonido></div>
  </div>
  {notas(f'Abre las salas e inicia la cuenta de {cuenta} minutos (clic o tecla T). Pasa por las salas.',
         f'Avisa por difusión cada {por} minutos para pasar a la siguiente actividad. Lo que no alcancen a terminar se termina '
         'y se sube durante la semana.' + (' Si el clip no alcanza, que dejen listo el guion por secuencias y lo monten en casa.' if mod == 4 else ''))}
</section>'''


def plenaria(mod, clave, preguntas):
    t = ''.join(f'<article class="card tarjeta-q anim" style="--d:{k + 1}"><span class="tq-ico">{e}</span><p>{q}</p></article>'
                for k, (e, q) in enumerate(preguntas))
    grid = 'grid-2' if len(preguntas) == 4 else 'grid-3'
    return f'''<section class="slide" data-titulo="Plenaria: módulo {mod}" data-parte="{B[clave]}">
  <header class="cab"><p class="kicker">Plenaria · Entregas del módulo {mod}</p><h1>¿Qué descubrió tu sala?</h1></header>
  <div class="{grid} crece">{t}</div>
  {notas('Pide dos o tres voluntarios que compartan pantalla. Repite con tus palabras lo que dijo cada uno y conéctalo con la rúbrica.')}
</section>'''


def receso():
    return reusar('Receso', [('Al volver: investigar, contrastar, informar y cuidar los datos',
                              'Al volver: qué automatizar, un flujo simple y quién lo revisa')],
                  [(r'<aside class="notas">.*?</aside>', notas(
                      'Inicia la cuenta (clic o tecla T), di que vuelven a las 20:20 y deja esta lámina a la vista. Para la '
                      'segunda parte conviene tener abierto un computador: Make se arma mejor ahí.'))])


def llevamos():
    return f'''<section class="slide p3" data-titulo="Lo que nos llevamos" data-parte="{B['ci']}">
  <header class="cab"><p class="kicker">Cierre</p><h1>Lo que nos llevamos</h1></header>
  <div class="grid-3 crece">
    <article class="card idea anim" style="--d:1"><span class="idea-ico">📜</span><p><b>Gratis no es libre:</b> lee la licencia y anota la fecha.</p></article>
    <article class="card idea anim" style="--d:2"><span class="idea-ico">🎬</span><p><b>Una campaña, cuatro piezas:</b> mensaje claro, sin sesgos y con consentimiento.</p></article>
    <article class="card idea anim" style="--d:3"><span class="idea-ico">🧑‍⚖️</span><p><b>Automatiza lo que se repite</b> y deja a una persona donde sale algo hacia otros.</p></article>
  </div>
  <div class="ticket anim" style="--d:4"><span class="ticket-ico">📝</span><div><p class="ticket-et">Encargo para el próximo taller · anótalo</p><p class="ticket-q">Termina y sube tus siete entregas. El taller 4 (módulo 6) parte con esta pregunta: ¿qué tarea de tu cargo mejorarías con IA en tu proyecto final?</p></div></div>
  {notas('Di la fecha límite para subir las entregas (por confirmar con la coordinación). El encargo no va al chat: que cada '
         'persona lo anote. El taller 4 parte con esa pregunta: el diagnóstico del proyecto del módulo 6 sale de la matriz y '
         'del flujo de hoy.')}
</section>'''


def gracias():
    return reusar('¡Muchas gracias!', [
        ('Hoy escribiste, calculaste e investigaste con IA. <b>Mañana, en tu trabajo.</b>',
         'Hoy creaste piezas y automatizaste una tarea con IA. <b>Mañana, en tu trabajo.</b>'),
        ('Nos vemos el lunes 14 de diciembre, 18:00 · Taller 3: módulos 4 y 5', 'Nos vemos en el taller 4 · Módulo 6: tu proyecto'),
    ], [(r'<aside class="notas">.*?</aside>', notas(
        'Agradece y recuerda subir las siete actividades al aula. Confirma la fecha del taller 4. Pide el emoji de despedida y '
        'lee algunos en voz alta.'))])


REFS = [
    'Canva. (s. f.). <i>Comprender el uso de la IA</i>. https://www.canva.com/es_es/help/ai-access/',
    'Creative Commons. (s. f.). <i>About CC licenses</i>. https://creativecommons.org/share-your-work/cclicenses/',
    'ElevenLabs. (s. f.). <i>Can I publish the content I generate on the platform?</i> https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform',
    'ElevenLabs. (2026, 9 de octubre). <i>Prohibited use policy</i>. https://elevenlabs.io/use-policy',
    'Google. (2026, 23 de octubre). <i>Guía de atributos de imágenes y mensajes (Vertex AI)</i>. Google Cloud. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide?hl=es-419',
    'Grupo independiente de expertos de alto nivel sobre inteligencia artificial. (2019). <i>Directrices éticas para una IA fiable</i>. Comisión Europea. https://ec.europa.eu/newsroom/dae/document.cfm?doc_id=60423',
    'Make. (s. f.). <i>Pricing</i>. https://www.make.com/pricing',
    'Microsoft. (s. f.). <i>Preguntas frecuentes sobre Microsoft Designer</i>. Microsoft Support. https://support.microsoft.com/en-us/designer/frequently-asked-questions-about-microsoft-designer',
    'National Institute of Standards and Technology. (2024). <i>Artificial intelligence risk management framework: Generative artificial intelligence profile (NIST AI 600-1)</i>. https://doi.org/10.6028/NIST.AI.600-1',
    'OMPI. (2024). <i>IA generativa: cómo abordar la propiedad intelectual (RN2024-8ES)</i>. https://doi.org/10.34667/tind.49471',
    'Universidad Simón Bolívar. (s. f.). <i>Guía para la creación de videos educativos</i>. https://unisimon.edu.co/showimagen/v/Comunicaciones/20200925103940_0.pdf',
    'University of Bath. (s. f.). <i>Automation standards for Microsoft Power Automate</i>. https://bath.ac.uk/guides/automation-standards-for-microsoft-power-automate',
    'Zapier. (2026, 18 de junio). <i>Send data between steps by mapping fields</i>. Zapier Help Center. https://help.zapier.com/hc/en-us/articles/8496343026701',
]


def referencias():
    def li(r):
        return '<li>' + re.sub(r'(https?://\S+)', r'<a href="\1" target="_blank" rel="noopener">\1</a>', r) + '</li>'
    mitad = (len(REFS) + 1) // 2
    out = []
    for k, parte in enumerate((REFS[:mitad], REFS[mitad:]), 1):
        out.append(f'''<section class="slide" data-titulo="Referencias ({k} de 2)" data-parte="{B['ci']}">
  <header class="cab"><p class="kicker">Referencias · APA 7</p><h1>Referencias ({k} de 2)</h1></header>
  <ol class="refs crece">{''.join(li(r) for r in parte)}</ol>
  {notas('Fuentes citadas en las láminas, las mismas de las prácticas del aula.')}
</section>''')
    return out


# ------------------------------------------------------------------ armado
def laminas():
    m4, m5 = ACT[:4], ACT[4:]
    return [
        bienvenida(), portada(), equipo(), interaccion(), donde(), ruta(), siete(),
        # Módulo 4
        seccion('m4t1', 1, 'Módulo 4 · Tema 1', 'Ecosistema multimedia con IA', '¿Con qué herramienta harías un afiche para tu oficina?',
                'banner-modulo-4.jpg', ['gemini', 'canva', 'designer', 'eleven']),
        m4_herramientas(), m4_sepuede(),
        seccion('m4t2', 2, 'Módulo 4 · Tema 2', 'Imágenes y gráficos', '¿Qué necesita recordar tu equipo este mes?',
                'banner-modulo-4.jpg', ['gemini', 'canva'], 'v3-sec-prompt'),
        m4_imagen(), hack(1, 'm4t2', 'Módulo 4 · Tema 2'),
        seccion('m4t3', 3, 'Módulo 4 · Tema 3', 'Audio y música', '¿Qué aviso de tu trabajo se entiende mejor escuchado que leído?',
                'banner-modulo-4.jpg', ['eleven', 'canva', 'capcut'], 'v3-sec-negra'),
        m4_audio(),
        seccion('m4t4', 4, 'Módulo 4 · Tema 4', 'Clips y video breve', '¿Qué le contarías a tu equipo en un minuto?',
                'banner-modulo-4.jpg', ['gemini', 'eleven', 'capcut', 'flow']),
        m4_clip(), hack(2, 'm4t4', 'Módulo 4 · Tema 4'),
        mision(4, m4, 's1', 70), abre(4, m4, 's1'), trabajar(4, m4, 's1', 66),
        plenaria(4, 'p1', [('📜', '¿Qué descubriste al leer una licencia?'), ('🖼️', '¿Qué sesgo o defecto corregiste?'),
                           ('🎙️', '¿Cómo cambió tu aviso al escribirlo para el oído?'), ('🎬', '¿Qué fue lo más difícil de tu clip?')]),
        receso(),
        # Módulo 5
        seccion('m5t1', 5, 'Módulo 5 · Tema 1', 'Potencial de automatización', '¿Qué tarea repites tanto que te gustaría no volver a hacer?',
                'banner-modulo-5.jpg', ['docs', 'sheets']),
        m5_matriz(),
        seccion('m5t2', 6, 'Módulo 5 · Tema 2', 'Flujos simples con IA', '¿Qué haces siempre en los mismos pasos?',
                'banner-modulo-5.jpg', ['make', 'gemini', 'chatgpt', 'sheets'], 'v3-sec-celdas'),
        m5_flujo(), hack(3, 'm5t2', 'Módulo 5 · Tema 2'),
        seccion('m5t3', 7, 'Módulo 5 · Tema 3', 'Supervisión humana y riesgos', '¿Qué no dejarías nunca que una máquina envíe sola?',
                'banner-modulo-5.jpg', ['make', 'gmail'], 'v3-sec-negra'),
        m5_control(), m5_contingencia(), hack(4, 'm5t3', 'Módulo 5 · Tema 3'),
        mision(5, m5, 's2', 63), abre(5, m5, 's2'), trabajar(5, m5, 's2', 60),
        plenaria(5, 'p2', [('🧮', '¿Qué tarea quedó en «Empieza aquí»?'), ('🧪', '¿Qué falla encontraste en tu flujo?'),
                           ('🧑‍⚖️', '¿Dónde pusiste a una persona a revisar?')]),
        llevamos(), gracias(), *referencias(),
    ]


def cabecera():
    css = ['marca', 'motor', 'clase', 'reparos', 'equipo', 'experiencias', 'clase2', 'exp-curso', 'exp-portada', 'v3',
           'rendimiento', 'clase3']
    js = ['motor', 'experiencias', 'exp-curso', 'exp-portada', 'v3']
    enlaces = '\n'.join(f'<link rel="stylesheet" href="css/{c}.css">' for c in css)
    scripts = '\n'.join(f'<script src="js/{j}.js" defer></script>' for j in js)
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Crear contenido y automatizar con IA · Taller 3 · Módulos 4 y 5</title>
<meta name="description" content="Taller 3 del curso Inteligencia artificial (IA) generativa para entornos laborales (módulos 4 y 5, Empoderatech): imágenes, audio y clips con IA con licencias claras; qué automatizar, flujos simples y supervisión humana, con las siete prácticas evaluadas del aula.">
<meta name="theme-color" content="#00060F">
<meta property="og:title" content="Crear contenido y automatizar con IA · Taller 3">
<meta property="og:description" content="Taller 3 · Módulos 4 y 5 · Empoderatech">
<meta property="og:image" content="img/og.jpg">
<link rel="icon" href="img/etech-isotipo.svg" type="image/svg+xml">
<link rel="preload" href="fonts/varela-round-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/montserrat-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
{enlaces}
{scripts}
</head>'''


def config():
    cfg = {'id': 'taller-3-modulos-4-5', 'titulo': 'Crear contenido y automatizar con IA · Taller 3',
           'pie': {'logo': 'img/etech-logo-blanco.svg', 'alt': 'Empoderatech',
                   'texto': 'IA generativa para entornos laborales · Módulos 4 y 5'},
           'plan': PLAN}
    cuerpo = json.dumps(cfg, ensure_ascii=False, indent=2)
    cuerpo = re.sub(r'\{\s+("bloque"[^{}]*?)\s+\}', lambda m: '{' + re.sub(r'\s*\n\s*', ' ', m.group(1)) + '}', cuerpo)
    return f'<script type="application/json" id="config-clase">\n{cuerpo}\n</script>'


def main():
    ls = laminas()
    i = BASE.index('<main')
    abre_main = BASE[i:BASE.index('\n', BASE.index('<div class="escenario"', i)) + 1]
    abre_main = abre_main.replace('redactar e investigar con IA, taller 2', 'crear contenido y automatizar con IA, taller 3')
    cola = BASE[BASE.rindex('</section>') + len('</section>'):]
    cola = re.sub(r'<!--ICONOS-->.*?<!--/ICONOS-->', '<!--ICONOS--><!--/ICONOS-->', cola, flags=re.S)
    cola = re.sub(r'<!-- Íconos que usan las experiencias.*?-->\n', '', cola)
    extra = sorted(set(re.findall(r'#i-([a-z0-9-]+)', (RAIZ / 'js' / 'exp-curso.js').read_text(encoding='utf-8'))))
    comentario = '<!-- Íconos que usan las experiencias desde su JavaScript: ' + ' '.join(f'<use href="#i-{x}"/>' for x in extra) + ' -->\n'
    body = f'''<body>
<!-- Taller 3 del curso «IA generativa para entornos laborales» (módulos 4 y 5, aprendizajes esperados 13 a 19), 4 horas.
     Se arma con datos/armar.py (no editar a mano lo que sale de ahí). -->
{config()}

{abre_main}
{chr(10).join(chr(10) + s for s in ls)}
{cola.replace('<svg width="0"', comentario + '<svg width="0"', 1)}'''
    html = cabecera() + '\n' + body
    (RAIZ / 'index.html').write_text(html, encoding='utf-8')
    print(f'index.html armado: {len(re.findall(r"<section class=.slide", html))} láminas')
    iconos = Path.home() / '.claude' / 'skills' / 'presentacion-web-clase' / 'scripts' / 'iconos.py'
    r = subprocess.run([sys.executable, str(iconos), str(RAIZ)], capture_output=True, text=True, encoding='utf-8')
    print(((r.stdout or '') + (r.stderr or '')).strip()[:400])


if __name__ == '__main__':
    main()
