# -*- coding: utf-8 -*-
"""Tips para la demostración en vivo (pedido del 10-12-2026): pedido débil → pedido bueno → resultado.

Una lámina por tipo de pieza (imagen, voz y video). El clic en «Mejorar el pedido» agrega las partes de a una; el clic en
una parte muestra en el resultado para qué sirvió. «Copiar y abrir» deja el pedido listo para pegarlo en la herramienta.
La foto del tip de imagen se generó de verdad con ese pedido (ver IMAGENES.md). El de video es un boceto del movimiento:
el clip lo genera el relator en vivo.
"""
import math

ICO = None  # lo pone armar.py


def _lamina(B, notas, fuente, clave, tipo, kicker, titulo, corto, debil, dudas, inicio, partes, abrir, escena, tip, ns, src, extra='', sin='Lo que no dices, lo decide la IA.'):
    """partes: [(nombre, texto del pedido, lo que logra)]"""
    marcas = ' '.join(f'<span role="button" tabindex="0" class="tp-m" data-i="{k}" data-logra="{l}" title="{n}">{t}</span>'
                      for k, (n, t, l) in enumerate(partes))
    bueno = (inicio + ' ' + ' '.join(t for _, t, _ in partes)).strip()
    qs = ''.join(f'<li style="--k:{k}">{q}</li>' for k, q in enumerate(dudas))
    ini = f'<span class="tp-ini">{inicio}</span> ' if inicio else ''
    nombre, url = abrir
    return f'''<section class="slide tp tp-{tipo}" data-titulo="{corto}" data-parte="{B[clave]}" data-tp="debil">
  <header class="cab"><p class="kicker anim">{kicker}</p><h1 class="anim" style="--d:1">{titulo}</h1></header>
  <div class="tp-cuerpo crece">
    <div class="tp-ideas anim" style="--d:2">
      <div class="tp-ped tp-debil"><p class="tp-et">Pedido débil</p><p class="tp-txt">{debil}</p>
        <button type="button" class="tp-copia" data-copia="{debil}">{ICO('copy')}<span>Copiar</span></button></div>
      <button type="button" class="tp-mejora">{ICO('sparkles')}<span>Mejorar el pedido</span></button>
      <div class="tp-ped tp-bueno"><p class="tp-et">Pedido bueno <span>· toca cada parte</span></p>
        <p class="tp-txt">{ini}{marcas}</p>
        <button type="button" class="tp-copia" data-copia="{bueno}" data-abre="{url}">{ICO('copy')}<span>Copiar y abrir {nombre}</span></button></div>
    </div>
    <div class="tp-res anim" style="--d:3">
      <div class="tp-escena">{escena}<ul class="tp-dudas" aria-label="Lo que el pedido no dice">{qs}</ul></div>
      <p class="tp-logra" aria-live="polite" data-debil="{sin}" data-bueno="Toca una parte del pedido para ver qué cambió.">{sin}</p>
    </div>
  </div>
  <div class="banda tp-tip anim" style="--d:4"><span class="ico-b">💡</span><p>{tip}</p></div>
  {extra}
  {fuente(src)}
  {notas(*ns)}
</section>'''


def _foto(img, alt, zonas, mas=''):
    """zonas: (parte, izquierda, arriba, ancho, alto, rótulo) en % de la foto."""
    z = ''.join(f'<i class="tp-zona" data-z="{i}" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"><b>{r}</b></i>' for i, x, y, w, h, r in zonas)
    return f'<div class="tp-foto"><img src="img/{img}" alt="{alt}">{mas}{z}</div>'


def imagen(B, notas, fuente):
    return _lamina(
        B, notas, fuente, 'm4t2', 'imagen', 'Módulo 4 · Tema 2 · Tip para pedir mejor', 'Pide la foto completa, no solo el tema', 'Tip: pedir una imagen',
        'Haz una imagen de pausas activas.',
        ['¿Quién sale?', '¿Con qué luz?', '¿Dónde está?', '¿Dónde va el título?'],
        'Foto para una campaña interna de pausas activas:',
        [('Quién y qué hace', 'una trabajadora de unos 30 años estira los brazos junto a su escritorio,', 'Una persona y una acción claras: se entiende sin leer nada.'),
         ('Luz', 'luz cálida de tarde,', 'La luz da el ánimo. «Cálida de tarde» se siente a descanso.'),
         ('Lugar', 'plantas, ambiente tranquilo,', 'El lugar hace que parezca una oficina real y no un fondo vacío.'),
         ('Espacio', 'espacio libre arriba para el titular.', 'Queda una pared limpia: ahí pones el título en Canva.'),
         ('Límite', 'Sin texto.', 'Así evitas letras mal escritas. El texto lo pones tú después.')],
        ('Gemini', 'https://gemini.google.com/app'),
        _foto('ej-nb3-pausas.jpg', 'Trabajadora de pie que estira los brazos junto a su escritorio, con luz de tarde y plantas.',
              [(0, 49, 5, 24, 93, 'Quién y qué hace'), (1, 0.5, 6, 37, 50, 'Luz'), (2, 1, 43, 46, 39, 'Lugar'),
               (3, 72, 5, 26, 30, 'Tu título aquí'), (4, 1, 2, 98, 96, 'Sin letras inventadas')]),
        '<b>Cambia un solo detalle por intento.</b> Si cambias todo a la vez, no sabes qué funcionó.',
        ['Demostración: «Copiar» el pedido débil y pégalo en Gemini; mientras carga, pregunta en el chat qué le falta. Después toca '
         '«Mejorar el pedido», recorre las partes y usa «Copiar y abrir Gemini». Compara los dos resultados con el grupo.',
         'La foto de la lámina se generó el 09-12-2026 con ese mismo pedido (Nano Banana 3), sin retoque. En vivo saldrá otra: es '
         'normal, cada generación es distinta. La lámina siguiente usa el mismo pedido en dos motores.',
         'En la actividad 2 el afiche va en vertical: agrega «formato vertical 4:5» al final del pedido.'],
        'Google (2026), «Guía de atributos de imágenes y mensajes (Vertex AI)». Foto generada para esta clase con el pedido que se muestra.')


def _onda(tramos, semilla):
    """tramos: [(parte, n° de barras, rótulo)]; «p» es una pausa y no lleva barras."""
    out, k = [], semilla
    for c, n, r in tramos:
        bs = ''
        for j in range(n):
            k += 1
            h = 22 + 70 * abs(math.sin(k * 1.7) * math.cos(k * .53)) * (.55 + .45 * math.sin(math.pi * (j + .5) / n))
            bs += f'<i style="height:{h:.0f}%"></i>'
        z = f' data-z="{c}"' if isinstance(c, int) else ''
        out.append(f'<span class="tp-tramo{" pausa" if c == "p" else ""}" style="flex:{max(n, 2)}"{z}><span class="tp-barras">{bs}</span><b>{r}</b></span>')
    return ''.join(out)


def voz(B, notas, fuente, herramientas):
    debil = 'En nuestra organización, el cuidado del medioambiente es un valor fundamental que todos debemos compartir día a día.'
    n = len(debil.split())
    una = _onda([('x', 44, '')], 3)
    varias = _onda([(0, 13, 'Pregunta'), ('p', 0, ''), (1, 11, 'Dato'), ('p', 0, ''), (2, 8, 'Momento'), ('p', 0, ''), (3, 8, 'Acción')], 20)
    escena = (f'<div class="tp-pista-a"><p><b>Escrito para leer</b>{n} palabras, una sola frase</p><div class="tp-onda">{una}</div></div>'
              f'<div class="tp-pista-b"><p><b>Escrito para escuchar</b>Una idea por frase</p><div class="tp-onda">{varias}</div></div>')
    return _lamina(
        B, notas, fuente, 'm4t3', 'voz', 'Módulo 4 · Tema 3 · Tip para pedir mejor', 'Escribe para el oído, no para el ojo', 'Escribe para el oído',
        debil, ['¿Dónde respiro?', '¿Qué tengo que hacer?', '¿Cuándo?'], '',
        [('Pregunta', '¿Sabías que casi todo el papel de la oficina se recicla?', 'Una pregunta engancha: la voz sube y la gente escucha.'),
         ('Dato', 'El contenedor azul está junto a la impresora.', 'Un solo dato, concreto: se recuerda con escucharlo una vez.'),
         ('Momento', 'Hoy, antes de irte,', 'La coma y el punto marcan la pausa: la voz respira y quien escucha, también.'),
         ('Acción', 'deja ahí tu papel.', 'Termina con lo que hay que hacer, en pocas palabras.')],
        ('ElevenLabs', 'https://elevenlabs.io/app/speech-synthesis/text-to-speech'), escena,
        '<b>Léelo en voz alta antes de generarlo.</b> Una idea por frase, números en palabras («dieciséis horas») y la acción al final.',
        ['Demostración: lee en voz alta el pedido débil, de corrido. Es la apertura que Gemini le dio a Camila en el caso del aula: se entiende '
         'leída, pero cuesta decirla. Genera los dos textos en ElevenLabs con la misma voz prediseñada y que el grupo compare. En voz, el '
         'pedido es el propio texto: la puntuación dirige la lectura.',
         'Para la actividad 3: guion de 20 a 40 segundos, locución en ElevenLabs con una voz prediseñada, pista en Eleven Music o Canva, y '
         'CapCut para juntar las dos con la música baja. La nota de tres líneas revisa los derechos de la voz y de la música, y el consentimiento.',
         'Voz prediseñada o la tuya. La voz de otra persona, solo con su consentimiento por escrito. Si se publica lo hecho con el plan '
         'gratuito, va «elevenlabs.io» o «11.ai» en el título, y «Eleven Music» si es música.'],
        'ElevenLabs (2026), «Prohibited use policy»; Google (2026), ayuda de Gemini Notebook («Audio Overviews»).', herramientas + HACK_AUDIO(), 'Así suena: un solo bloque, sin dónde respirar.')


def HACK_AUDIO():
    import os
    audio = os.path.exists(os.path.join(os.path.dirname(__file__), '..', 'audio', 'resumen-audio-reciclaje.m4a'))
    reproductor = ('<audio controls preload="none" src="audio/resumen-audio-reciclaje.m4a"></audio>'
                   '<p class="pt-fte">Ejemplo generado el 14-12-2026 en Gemini Notebook a partir de un aviso inventado.</p>') if audio else ''
    pasos = [('Sube tu documento', 'El aviso, la minuta o el procedimiento (sin datos personales) como fuente en Gemini Notebook.'),
             ('Pide «Resumen en audio»', 'En el panel Estudio: dos voces conversan sobre tu documento, como un pódcast.'),
             ('Dirígelo', 'Antes de generar, dile el foco: «para trabajadores nuevos, 3 minutos, termina con qué hacer».'),
             ('Escúchalo y revisa', 'Compara cada dato con tu documento: puede resumir mal con mucha seguridad.')]
    li = ''.join(f'<li><b>{t}.</b> {x}</li>' for t, x in pasos)
    return (f'<button type="button" class="tb-bot v7-hackbot" data-popup="hk-audio">{ICO("headphones")}<span>⚡ Hack: tu documento hecho pódcast</span></button>'
            f'<template id="pop-hk-audio"><div class="pop-prof v7-pop"><p class="kicker">Hack · Gemini Notebook</p><h2>De un documento a un audio de dos voces</h2>'
            f'<ol class="v7-lista">{li}</ol>{reproductor}<p class="pt-fte">Google (2026), ayuda de Gemini Notebook: «Audio Overviews».</p></div></template>')


def video(B, notas, fuente):
    regla = ''.join(f'<span>{s} s</span>' for s in range(0, 9, 2))
    mas = '<i class="tp-sonido" aria-hidden="true">' + ''.join(f'<u style="--k:{k}"></u>' for k in range(14)) + '</i>'
    return _lamina(
        B, notas, fuente, 'm4t4', 'video', 'Módulo 4 · Tema 4 · Tip para pedir mejor', 'Dirige el plano: qué pasa y cómo se filma', 'Tip: pedir un video',
        'Haz un video de pausas activas.',
        ['¿Qué pasa?', '¿Qué hace la cámara?', '¿Cuánto dura?', '¿Qué se oye?'], '',
        [('Punto de partida', 'Usa esta foto como primer cuadro.', 'Subes tu foto: el clip parte con la imagen que ya aprobaste.'),
         ('Acción', 'La trabajadora baja los brazos y sonríe.', 'Una sola acción, corta: cabe en los segundos que dura el clip.'),
         ('Cámara', 'La cámara se acerca despacio.', 'Un solo movimiento de cámara, lento: se ve más natural.'),
         ('Sonido', 'Se oye un murmullo suave de oficina.', 'Si no lo pides, la herramienta inventa el sonido.'),
         ('Límite', 'Un solo plano, sin texto ni diálogos.', 'Evita cortes raros, letras mal escritas y voces que no pediste.')],
        ('Flow', 'https://flow.google.com/'),
        _foto('ej-gpt-pausas.jpg', 'Trabajadora sentada que estira los brazos frente a su computador, con luz de atardecer.',
              [(0, 1, 2, 98, 96, 'Primer cuadro'), (1, 16, 17, 32, 81, 'Baja los brazos'), (2, 8, 12, 66, 66, 'Se acerca'),
               (3, 60, 64, 38, 33, 'Murmullo de oficina'), (4, 1, 2, 98, 96, 'Un plano, sin cortes')], mas)
        + f'<div class="tp-tiempo" aria-hidden="true"><em></em>{regla}</div>',
        '<b>Un clip, una acción.</b> ¿Necesitas tres acciones? Haz tres clips y únelos en CapCut.',
        ['Demostración: parte con el pedido débil y pregunta qué decidió la herramienta sola. Después toca «Mejorar el pedido», sube a Flow '
         'como primer cuadro la foto que generaste en vivo en el tip de imagen y pega el pedido bueno.',
         'Un clip puede tardar un par de minutos y gasta créditos de la cuenta: conviene dejarlo generando mientras explicas los tres '
         'atajos de la lámina siguiente, o traer uno listo por si la herramienta está lenta.',
         'Lo que se mueve en la lámina es un boceto del acercamiento de cámara, no un video hecho con IA. En la actividad 4 basta con imágenes fijas.'],
        'Ayuda de Google Flow (Omni Flash y Veo 3.1 Lite), consultada el 14-12-2026. Foto generada para esta clase; el movimiento es un boceto.')
