"""Hack 4 · cómo se hace un video de EVA (10-12-2026).

Muestra solo el proceso: el video terminado lo presenta el relator por su cuenta. Los datos salen de cómo se armó la
cápsula «¿Soy alguien o algo?» (guion, skills de marca y de voz, Flow, HeyGen y montaje con Whisper y ffmpeg).
La rueda va a la izquierda (Claude Code al centro, seis estaciones alrededor) y a la derecha se ve qué sale de cada una.
js/eva.js la hace avanzar sola; un clic fija la estación. Lo usa datos/armar.py.
"""
import math

import t3

# nombre, herramienta, ícono, frase
EST = [
    ('Marca', 'skill de identidad', 'palette', '<b>La marca, escrita una vez.</b> Logotipo, colores y letras viven en una skill: no se explican de nuevo.'),
    ('Voz', 'skill de estilo', 'list-checks', '<b>Mis reglas filtran cada frase.</b> Claude corrige el guion antes de mostrármelo.'),
    ('Guion', 'Claude', 'file-text', '<b>Dos columnas:</b> lo que se oye y lo que se ve. Cada dato, con su fuente.'),
    ('Personaje', 'Flow', 'user', '<b>Un solo retrato es la referencia.</b> Flow parte de él: cambia la escena, no la cara.'),
    ('Habla', 'HeyGen', 'mic', '<b>Primero el audio, después los labios.</b> Claude le pide el clip a HeyGen por un conector.'),
    ('Montaje', 'Claude Code', 'scissors', '<b>Un programa arma la línea de tiempo.</b> Si cambia una frase, se vuelve a generar.'),
]


def _rueda(ico):
    cx, cy, r = 235, 214, 158
    rayos, nodos = '', ''
    for k, (n, herr, i, _) in enumerate(EST):
        a = math.radians(-90 + 60 * k)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        rayos += f'<path class="ev-rayo" data-k="{k}" d="M{cx} {cy}L{x:.0f} {y:.0f}"/>'
        nodos += (f'<button type="button" class="ev-n" data-k="{k}" style="left:{x:.0f}px;top:{y:.0f}px">'
                  f'<span class="ev-ico">{ico(i)}<b>{k + 1}</b></span><span class="ev-et">{n}<small>{herr}</small></span></button>')
    return (f'<div class="ev-rueda anim" style="--d:2"><svg class="ev-svg" viewBox="0 0 470 440" aria-hidden="true">'
            f'<circle class="ev-orb" cx="{cx}" cy="{cy}" r="{r}"/>'
            f'<circle class="ev-avance" cx="{cx}" cy="{cy}" r="{r}" pathLength="6" transform="rotate(-90 {cx} {cy})"/>{rayos}</svg>'
            f'<div class="ev-centro" style="left:{cx}px;top:{cy}px">{ico("cpu")}<b>Claude Code</b><small>y su repositorio</small></div>{nodos}</div>')


def _muestras(ico):
    marca = ('<div class="evm-logo"><img src="img/eva-simbolo.svg" alt="Símbolo de EVA"><img src="img/eva-nombre.svg" alt="Logotipo de EVA"></div>'
             '<div class="evm-col">' + ''.join(f'<i style="background:{c};--k:{k}"></i>' for k, c in enumerate(['#2a8cff', '#5a60ff', '#a24dff', '#f4f6ff', '#07080f'])) +
             '</div><p class="evm-let">Space Grotesk para títulos <i>·</i> <span class="mono">JetBrains Mono</span> para detalles</p>')
    voz = ('<div class="evv"><p class="evv-a"><small>Borrador</small>«<s>Fijate</s>, <s>es re loco</s>: hasta un río es persona».</p>'
           f'<div class="evv-f">{ico("list-checks")}<ul><li>Español neutro, de tú</li><li>Primero informa, después remata</li><li>Una sola voz en todos los videos</li></ul></div>'
           '<p class="evv-b"><small>Con la skill</small>«En Nueva Zelanda, hasta un río es persona. ¿Y yo?»</p></div>')
    ok = ico('check')
    filas = [('¿Soy alguien… o algo?', 'EVA mira a cámara', ''),
             ('En Nueva Zelanda, hasta un río es persona.', 'Toma aérea del río', 'Ley Te Awa Tupua, 2017'),
             ('La Corte rechazó un amparo para Sandai.', 'Un orangután', 'Corte Suprema, 2022')]
    guion = '<div class="evg"><p class="evg-c"><span>Se oye</span><span>Se ve</span></p>'
    for k, (v, p, s) in enumerate(filas):
        guion += f'<p class="evg-f" style="--k:{k}"><span>{v}</span><span>{p}' + (f'<small>{ok} {s}</small>' if s else '') + '</span></p>'
    guion += '</div>'
    escenas = [('eva-e1', 'EVA rodeada de líneas de luz', 'Misma cara'), ('eva-e2', 'EVA en versión cíborg', 'Misma cara'),
               ('eva-e3', 'Río entre montañas', 'Toma de apoyo'), ('eva-e4', 'Orangután', 'Toma de apoyo')]
    pers = ('<div class="evp"><figure class="evp-r"><img src="img/eva-cara.webp" alt="Retrato de referencia de EVA"><figcaption>Referencia</figcaption></figure>'
            f'<span class="evp-fl">{ico("arrow-right")}</span><div class="evp-g">' +
            ''.join(f'<figure style="--k:{k}"><img src="img/{s}.jpg" alt="{a}"><figcaption>{t}</figcaption></figure>' for k, (s, a, t) in enumerate(escenas)) +
            '</div></div>')
    onda = ''.join(f'<i style="--h:{20 + abs(math.sin(k * 1.7) * 52 + math.sin(k * .6) * 22):.0f}px;--k:{k}"></i>' for k in range(30))
    habla = (f'<div class="evh"><div class="evh-a"><p>«Te hago una pregunta incómoda…»</p><div class="evh-o">{onda}</div>'
             f'<p class="evh-p"><span>{ico("file-text")} texto</span><span>{ico("mic")} audio</span><span>{ico("video")} labios</span></p></div>'
             '<video src="video/eva-habla.mp4" poster="img/eva-cara.webp" muted loop playsinline preload="none" aria-label="Clip de seis segundos: EVA habla a cámara"></video></div>')
    clips = [('eva-cara.webp', 2), ('eva-e3.jpg', 2), ('eva-e4.jpg', 2), ('eva-e1.jpg', 3), ('eva-e2.jpg', 2)]
    mont = ('<div class="evt"><p class="evt-p"><span>Video</span><span class="evt-c">' +
            ''.join(f'<i style="flex:{n};background-image:url(img/{s})"></i>' for s, n in clips) +
            '</span></p><p class="evt-p evt-s"><span>Subtítulos</span><span class="evt-c"><i style="flex:3">¿soy alguien…</i><i style="flex:5">hasta un río es persona</i><i style="flex:2">¿y yo?</i></span></p>'
            '<p class="evt-p evt-a"><span>Voz</span><span class="evt-c">' +
            ''.join(f'<i style="height:{20 + abs(math.sin(k * 1.3) * 70):.0f}%"></i>' for k in range(60)) +
            f'</span></p><b class="evt-x"></b><p class="evt-fin"><span>Whisper calza los subtítulos. ffmpeg exporta.</span><strong>{ico("user-check")} Yo reviso y apruebo</strong></p></div>')
    return [marca, voz, guion, pers, habla, mont]


def hack(B, ico, notas, fuente):
    ms = ''.join(f'<div class="ev-m" data-k="{k}">{m}</div>' for k, m in enumerate(_muestras(ico)))
    fs = ''.join(f'<p class="ev-f" data-k="{k}">{e[3]}</p>' for k, e in enumerate(EST))
    return f'''<section class="slide hk ev" data-titulo="Hack 4" data-parte="{B['m5t2']}">
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack 4 de 5</span> Módulo 5 · Tema 2</p><h1 class="anim" style="--d:1">Cómo se hace un video de EVA</h1></header>
  <div class="ev-cuerpo crece">{_rueda(ico)}
    <div class="ev-vis anim" style="--d:3"><div class="ev-ms">{ms}</div><div class="ev-fs">{fs}</div></div>
  </div>
  {fuente('Proceso real de la cápsula «¿Soy alguien o algo?», instagram.com/eva.proyecto01. Personaje y voz hechos con IA.')}
  {notas('Muestra el video por tu cuenta, antes o después de esta lámina. Aquí va solo el proceso: avanza solo, y un clic en una estación la deja fija 20 segundos.',
         'Al centro, Claude Code y el repositorio: guardan las skills, los guiones y el programa de montaje. Marca: una skill guarda logotipo, colores y letras. '
         'Voz: otra skill guarda tus directrices de guion y de estilo. El borrador con errores es un ejemplo inventado para mostrar la corrección.',
         'Guion: una tabla con lo que se oye y lo que se ve, con fuentes revisadas. Personaje: el retrato es fijo; en Flow (Gemini Omni) se usa como primer cuadro y por eso la cara se mantiene. '
         'Flow hace además las tomas de apoyo.',
         'Habla: primero se genera el audio con una voz fija; después HeyGen mueve los labios con ese audio. Claude lo pide por un conector MCP. '
         'Montaje: en este video no se hizo en Flow: Whisper calza los subtítulos, un programa arma la línea de tiempo y ffmpeg exporta. Al final, tú apruebas.',
         'Idea para el curso: lo que hace repetible el proceso no es la herramienta, son las reglas escritas. Pregunta: ¿qué regla de tu trabajo explicas todas las semanas?')}
  {t3.empo(['Ella tiene reels. Yo, esta esquina.', 'No son celos. Es análisis.', 'Seis estaciones. ¿Y el flojo soy yo?'], 'empo-hist empo-arriba', 'empo-critico')}
</section>'''
