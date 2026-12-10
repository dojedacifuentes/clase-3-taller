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

sys.path.insert(0, str(Path(__file__).resolve().parent))
import t3
import recorridos as RC  # noqa: E402
import hacks as H  # noqa: E402

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
BASE = (AQUI / 'base-clase2.html').read_text(encoding='utf-8')
SECS = re.findall(r'<section class="slide.*?</section>', BASE, flags=re.S)
POR_TITULO = {re.search(r'data-titulo="([^"]+)"', s).group(1): s for s in SECS}

PLANTILLAS_URL = 'plantillas/'          # relativo: funciona en local y en Vercel
PLANTILLAS_TXT = 'clase-3-taller.vercel.app/plantillas'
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


def noticias():
    """Noticias de la semana (10-12-2026, segunda versión pedida: sin Gemini Neon; los sitios de Gemini Notebook y el
    estudio de AXA sobre los riesgos; imágenes llamativas, poco texto y tarjetas de formas distintas)."""
    N = [
        ('riesgo', 'Estudio · Nov. 2026', 'Para los expertos, la IA ya es el riesgo n.º 1',
         'nv-riesgo.jpg', '<span class="nv-stat"><b>#1</b><small>riesgo emergente<br>según 4 345 expertos</small></span>'
         '<span class="nv-rank"><i style="--w:100%">1.º · IA y macrodatos</i><i style="--w:82%">Cambio climático · ahora detrás</i></span>',
         ['El informe <b>Future Risks 2026 de AXA</b> consultó a 4 345 especialistas de 62 países y a 24 000 personas de 19 países. '
          'Por primera vez, los expertos pusieron <b>la IA y los macrodatos en el primer lugar</b>, por delante del cambio climático. '
          'En la gente, el clima sigue primero, pero la IA saltó del séptimo al segundo lugar.',
          'El 65 % de los expertos y el 67 % de la gente dicen sentirse vulnerables ante la IA en su vida diaria; solo el 9 % de los '
          'expertos cree que las autoridades están preparadas.',
          'El temor más extremo también crece: en Estados Unidos, el 73 % dice estar preocupado de que la IA llegue a amenazar la '
          'supervivencia humana (Quinnipiac, oct. 2026), aunque le preocupa más el mal uso humano (52 %) que la IA autónoma (33 %).',
          '<b>Para el taller:</b> por eso el módulo 5 termina en supervisión humana: el riesgo cotidiano no es una máquina rebelde, es '
          'un flujo que nadie revisa.'],
         'AXA (2026), Future Risks Report 2026, vía EbankingNews (09-11-2026) y KCH FM (04-11-2026); Quinnipiac University Poll (oct. 2026), vía Yahoo News.'),
        ('notebook', 'Nov. 2026 · Google', 'Tus documentos ahora se vuelven un sitio web',
         'nv-notebook.jpg', '',
         ['NotebookLM pasó a llamarse <b>Gemini Notebook</b> y ahora arma un <b>sitio interactivo</b> a partir de tus fuentes: PDF, '
          'páginas web u hojas de cálculo. Se le pide en el chat («hazme un sitio…») y queda guardado en el Estudio, listo para abrir '
          'o compartir; cada cambio crea una versión nueva.',
          '<b>Para el taller:</b> de la minuta al sitio en minutos. Revisa cada dato contra la fuente antes de compartir: el sitio se ve '
          'pulido aunque tenga un error.'],
         'Geeky Gadgets (2026), «Gemini Notebook: How to build a website from your sources»; Creators Toolbox (2026), «NotebookLM can turn your sources into a shareable website».'),
        ('minis', '09-12 · Google Cloud', 'Agentes con correo propio y un jefe humano',
         'nv-minis.jpg', '',
         ['El agente de Gemini llega a empresas de todo tamaño. Sus «minis» tienen <b>correo propio, una insignia visible, un dueño '
          'humano y acceso mínimo</b>, y piden aprobación antes de lo sensible. Entre los primeros clientes aparece Accenture.',
          'Un caso de Deloitte: el agente encuentra los pedidos en el correo y arma la presentación; el consultor la revisa y la envía. '
          '«Antes me tomaba un par de horas; ahora, menos de 30 minutos».',
          '<b>Para el taller:</b> es el módulo 5 completo: automatizar con un punto de control y un registro.'],
         'Google Cloud (2026), «Scaling the Gemini agent for every business», correo del 09-12-2026.'),
        ('riemann', '04-12 · MIT Tech. Review', 'Una IA ayudó con la hipótesis de Riemann',
         'nv-riemann.jpg', '',
         ['Un matemático usó Claude para avanzar en el problema abierto más famoso de la matemática. Timothy Gowers lo llamó «un '
          'momento asombroso en la historia de la matemática».',
          '<b>Para el trabajo:</b> la misma capacidad de razonar es la que hoy ordena, resume y revisa documentos.'],
         'Heaven, W. D. (2026), «AI has helped crack the No. 1 problem in math. What now?», MIT Technology Review, 04-12-2026.'),
    ]
    tarj = ''
    pops = ''
    for k, (cl, fecha, tit, img, extra, mas, fte) in enumerate(N):
        tarj += (f'<div role="button" tabindex="0" class="nv-card nv-{cl} anim" style="--d:{2 + k}" data-popup="nv-{cl}" aria-label="{tit}. Leer más">'
                 f'<img class="nv-img" src="img/{img}" alt="" loading="lazy"><span class="nv-velo"></span>'
                 f'<div class="nv-pie"><p class="nv-fecha">{fecha}</p><h3>{tit}</h3>{extra}<span class="nv-mas">Leer más →</span></div></div>')
        pops += (f'<template id="pop-nv-{cl}"><div class="pop-prof nv-pop"><img src="img/{img}" alt=""><p class="kicker">{fecha}</p><h2>{tit}</h2>'
                 + ''.join(f'<p>{p}</p>' for p in mas) + f'<p class="pt-fte">{fte}</p></div></template>')
    return f'''<section class="slide nv nv2" data-titulo="Noticias de la semana" data-parte="{B['ap']}">
  {cab('Apertura · Lo nuevo en IA', 'Noticias de la semana')}
  <div class="nv-bento crece">{tarj}</div>
  {pops}
  {fuente('AXA, Future Risks Report 2026; Google (2026), Gemini Notebook; Google Cloud (09-12-2026); MIT Technology Review (04-12-2026).')}
  {notas('Pregunta al abrir: «¿cuál de estas cuatro les cambia algo en su trabajo?». Que respondan en el chat con una palabra.',
         'La grande es para conversar: ¿les da miedo la IA? Los expertos la ponen primera entre los riesgos emergentes; el temor extremo (la supervivencia) también crece, pero el riesgo cotidiano es un flujo sin revisión: lo veremos en el módulo 5.',
         'Cada tarjeta abre el detalle con su fuente. Revisa el día del taller si hay algo más reciente.')}
</section>'''


def videos_entrega():
    """Pedido del 10-12-2026: «es lo primero que quiero que vean los alumnos»: el video de EMPO de cada entrega (cómo se
    sube y cómo se lee ese trabajo), antes de todo lo demás. Los videos se cargan solo al abrirlos (preload none)."""
    def tarjeta(a, d):
        i, m, t, n, titulo = a[:5]
        return (f'<button type="button" class="ve-card anim" style="--d:{d}" data-popup="ve-{i}" aria-label="Ver el video de la actividad {i}: {titulo}">'
                f'<span class="ve-img"><img src="video/tutorial-m{m}-{t}.jpg" alt="" loading="lazy"><span class="ve-play">{ico("play")}</span></span>'
                f'<span class="ve-n">M{m} · Actividad {t}</span><span class="ve-t">{titulo}</span></button>')
    def pop(src, kick, tit):
        return (f'<div class="pop-ancho"><p class="kicker">{kick}</p><h3>{tit}</h3>'
                f'<video class="tut-v" src="video/{src}.mp4" poster="video/{src}.jpg" controls autoplay playsinline preload="none"></video></div>')
    m4 = ''.join(tarjeta(a, 3 + k) for k, a in enumerate(ACT[:4]))
    m5 = ''.join(tarjeta(a, 4 + k) for k, a in enumerate(ACT[4:]))
    pops = ''.join(f'<template id="pop-ve-{a[0]}">{pop(f"tutorial-m{a[1]}-{a[2]}", f"Video de EMPO · Módulo {a[1]} · Actividad {a[2]}", a[4])}</template>' for a in ACT)
    pops += f'<template id="pop-ve-base">{pop("tutorial-base", "Video de EMPO · Para todas las entregas", "Cómo subir tu entrega al aula")}</template>'
    return f'''<section class="slide ve" data-titulo="Antes de empezar: cómo se entrega cada trabajo" data-parte="{B['ap']}">
  <header class="cab"><p class="kicker anim">Antes de empezar · Míralo una vez y vuelve cuando lo necesites</p><h1 class="anim" style="--d:1">¿Qué hago y cómo lo subo?</h1></header>
  <div class="ve-cuerpo crece">
    <button type="button" class="ve-base anim" style="--d:2" data-popup="ve-base" aria-label="Ver el video base: cómo subir tu entrega al aula">
      <span class="ve-img"><img src="video/tutorial-base.jpg" alt="" loading="lazy"><span class="ve-play">{ico("play")}</span></span>
      <span class="ve-n">Para las 7 entregas · 1 min</span><span class="ve-t">Cómo subir tu entrega al aula</span>
      <span class="ve-pasos"><span><b>1</b>Módulo y tema</span><span><b>2</b>Entrega y revisión docente</span><span><b>3</b>Agregar entrega · Guardar</span></span>
    </button>
    <div class="ve-grid">
      <p class="ve-mod anim" style="--d:2">Módulo 4 · una pieza por tema</p>
      <div class="ve-fila ve-4">{m4}</div>
      <p class="ve-mod anim" style="--d:3">Módulo 5 · de la tarea al flujo controlado</p>
      <div class="ve-fila ve-3">{m5}</div>
    </div>
    {t3.empo('Grabé siete videos para no repetirlo siete veces. Véanlos. Eso, y un enchufe.', 've-empo', 'empo-cafe')}
  </div>
  {pops}
  {notas('Pedido del equipo: es lo primero que ven, porque la duda más común es qué hacer y cómo subirlo.',
         'Abre el video base (1 min) y muestra uno de actividad. Diles que la lámina queda en la presentación publicada: pueden volver a ella durante la semana.',
         'Cada video de actividad muestra el enunciado del aula, el recorrido (plantilla, otra herramienta y aula), lo que se sube y lo que no, y la subida.')}
</section>'''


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


def seccion(clave, num, kicker, titulo, pregunta, img, fx):
    return t3.seccion_t3(B, ico, notas, clave, num, kicker, titulo, pregunta, img, fx)


def tec(clave):
    return t3.tecnica(B, ico, notas, fuente, clave)


def hack(n, clave, tema):
    return f'''<section class="slide vacia" data-titulo="Hack {n}" data-parte="{B[clave]}">
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack {n} de 4</span> {tema}</p><h1 class="anim" style="--d:1">Hack {n}</h1></header>
  <div class="vacio crece" aria-hidden="true"></div>
  {notas(f'Lámina reservada para el hack {n} ({tema}). Por definir.')}
</section>'''


# ------------------------------------------------------------------ contenido · módulo 4
USOS = {
    'm4t1': ([('RR. HH.', 'Afiches de la intranet:', 'antes de usar una herramienta gratuita, revisa si su plan permite uso comercial; si no, usa Canva con la cuenta de la empresa.'),
              ('Comunicaciones', 'Música de un video corporativo:', 'una pista «gratis» puede no permitir publicar; anota la licencia y la fecha en que la leíste.'),
              ('Ventas', 'Fotos de catálogo:', 'si la imagen se hizo con IA, dilo en la ficha y confirma que no imita una marca ni a una persona real.')],
             ('Licencia de uso no es propiedad', ['Cuando generas con IA, la herramienta te da permiso para usar el resultado bajo ciertas condiciones: si es personal o comercial, si debes citarla, si puedes modificarlo. Ese permiso está en sus términos, que cambian por plan (gratuito o pagado).',
              'En Chile y en la mayoría de los países, una obra hecha solo por una máquina tiene una protección de autor dudosa: por eso importa lo que tú aportas (la selección, la edición, el texto).'],
              'Regla práctica: tipo de pieza → herramienta → plan → licencia → fecha en que la leíste.'), 'uso-rrhh.jpg'),
    'm4t2': ([('RR. HH.', 'Campaña de pausas activas:', 'tres versiones del afiche con un detalle distinto y una votación del equipo en el chat interno.'),
              ('Operaciones', 'Señalética de seguridad:', 'la imagen con IA y el texto siempre puesto en Canva, para que no salgan letras inventadas.'),
              ('Marketing', 'Banner para redes:', 'la misma imagen en 1:1, 4:5 y 9:16; revisa que el sujeto no quede cortado.')],
             ('Cómo «piensa» un generador de imágenes', ['Parte de ruido y lo va limpiando en muchos pasos, guiado por tu texto. Cada palabra del prompt empuja el resultado hacia lo que vio en millones de ejemplos: por eso repite estereotipos si no los corriges.',
              'Los modelos nuevos (como Nano Banana 3) también editan: les das una imagen y les pides un cambio puntual, y conservan el resto. Eso permite mantener el mismo personaje en toda una campaña.'],
              'Un prompt con sujeto + contexto + estilo + formato rinde más que uno largo y vago.'), 'uso-rrhh.jpg'),
    'm4t3': ([('Comunicaciones', 'Aviso para el altavoz o el podcast interno:', 'guion de 30 s escrito para el oído y una voz prediseñada.'),
              ('Capacitación', 'Cápsula de inducción:', 'la misma locución en español y en inglés con tu voz clonada, con tu consentimiento por escrito.'),
              ('Atención', 'Mensaje de la central telefónica:', 'música baja bajo la voz y una prueba con alguien que no conoce el aviso.')],
             ('Texto a voz y clonación', ['El texto se convierte en una representación del sonido (un espectrograma) y otro modelo, el vocoder, lo transforma en onda. Clonar una voz es ajustar ese proceso con minutos de grabación de una persona.',
              'Por eso la voz es un dato personal: con poco audio se puede imitar a alguien. Las plataformas serias exigen consentimiento y prohíben imitar sin permiso.'],
              'Pregunta clave antes de publicar: ¿de quién es esta voz y quién autorizó usarla?'), 'uso-comunicaciones.jpg'),
    'm4t4': ([('Ventas', 'Video vertical de producto:', 'tres tomas de 8 s animadas desde una foto, subtítulos automáticos y cierre con el llamado a la acción.'),
              ('Gerencia', 'Resumen del mes en 60 s:', 'de la minuta a un resumen en video con NotebookLM, recortado y verificado.'),
              ('RR. HH.', 'Bienvenida a personas nuevas:', 'un avatar con la voz de quien lidera el área, actualizable cada mes sin volver a grabar.')],
             ('Por qué los clips con IA duran segundos', ['Generar video es generar muchas imágenes que deben ser coherentes entre sí: la misma cara, la misma luz, el mismo objeto en cada cuadro. Mientras más largo, más fácil es que algo cambie.',
              'Por eso se trabaja por tomas cortas (4 a 15 s) que se montan en un editor, partiendo de una imagen fija como primer cuadro.'],
              'Planifica tomas, no un video completo: 4 tramos, 60 segundos.'), 'uso-ventas.jpg'),
    'm5t1': ([('Finanzas', 'Registrar facturas que llegan por correo:', 'se repite cada día y sigue reglas: impacto alto. Pero son montos: con supervisión.'),
              ('Operaciones', 'Recordatorios de turnos:', 'impacto alto, riesgo bajo si no lleva datos sensibles: buen primer flujo.'),
              ('Gerencia', 'Responder reclamos de clientes:', 'afecta a personas: la IA redacta, una persona decide y envía.')],
             ('Qué automatizar y qué no', ['Lo automatizable tiene tres rasgos: se repite, sigue reglas claras y trabaja con información digital. Lo que requiere juicio, empatía o decisiones con consecuencias para una persona se apoya con IA, pero lo decide alguien.',
              'La matriz impacto-riesgo ordena la lista: empieza donde ganas mucho tiempo y equivocarse cuesta poco.'],
              'Mide antes y después: minutos por semana que ahorras y errores que evitas.'), 'uso-operaciones.jpg'),
    'm5t3': ([('Atención', 'Respuestas automáticas a consultas:', 'la IA redacta, una persona aprueba las que mencionan montos o plazos.'),
              ('RR. HH.', 'Avisos de cambio de turno:', 'una auditoría automática compara fechas con la planilla; la supervisora aprueba.'),
              ('Operaciones', 'Plan B por escrito:', 'si el flujo cae, quién llama a quién y con qué lista impresa.')],
             ('Por qué la IA se equivoca con seguridad', ['Un modelo de lenguaje elige la continuación más probable, no la verdadera. Cuando no sabe, igual produce un texto fluido y convincente: eso es una «alucinación».',
              'En un flujo automático el error se multiplica: el mismo dato mal escrito sale en cien correos. Por eso el control va antes de que algo salga hacia otras personas.'],
              'Control proporcional al riesgo: más revisión donde un error afecta a personas, dinero o plazos.'), 'uso-operaciones.jpg'),
}


def trabajo(clave, d=6, extra=''):
    u, p, img = USOS[clave]
    return H.barra_trabajo(clave, u, p, img, d, extra)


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
  {trabajo('m4t1')}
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
  {H.ilustra('il-licencia.jpg')}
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


def herr_barra(lam, claves, clave_tema=None):
    """Pedido del 09-12-2026: en los flujos de trabajo, las herramientas con su enlace y su minitutorial (ventana).
    Con clave_tema agrega a la misma fila los botones «En tu trabajo» y «Profundiza»."""
    bots = ''.join(f'<button type="button" class="hb-bot" data-popup="mt-{lam}-{k}">{RC.svg(RC.HERRAMIENTAS[k]["ico"])}'
                   f'<span>{RC.HERRAMIENTAS[k]["nombre"]}</span></button>' for k in claves)
    pops = ''.join(f'<template id="pop-mt-{lam}-{k}"><div class="pop-ancho pop-mt">{RC.html_minitutorial(k)}</div></template>' for k in claves)
    fila = f'<div class="hb anim" style="--d:6"><span class="hb-et">Minitutoriales</span>{bots}</div>{pops}'
    if clave_tema:
        return f'<div class="hb-fila">{fila}{trabajo(clave_tema, 6)}</div>'
    return fila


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
  {herr_barra('imagen', ['gemini', 'canva'], 'm4t2')}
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
  {herr_barra('audio', ['elevenlabs', 'elevenmusic', 'capcut'], 'm4t3')}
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
  {herr_barra('clip', ['gemini', 'elevenlabs', 'capcut', 'notebooklm'], 'm4t4')}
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
  {trabajo('m5t1', 8)}
  {fuente('University of Bath (s. f.), «Automation standards for Microsoft Power Automate».')}
  {notas('Pide una tarea en el chat («registrar facturas», «agendar reuniones», «responder la misma consulta») y pásala en vivo '
         'por las seis preguntas. Ubícala en el cuadrante.',
         'Es la actividad 5: tres tareas de su cargo, su impacto y su riesgo, su cuadrante y dos líneas sobre cuál va primero, '
         'con una razón de impacto y otra de riesgo. La que va primero es la que automatizan en el tema 2.')}
</section>'''


def m5_control():
    return f'''<section class="slide" data-titulo="¿Dónde revisa una persona?" data-parte="{B['m5t3']}">
  {H.ilustra('il-revisa.jpg')}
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
  {trabajo('m5t3', 9)}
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
    <div class="pa-enun"><p class="mini-et">El enunciado del aula</p><p>{RC.ENUNCIADO['m' + i][0]} <b>Formato:</b> {RC.ENUNCIADO['m' + i][1]}</p></div>
    <div class="pa-rc"><p class="mini-et">Tu recorrido · fucsia = en la plantilla · celeste = en otra herramienta</p>{RC.html_recorrido('m' + i, archivos=False)}</div>
    <div class="pa-sino-herr">{RC.html_subes('m' + i)}<div class="pa-herr"><p class="mini-et">Herramientas · enlace y minitutorial</p>{RC.html_herramientas('m' + i) or '<p class="pa-txt">No necesitas otra herramienta: todo se hace en la plantilla.</p>'}</div></div>
    <ol class="pa-pasos">
      <li><p class="pa-et"><b>1</b>Qué hacer</p><ol class="pa-lista">{pasos}</ol>
        <a class="btn sec" href="{PLANTILLAS_URL}entrega-m{m}-{t}.html" target="_blank" rel="noopener">{ico('pen-line')}<span>Abrir la plantilla guiada</span></a></li>
      <li><p class="pa-et"><b>2</b>Qué entregar</p><p class="pa-txt">{entregar}</p><div class="act-crs"><p class="mini-et">Cómo se evalúa · se aprueba con 60 puntos</p>{crs}</div><div class="pa-tips"><p class="mini-et">Tips</p><ul>{tp}</ul></div></li>
      <li><p class="pa-et"><b>3</b>Dónde se sube</p><p class="pa-ruta">Módulo {m} → Tema {t} → «Entrega y revisión docente»</p><p class="pa-txt">Ahí: «Agregar entrega» → adjunta tu archivo → «Guardar cambios». Con datos reales queda en 0 puntos y se reenvía.</p>
        <video class="pa-video" src="video/tutorial-m{m}-{t}.mp4" poster="video/tutorial-m{m}-{t}.jpg" controls preload="none" playsinline></video></li>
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
    <div class="acciones"><a class="btn" href="{AULA}" target="_blank" rel="noopener">{ico('graduation-cap')}<span>Abrir el aula</span></a><a class="btn sec" href="https://gemini.google.com/app" target="_blank" rel="noopener">{ico("sparkles")}<span>Abrir Gemini</span></a></div>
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
    <div class="tut anim" style="--d:3">
      <button type="button" class="tut-video" data-popup="tut-base" aria-label="Ver el minitutorial: cómo subir tu entrega al aula">
        <img src="video/tutorial-base.jpg" alt=""><span class="tut-play">{ico('play')}</span>
        <span class="tut-t"><b>Minitutorial · 1 min</b>Cómo subir tu entrega al aula</span>
      </button>
      {t3.empo('¿Dudas al subir? El minitutorial dura un minuto. Yo llevo tres talleres explicándolo.', 'empo-abre')}
    </div>
  </div>
  <template id="pop-tut-base"><div class="pop-ancho"><p class="kicker">Minitutorial</p><h3>Cómo subir tu entrega al aula</h3>
    <video class="tut-v" src="video/tutorial-base.mp4" poster="video/tutorial-base.jpg" controls autoplay playsinline></video></div></template>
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
    il = H.ilustra('il-automatizar.jpg' if mod == 5 else 'ej-gpt-pausas.jpg')
    return f'''<section class="slide" data-titulo="Plenaria: módulo {mod}" data-parte="{B[clave]}">
  {il}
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
        ('<img class="empo empo-gr" src="img/empo-1.webp" alt="" aria-hidden="true" decoding="async">', ''),
    ], [(r'</section>\s*$', t3.empo('Batería al 3 %. Estoy agotado… y algo orgulloso. No lo repitan.', 'empo-hist empo-arriba', 'empo-manta') + '</section>'),
        (r'<aside class="notas">.*?</aside>', notas(
        'Cierre de la historia de EMPO: llegó con café, criticó, automatizó y termina enchufado. Léelo en voz alta si el ánimo da.',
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
] + t3.REFS_NUEVAS
REFS.sort(key=lambda r: re.sub(r'<[^>]+>', '', r).lower())


def referencias():
    def li(r):
        return '<li>' + re.sub(r'(https?://\S+)', r'<a href="\1" target="_blank" rel="noopener">\1</a>', r) + '</li>'
    t = (len(REFS) + 2) // 3
    out = []
    for k, parte in enumerate((REFS[:t], REFS[t:2 * t], REFS[2 * t:]), 1):
        out.append(f'''<section class="slide" data-titulo="Referencias ({k} de 3)" data-parte="{B['ci']}">
  <header class="cab"><p class="kicker">Referencias · APA 7</p><h1>Referencias ({k} de 3)</h1></header>
  <ol class="refs crece">{''.join(li(r) for r in parte)}</ol>
  {notas('Fuentes citadas en las láminas, las mismas de las prácticas del aula.')}
</section>''')
    return out


# ------------------------------------------------------------------ armado
def laminas():
    m4, m5 = ACT[:4], ACT[4:]
    return [
        bienvenida(), portada(), videos_entrega(), noticias(), equipo(), interaccion(), H.por_que(B, notas, fuente), donde(), ruta(), siete(),
        # Módulo 4
        seccion('m4t1', 1, 'Módulo 4 · Tema 1', 'Ecosistema multimedia con IA', '¿Con qué herramienta harías un afiche para tu oficina?',
                'tema-ecosistema.jpg', 'red'),
        tec('m4t1'), m4_herramientas(), m4_sepuede(),
        seccion('m4t2', 2, 'Módulo 4 · Tema 2', 'Imágenes y gráficos', '¿Qué necesita recordar tu equipo este mes?',
                'tema-imagenes.jpg', 'particulas'),
        tec('m4t2'), m4_imagen(), H.hack1(B, notas, fuente),
        seccion('m4t3', 3, 'Módulo 4 · Tema 3', 'Audio y música', '¿Qué aviso de tu trabajo se entiende mejor escuchado que leído?',
                'tema-audio.jpg', 'onda'),
        tec('m4t3'), m4_audio(), H.clonar(B, notas, fuente),
        seccion('m4t4', 4, 'Módulo 4 · Tema 4', 'Clips y video breve', '¿Qué le contarías a tu equipo en un minuto?',
                'tema-clips.jpg', 'cabezal'),
        tec('m4t4'), m4_clip(), H.hack2(B, notas, fuente),
        mision(4, m4, 's1', 70), abre(4, m4, 's1'), trabajar(4, m4, 's1', 66),
        plenaria(4, 'p1', [('📜', '¿Qué descubriste al leer una licencia?'), ('🖼️', '¿Qué sesgo o defecto corregiste?'),
                           ('🎙️', '¿Cómo cambió tu aviso al escribirlo para el oído?'), ('🎬', '¿Qué fue lo más difícil de tu clip?')]),
        receso(),
        # Módulo 5
        seccion('m5t1', 5, 'Módulo 5 · Tema 1', 'Potencial de automatización', '¿Qué tarea repites tanto que te gustaría no volver a hacer?',
                'tema-matriz.jpg', 'grilla'),
        tec('m5t1'), m5_matriz(),
        seccion('m5t2', 6, 'Módulo 5 · Tema 2', 'Flujos simples con IA', '¿Qué haces siempre en los mismos pasos?',
                'tema-flujos.jpg', 'paquetes'),
        tec('m5t2'), t3.simulador(B, ico, notas, fuente, lambda: herr_barra('flujo', ['make', 'sheets', 'rosa'])), H.hack3(B, notas, fuente),
        seccion('m5t3', 7, 'Módulo 5 · Tema 3', 'Supervisión humana y riesgos', '¿Qué no dejarías nunca que una máquina envíe sola?',
                'tema-supervision.jpg', 'escaner'),
        tec('m5t3'), m5_control(), m5_contingencia(), H.hack4(B, notas, fuente),
        mision(5, m5, 's2', 63), abre(5, m5, 's2'), trabajar(5, m5, 's2', 60),
        plenaria(5, 'p2', [('🧮', '¿Qué tarea quedó en «Empieza aquí»?'), ('🧪', '¿Qué falla encontraste en tu flujo?'),
                           ('🧑‍⚖️', '¿Dónde pusiste a una persona a revisar?')]),
        llevamos(), gracias(), *referencias(),
    ]


def cabecera():
    css = ['marca', 'motor', 'clase', 'reparos', 'equipo', 'experiencias', 'clase2', 'exp-curso', 'exp-portada', 'v3',
           'rendimiento', 'clase3', 't3', 'recorrido', 'hacks', 'esquemas', 'exp-portadilla-t3']
    js = ['legible', 'motor', 'experiencias', 'exp-curso', 'exp-portada', 'exp-portadilla-t3', 'v3', 'clase3', 'hacks', 'esquemas', 'flujos', 'demos']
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
    H.ICO, H.CAB = ico, cab
    RC.escribir_js()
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
