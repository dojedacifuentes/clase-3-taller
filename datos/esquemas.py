"""Esquemas animados de las láminas «Por dentro» (10-12-2026).

Cada esquema es un escenario de cuatro estados (data-s = 0..3), uno por paso de la lámina. Las capas `.ly` llevan las
clases s0..s3 de los estados en que se ven; js/esquemas.js avanza solo de un estado al siguiente en la lámina activa y
el clic en un paso lo fija. No hay fotos de personas: cada estado muestra el mecanismo con un ejemplo concreto.
"""

ICO = None  # lo fija armar.main


def _ly(estados, html, clase='', estilo=''):
    s = ' '.join(f's{e}' for e in estados)
    return f'<div class="ly {s} {clase}"{f" style={chr(34)}{estilo}{chr(34)}" if estilo else ""}>{html}</div>'


def _flecha(clase=''):
    return f'<span class="esq-fl {clase}" aria-hidden="true"></span>'


# ------------------------------------------------------------------------------------------- 1 · un modelo, varios formatos
def _tokens():
    toks = [('Afi', '4521'), ('che', '1937'), ('para', '2311'), ('pausas', '8802'), ('activ', '6104'), ('as', '377')]
    chips = ''.join(f'<span class="tk" style="--k:{k}"><b>{t}</b><i>{n}</i></span>' for k, (t, n) in enumerate(toks))
    puntos = [('afiche', 30, 34, 'fu'), ('cartel', 39, 26, 'fu'), ('póster', 25, 22, 'fu'), ('pausa', 68, 62, 'ce'),
              ('descanso', 77, 54, 'ce'), ('factura', 14, 78, 'gr'), ('planilla', 86, 20, 'gr')]
    pts = ''.join(f'<span class="pt {c}" style="left:{x}%;top:{y}%;--k:{k}"><i></i>{n}</span>' for k, (n, x, y, c) in enumerate(puntos))
    pix = ''.join(f'<i style="--k:{k}"></i>' for k in range(16))
    barras = ''.join(f'<i style="--k:{k}"></i>' for k in range(14))
    return (
        _ly([0], '<p class="e-frase">«Afiche para pausas activas»</p>' + _flecha('abajo') + f'<div class="e-toks">{chips}</div>'
            '<p class="e-pie">Cada trozo (token) recibe un número</p>', 'centro')
        + _ly([1, 2], f'<div class="e-mapa"><span class="halo fu" style="left:31%;top:27%"></span>'
              f'<span class="halo ce" style="left:72%;top:58%"></span>{pts}<p class="e-et">Mapa de significados</p></div>', 'lleno')
        + _ly([2], f'<span class="e-vuela izq">{ICO("image")}<small>foto de un afiche</small></span>'
              f'<span class="e-vuela der">{ICO("audio-lines")}<small>audio: «pausa»</small></span>', 'lleno')
        + _ly([3], f'<div class="e-mini">{ICO("network")}<small>mapa</small></div>'
              f'<div class="e-salidas"><div class="sal"><div class="pix">{pix}</div><small>píxeles</small></div>'
              f'<div class="sal"><div class="ondita">{barras}</div><small>onda de sonido</small></div>'
              f'<div class="sal"><div class="cuadros"><i></i><i></i><i></i></div><small>cuadros de video</small></div></div>'
              '<span class="rayo r1"></span><span class="rayo r2"></span><span class="rayo r3"></span>', 'lleno')
    )


# ------------------------------------------------------------------------------------------- 2 · difusión
def _difusion():
    mini = ''.join(f'<i style="--k:{k}"></i>' for k in range(4))
    return (
        '<div class="vis-dif"><img src="img/tema-imagenes.jpg" alt=""><canvas class="t3-ruido"></canvas></div>'
        + _ly([1, 2], f'<span class="e-prompt">{ICO("type")} «oficina luminosa, pausa activa, luz cálida»</span>', 'lleno')
        + f'<p class="e-paso">Paso <b class="vis-n">0</b> de 50</p><div class="e-tira">{mini}</div>'
    )


# ------------------------------------------------------------------------------------------- 3 · texto a voz
def _voz():
    cel = ''
    for c in range(26):
        for f in range(9):
            v = ((c * 7 + f * 13) % 17) / 17
            v = v * (1 - abs(f - 3) / 9)
            cel += f'<i style="--c:{c};--v:{v:.2f}"></i>'
    onda = 'M0,60 ' + ' '.join(f'L{x},{60 + (28 if x % 20 < 10 else -28) * ((x * 37 % 11) / 11) * (0.3 + 0.7 * abs(((x / 600) * 6) % 2 - 1))}'
                                for x in range(4, 600, 4))
    return (
        _ly([0], '<p class="e-txt antes">Reunión a las <mark>16:00</mark> con el <mark>Dpto.</mark></p>' + _flecha('abajo') +
            '<p class="e-txt despues">Reunión a las <mark>dieciséis horas</mark> con el <mark>departamento</mark></p>', 'centro')
        + _ly([1], '<p class="e-silabas">re·u·<b>NIÓN</b> a las die·ci·<b>SÉIS</b> <b>HO</b>·ras <span class="pausa">‖</span></p>'
              '<svg class="e-curva" viewBox="0 0 600 120" preserveAspectRatio="none"><path d="M10,90 C80,80 120,30 170,40 S260,95 330,70 '
              'S420,20 470,35 S560,90 590,95"/></svg><p class="e-pie">La entonación sube en el acento y baja al final</p>', 'centro')
        + _ly([2], f'<div class="e-espec">{cel}<span class="scan"></span></div><p class="e-ejes"><span>tiempo →</span><span>↑ frecuencia</span></p>', 'lleno')
        + _ly([3], f'<svg class="e-onda" viewBox="0 0 600 120" preserveAspectRatio="none"><path d="{onda}"/></svg>'
              f'<span class="e-parlante">{ICO("volume-2")}</span><p class="e-pie">24 000 muestras por segundo</p>', 'centro')
    )


# ------------------------------------------------------------------------------------------- 4 · video
def _video():
    cuadros = ''.join(f'<i style="--k:{k}"><b>{k + 1}</b></i>' for k in range(12))
    persona = '<span class="fig"><i class="cab"></i><i class="cue"></i></span>'
    return (
        _ly([0], f'<div class="cinta">{cuadros}{cuadros}</div><p class="e-gran"><b>1 s</b> = 24 cuadros · <b>60 s</b> = 1 440</p>', 'lleno')
        + _ly([1], '<div class="e-frames">' + ''.join(f'<div class="fr" style="--k:{k}">{persona}<span class="ok">✓</span></div>' for k in range(3)) +
              f'<div class="fr mal" style="--k:3">{persona}<span class="ok">✗</span></div></div>'
              '<p class="e-pie">Si la ropa o la luz cambian de un cuadro a otro, el video «parpadea»</p>', 'centro')
        + _ly([2], '<div class="e-linea"><span class="seg"></span><span class="marca" style="left:0">0 s</span>'
              '<span class="marca" style="left:13%">8 s</span><span class="marca" style="left:100%">60 s</span></div>'
              '<div class="e-medidor"><span>Cómputo</span><i></i></div><p class="e-pie">Cada generación: unos 5 a 10 segundos</p>', 'centro')
        + _ly([3], '<div class="e-linea montaje">'
              '<span class="bl b1">Apertura</span><span class="bl b2">Puntos clave</span><span class="bl b3">Llamado</span><span class="bl b4">Cierre</span>'
              '</div><p class="e-pie">Secuencias cortas, montadas en CapCut o Canva</p>', 'centro')
    )


# ------------------------------------------------------------------------------------------- 5 · automatizador
def _reglas():
    return (
        _ly([0], f'<div class="e-reloj"><i class="aguja"></i></div><p class="e-gran">16:00</p>'
              f'<span class="e-rayo">{ICO("zap")}</span><p class="e-pie">Hora, correo nuevo o fila nueva: el flujo arranca</p>', 'centro')
        + _ly([1], '<div class="e-arbol"><span class="nd ent">fila sin hora</span><span class="nd rombo">¿falta la hora?</span>'
              '<span class="nd si">Sí → avisa a Rosa</span><span class="nd no">No → sigue</span><span class="bola"></span>'
              '<svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M22,47 L36,47 M60,47 L74,24 M60,47 L74,70"/></svg></div>'
              '<p class="e-pie">Misma entrada → <b>siempre</b> el mismo camino</p>', 'lleno')
        + _ly([2], f'<div class="e-ia"><span class="nd ent">Paciente 014 · 10:30</span><span class="caja-ia">{ICO("sparkles")} IA</span>'
              '<div class="salidas"><p style="--k:0">«Hola, le recordamos su hora…»</p><p style="--k:1">«Estimado paciente: mañana…»</p>'
              '<p style="--k:2">«¡Hola! Mañana a las 10:30…»</p></div></div><p class="e-pie">Misma entrada → textos distintos</p>', 'lleno')
        + _ly([3], f'<div class="e-acciones"><span class="api">API</span><span class="dest" style="--k:0">{ICO("mail")}<small>correo</small></span>'
              f'<span class="dest" style="--k:1">{ICO("table")}<small>planilla ✓</small></span>'
              f'<span class="dest" style="--k:2">{ICO("calendar")}<small>calendario</small></span></div>', 'lleno')
    )


# ------------------------------------------------------------------------------------------- 6 · datos entre pasos
def _json():
    filas = [('Paciente 012', '09:00'), ('Paciente 014', '10:30'), ('Paciente 019', '12:15')]
    tabla = ''.join(f'<tr class="{"on" if k == 1 else ""}"><td>{n}</td><td>{h}</td></tr>' for k, (n, h) in enumerate(filas))
    lineas = ['{', '  <span class="k">"nombre"</span>: <span class="v">"Paciente 014"</span>,',
              '  <span class="k">"hora"</span>: <span class="v">"10:30"</span>,',
              '  <span class="k">"correo"</span>: <span class="v">"p014@ejemplo.cl"</span>', '}']
    js = ''.join(f'<span class="ln" style="--k:{k}">{l}</span>' for k, l in enumerate(lineas))
    ops = ''.join(f'<span class="op" style="--k:{k}">{ICO(i)}</span>' for k, i in enumerate(['clock', 'table', 'sparkles', 'filter', 'mail']))
    return (
        _ly([0], f'<table class="e-tabla"><tr><th>nombre</th><th>hora</th></tr>{tabla}</table><span class="paquete">{{ }}</span>'
              '<p class="e-pie">La fila nueva sale como un paquete de datos</p>', 'lleno')
        + _ly([1], f'<pre class="e-code">{js}</pre><p class="e-pie">Pares de nombre y valor (datos inventados)</p>', 'centro')
        + _ly([2], '<div class="e-mapeo"><div class="campos"><span class="cp c1">nombre: Paciente 014</span><span class="cp c2">hora: 10:30</span></div>'
              '<div class="correo">Hola, <span class="slot s-1"><em>{{nombre}}</em><b>Paciente 014</b></span>: su hora es mañana a las '
              '<span class="slot s-2"><em>{{hora}}</em><b>10:30</b></span>.</div></div>', 'lleno')
        + _ly([3], f'<div class="e-ops">{ops}</div><p class="e-gran"><b>5</b> operaciones por ejecución</p>'
              '<div class="e-tope"><i></i><span>Plan gratuito: tope mensual</span></div>', 'centro')
    )


# ------------------------------------------------------------------------------------------- 7 · por qué se equivoca
def _control():
    return (
        _ly([0], '<p class="e-txt">La reunión con el cliente es el <span class="hueco"><b>martes</b></span></p>'
              '<div class="e-prob"><p style="--p:46"><span>martes</span><i></i><b>46 %</b></p><p style="--p:31"><span>jueves</span><i></i><b>31 %</b></p>'
              '<p style="--p:15"><span>lunes</span><i></i><b>15 %</b></p></div>'
              '<p class="e-pie">Nadie le dijo el día: elige el más probable y lo afirma igual</p>', 'centro')
        + _ly([1], '<p class="e-entrada">«Resume el acta en 3 puntos»</p><div class="e-salidas3">'
              '<p style="--k:0">1 · Se aprobó el plan…</p><p style="--k:1">1 · El equipo acordó…</p><p style="--k:2">1 · Quedó pendiente…</p></div>'
              '<p class="e-pie">Tres ejecuciones, tres respuestas: no basta probar una vez</p>', 'centro')
        + _ly([2], f'<div class="e-circuito"><span class="nd">{ICO("sparkles")} IA redacta</span><span class="nd per">{ICO("user-check")} Persona revisa</span>'
              f'<span class="nd">{ICO("mail")} Sale el correo</span><span class="bola"></span><span class="sello">✓ aprobado</span>'
              '<span class="vuelta">✗ corregir</span></div>', 'lleno')
        + _ly([3], '<ol class="e-log"><li style="--k:0"><time>16:00</time> ejecución iniciada</li><li style="--k:1"><time>16:00</time> 12 correos redactados</li>'
              '<li style="--k:2"><time>16:01</time> 11 enviados</li><li class="mal" style="--k:3"><time>16:01</time> ⚠ fila 14 sin correo → aviso a Rosa</li></ol>', 'centro')
    )


ESQ = {'red': _tokens, 'difusion': _difusion, 'onda': _voz, 'cinta': _video, 'reglas': _reglas, 'json': _json, 'control': _control}


def esquema(tipo):
    # 10-12-2026 (segunda vuelta): imagen, voz y video son demostraciones distintas en pixel art con EMPO (js/demos.js);
    # el diagrama de flujo queda solo para «Así te clona» (datos/flujos.py).
    DEMO = {'difusion': 'dif', 'onda': 'voz', 'cinta': 'vid'}
    if tipo in DEMO:
        return (f'<div class="tec-vis esq esq-demo esq-{tipo}" data-s="0" aria-hidden="true">'
                f'<canvas class="demo-cv" data-demo="{DEMO[tipo]}"></canvas><p class="demo-et"></p></div>')
    return f'<div class="tec-vis esq esq-{tipo}" data-s="0" aria-hidden="true">{ESQ[tipo]()}</div>'


# Una línea por paso: lo que se ve junto al esquema. El texto completo queda en «Profundiza».
CORTO = {
    'm4t1': ['Tu pedido se corta en trozos con número.', 'Cada trozo es un punto; lo parecido queda cerca.',
             'Imagen y audio entran al mismo mapa.', 'Un decodificador lo devuelve a píxeles, onda o cuadros.'],
    'm4t2': ['Todo parte como estática.', 'Tu prompt orienta cada paso.', 'En decenas de pasos se resta el ruido.',
             'Se decodifica a píxeles: formas, no letras.'],
    'm4t3': ['«16:00» pasa a «dieciséis horas».', 'Se marca el acento y la pausa.', 'El sonido se dibuja como mapa de frecuencias.',
             'El mapa se vuelve onda de audio.'],
    'm4t4': ['24 a 30 imágenes por segundo.', 'La persona y la luz no deben cambiar.', 'Cada generación dura pocos segundos.',
             'Un clip de 60 s se arma por secuencias.'],
    'm5t1': ['Un evento inicia el flujo.', 'Misma entrada, mismo resultado.', 'Lenguaje libre: útil, pero variable.',
             'Escribe, envía o agenda por API.'],
    'm5t2': ['Cada ejecución parte con un paquete.', 'Pares de nombre y valor.', 'El dato viaja solo al paso siguiente.',
             'Cada paso cuenta; hay tope mensual.'],
    'm5t3': ['Elige lo más probable, aunque no sepa.', 'Misma entrada, salidas distintas.', 'Alguien aprueba antes de enviar.',
             'Historial y aviso cuando falla.'],
}
