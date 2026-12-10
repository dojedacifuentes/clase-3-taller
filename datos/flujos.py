# -*- coding: utf-8 -*-
"""Diagramas de flujo animados para las láminas «Por dentro» de imagen, voz y video, y para «Así te clona» (10-12-2026).

Pedido: «las animaciones de clonación, de por qué clips cortos y de cómo se generan imágenes quedan pobres»; «diagrama de
flujo más esquemático que solo lineal»; «ojo con las letras: que se vean claras con el fondo»; «las ideas a un lado y la
imagen interactiva al otro, con parámetros de ingeniería del aprendizaje y diseño gráfico avanzado».

Cómo aplica los principios de diseño multimedia (Mayer, 2021):
- señalización: el nodo, la flecha y el paso del texto que corresponden se encienden juntos (data-s del esquema);
- contigüidad: cada nodo lleva su rótulo dentro; el resultado se ve en un monitor dentro del mismo diagrama;
- segmentación: cuatro estados que avanzan solos o con un clic en el paso;
- coherencia: sin adornos; fondos sólidos y letra blanca de 16 a 17 px en los nodos.
El monitor es un canvas que dibuja js/flujos.js según el estado.
"""

ICO = None   # lo pone t3.tecnica (el mismo ico() de armar.py)

ANCHO, ALTO = 720, 460


def _anc(n, lado):
    x, y, w, h = n['x'], n['y'], n['w'], n['h']
    return {'t': (x + w / 2, y), 'b': (x + w / 2, y + h), 'l': (x, y + h / 2), 'r': (x + w, y + h / 2),
            'tl': (x + w * .3, y), 'tr': (x + w * .7, y), 'bl': (x + w * .3, y + h), 'br': (x + w * .7, y + h),
            'lt': (x, y + h * .3), 'lb': (x, y + h * .7)}[lado]


def _camino(a, b, modo):
    (ax, ay), (bx, by) = a, b
    if modo == 'v':
        m = (ay + by) / 2
        return f'M{ax:.0f},{ay:.0f} V{m:.0f} H{bx:.0f} V{by:.0f}'
    if modo == 'h':
        m = (ax + bx) / 2
        return f'M{ax:.0f},{ay:.0f} H{m:.0f} V{by:.0f} H{bx:.0f}'
    if modo.startswith('lazo'):          # lazo por la derecha (o la izquierda) a una distancia
        d = float(modo[4:] or 34)
        xx = max(ax, bx) + d if d > 0 else min(ax, bx) + d
        return f'M{ax:.0f},{ay:.0f} H{xx:.0f} V{by:.0f} H{bx:.0f}'
    if modo == 'vh':
        return f'M{ax:.0f},{ay:.0f} V{by:.0f} H{bx:.0f}'
    if modo == 'hv':
        return f'M{ax:.0f},{ay:.0f} H{bx:.0f} V{by:.0f}'
    return f'M{ax:.0f},{ay:.0f} L{bx:.0f},{by:.0f}'


def _clases(s):
    return ' '.join(f'f{k}' for k in s)


def svg(nombre, nodos, aristas, monitor, alto=ALTO, ancho=ANCHO):
    """nodos: dict id → dict(x, y, w, h, t, sub, ico, s, forma='caja'|'rombo', tono='', ).
    aristas: (desde, lado, hasta, lado, modo, estados, rótulo, (rx, ry) del rótulo o None, punteada).
    monitor: dict(x, y, w, h, tipo, titulo)."""
    out = []
    for k, (a, la, b, lb, modo, s, rot, pos, punt) in enumerate(aristas):
        d = _camino(_anc(nodos[a], la), _anc(nodos[b], lb), modo)
        cl = f'ar {_clases(s)}' + (' punt' if punt else '')
        out.append(f'<g class="{cl}"><path id="{nombre}-a{k}" d="{d}" marker-end="url(#{nombre}-p)"/>'
                   f'<circle class="paq" r="5"><animateMotion dur="{1.6 + (k % 3) * .3:.1f}s" repeatCount="indefinite" rotate="auto">'
                   f'<mpath href="#{nombre}-a{k}"/></animateMotion></circle>')
        if rot:
            rx, ry = pos
            ancho_r = 8.2 * len(rot) + 18
            out.append(f'<g class="rot" transform="translate({rx},{ry})"><rect x="{-ancho_r / 2:.0f}" y="-13" width="{ancho_r:.0f}" height="26" rx="13"/>'
                       f'<text text-anchor="middle" y="5">{rot}</text></g>')
        out.append('</g>')
    for i, n in nodos.items():
        x, y, w, h = n['x'], n['y'], n['w'], n['h']
        cl = f'nd {_clases(n["s"])} {n.get("tono", "")}'
        if n.get('forma') == 'rombo':
            cx, cy = x + w / 2, y + h / 2
            fig = f'<path class="fondo" d="M{cx},{y} L{x + w},{cy} L{cx},{y + h} L{x},{cy} Z"/>'
            txt = (f'<text class="t" x="{cx}" y="{cy - (6 if n.get("sub") else -6)}" text-anchor="middle">{n["t"]}</text>'
                   + (f'<text class="sub" x="{cx}" y="{cy + 16}" text-anchor="middle">{n["sub"]}</text>' if n.get('sub') else ''))
        else:
            fig = f'<rect class="fondo" x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/>'
            tx = x + (48 if n.get('ico') else 16)
            ico = (f'<foreignObject x="{x + 12}" y="{y + h / 2 - 15}" width="30" height="30"><div class="nd-ico">{ICO(n["ico"])}</div></foreignObject>'
                   if n.get('ico') else '')
            txt = (ico + f'<text class="t" x="{tx}" y="{y + (h / 2 - 4 if n.get("sub") else h / 2 + 6)}">{n["t"]}</text>'
                   + (f'<text class="sub" x="{tx}" y="{y + h / 2 + 17}">{n["sub"]}</text>' if n.get('sub') else ''))
        out.append(f'<g class="{cl}">{fig}{txt}</g>')
    m = monitor
    out.append(f'<g class="mon"><rect class="mon-marco" x="{m["x"]}" y="{m["y"]}" width="{m["w"]}" height="{m["h"]}" rx="18"/>'
               f'<text class="mon-t" x="{m["x"] + 16}" y="{m["y"] + 26}">{m["titulo"]}</text>'
               f'<foreignObject x="{m["x"] + 10}" y="{m["y"] + 38}" width="{m["w"] - 20}" height="{m["h"] - 48}">'
               f'<canvas class="fl-mon" data-mon="{m["tipo"]}"></canvas></foreignObject></g>')
    defs = (f'<defs><marker id="{nombre}-p" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z"/></marker></defs>')
    return (f'<svg class="flujo-svg" viewBox="0 0 {ancho} {alto}" preserveAspectRatio="xMidYMid meet" role="img" '
            f'aria-label="Diagrama de flujo">{defs}{"".join(out)}</svg>')


# --------------------------------------------------------------------------------------------- imagen: difusión
# Columnas: izquierda x=12..226, derecha x=270..484, monitor x=540..750 (viewBox 760 × 460).
IZ, DE, W2, MON = 12, 270, 214, dict(x=540, y=20, w=210, h=420)


def difusion():
    N = {
        'p':   dict(x=IZ, y=20, w=W2, h=62, t='Tu prompt', sub='«oficina luminosa…»', ico='type', s=[1]),
        'enc': dict(x=IZ, y=132, w=W2, h=62, t='Codificador', sub='palabras → números', ico='braces', s=[1]),
        'r':   dict(x=IZ, y=250, w=W2, h=62, t='Ruido puro', sub='estática al azar', ico='waves', s=[0]),
        'mod': dict(x=DE, y=132, w=W2, h=110, t='El modelo', sub='predice el ruido', ico='cpu', s=[2], tono='fuerte'),
        'res': dict(x=DE, y=290, w=W2, h=62, t='Resta un poco', sub='queda más limpia', ico='minus', s=[2]),
        'dec': dict(x=DE, y=390, w=W2, h=56, t='Decodificador', sub='→ píxeles', ico='image', s=[3]),
    }
    A = [('p', 'b', 'enc', 't', 'v', [1], None, None, False),
         ('enc', 'r', 'mod', 'lt', 'h', [1, 2], 'guía', (248, 140), False),
         ('r', 'r', 'mod', 'lb', 'h', [0, 2], None, None, False),
         ('mod', 'b', 'res', 't', 'v', [2], None, None, False),
         ('res', 'r', 'mod', 'r', 'lazo24', [2], '× 50', (508, 254), False),
         ('res', 'b', 'dec', 't', 'v', [3], 'paso 50', (377, 371), False)]
    return svg('fdif', N, A, dict(MON, tipo='dif', titulo='Lo que se ve'), ancho=760)


# --------------------------------------------------------------------------------------------- voz
def voz():
    N = {
        'txt':  dict(x=IZ, y=20, w=W2, h=62, t='Tu texto', sub='«a las 16:00»', ico='text', s=[0]),
        'nor':  dict(x=IZ, y=126, w=W2, h=62, t='Normaliza', sub='→ «dieciséis horas»', ico='wand-sparkles', s=[0]),
        'fon':  dict(x=IZ, y=232, w=W2, h=62, t='Sílabas y acento', sub='re·u·NIÓN ‖ pausa', ico='audio-lines', s=[1]),
        'mue':  dict(x=DE, y=20, w=W2, h=62, t='Muestra de voz', sub='unos segundos', ico='mic', s=[2], tono='alerta'),
        'hue':  dict(x=DE, y=126, w=W2, h=62, t='Huella de voz', sub='timbre en números', ico='id-card', s=[2], tono='alerta'),
        'acu':  dict(x=DE, y=244, w=W2, h=72, t='Modelo acústico', sub='dibuja el sonido', ico='cpu', s=[2], tono='fuerte'),
        'voc':  dict(x=DE, y=372, w=W2, h=62, t='Vocoder', sub='mapa → onda', ico='volume-2', s=[3]),
    }
    A = [('txt', 'b', 'nor', 't', 'v', [0], None, None, False),
         ('nor', 'b', 'fon', 't', 'v', [1], None, None, False),
         ('fon', 'r', 'acu', 'l', 'h', [1, 2], None, None, False),
         ('mue', 'b', 'hue', 't', 'v', [2], 'con permiso', (377, 104), False),
         ('hue', 'b', 'acu', 't', 'v', [2], None, None, False),
         ('acu', 'b', 'voc', 't', 'v', [3], None, None, False)]
    return svg('fvoz', N, A, dict(MON, tipo='voz', titulo='Lo que se oye'), ancho=760)


# --------------------------------------------------------------------------------------------- video
def video():
    N = {
        'ref':  dict(x=IZ, y=20, w=W2, h=62, t='Prompt + imagen', sub='escena y personaje', ico='image', s=[0]),
        'gen':  dict(x=DE, y=20, w=W2, h=62, t='Genera cuadros', sub='24 por segundo', ico='film', s=[0, 1], tono='fuerte'),
        'coh':  dict(x=DE, y=124, w=W2, h=100, t='¿Coherentes?', sub='ropa, luz, rostro', forma='rombo', s=[1]),
        'clip': dict(x=DE, y=266, w=W2, h=62, t='Clip de 5 a 10 s', sub='mucho cómputo', ico='timer', s=[2]),
        'alc':  dict(x=IZ, y=248, w=W2, h=96, t='¿Ya son 60 s?', forma='rombo', s=[2, 3]),
        'mon':  dict(x=IZ, y=380, w=W2, h=60, t='Montaje', sub='CapCut o Canva', ico='scissors', s=[3]),
    }
    A = [('ref', 'r', 'gen', 'l', 'h', [0], None, None, False),
         ('gen', 'b', 'coh', 't', 'v', [1], None, None, False),
         ('coh', 'r', 'gen', 'r', 'lazo22', [1], 'no', (506, 120), False),
         ('coh', 'b', 'clip', 't', 'v', [1, 2], 'sí', (400, 246), False),
         ('clip', 'l', 'alc', 'r', 'h', [2], None, None, False),
         ('alc', 't', 'ref', 'b', 'v', [2], 'no: otra escena', (119, 165), False),
         ('alc', 'b', 'mon', 't', 'v', [3], 'sí', (142, 362), False)]
    return svg('fvid', N, A, dict(MON, tipo='vid', titulo='La línea de tiempo'), ancho=760)


# --------------------------------------------------------------------------------------------- clonación
def clonacion():
    N = {
        'gra':  dict(x=10, y=10, w=230, h=60, t='Grabas 2 a 5 min', sub='a cámara, buena luz', ico='video', s=[0]),
        'con':  dict(x=10, y=100, w=230, h=96, t='¿Consentimiento?', sub='video de la persona', forma='rombo', s=[0]),
        'blo':  dict(x=290, y=118, w=220, h=60, t='No se crea', sub='la herramienta lo frena', ico='circle-x', s=[0], tono='alerta'),
        'ent':  dict(x=10, y=230, w=230, h=60, t='Entrena tu gemelo', sub='rostro + timbre de voz', ico='cpu', s=[0], tono='fuerte'),
        'gui':  dict(x=290, y=230, w=220, h=60, t='Escribes el guion', sub='o subes un audio', ico='pen-line', s=[0]),
        'syn':  dict(x=150, y=320, w=230, h=60, t='Voz + labios', sub='cuadro a cuadro', ico='audio-lines', s=[0]),
    }
    A = [('gra', 'b', 'con', 't', 'v', [0], None, None, False),
         ('con', 'r', 'blo', 'l', 'h', [0], 'no', (265, 134), False),
         ('con', 'b', 'ent', 't', 'v', [0], 'sí', (150, 213), False),
         ('ent', 'b', 'syn', 'tl', 'v', [0], None, None, False),
         ('gui', 'b', 'syn', 'tr', 'v', [0], None, None, False)]
    M = dict(x=10, y=400, w=500, h=150, tipo='clon', titulo='La boca sigue a cada sílaba')
    return svg('fclon', N, A, M, alto=560, ancho=520)
