# -*- coding: utf-8 -*-
import t3
"""Láminas nuevas del 09-12-2026 (noche), pedidas por el usuario: los cuatro hacks con diagramas animados e interactivos
de formatos distintos (comparador, cadena con escenarios, bucle con auditoría, repositorio y panel, simulación de error),
la lámina de estadísticas «¿Por qué aprender esto?», la de clonación de voz y rostro, y los botones «En tu trabajo» y
«Profundiza» que abren una ventana sobre la misma lámina.

Imágenes: generadas el 09-12-2026 con Nano Banana 3 y GPT Image 2.6 (HeyGen); ver IMAGENES.md.
Los íconos son de Lucide (sin logos de herramientas). Los ejemplos de empresa y de personas son ficticios.
"""
import html

T = {'ia': 'IA', 'persona': 'Persona', 'auto': 'Automático', 'repo': 'Repositorio', 'pub': 'Publica'}


def _nodo(i, n):
    ico, herr, verbo, tipo, det = n[:5]
    img = n[5] if len(n) > 5 else ''
    pic = f'<img class="fl-img" src="img/{img}" alt="" loading="lazy">' if img else ''
    return (f'<li class="fl-n t-{tipo}" style="--i:{i}" tabindex="0" data-det="{html.escape(det)}" data-herr="{html.escape(herr)}">'
            f'<span class="fl-tipo">{T[tipo]}</span>{pic}<span class="fl-ico">{ICO(ico)}</span>'
            f'<b>{herr}</b><small>{verbo}</small></li>')


def _esc(i, nombre, forma, nodos, extra='', vuelta=None):
    """forma: linea | bucle (flecha de vuelta de nodo a nodo) | abanico (un origen y varias salidas) | html."""
    if forma == 'html':
        cuerpo = extra
    else:
        lis = ''.join(_nodo(k, n) for k, n in enumerate(nodos))
        arco = ''
        if forma == 'bucle' and vuelta:
            a, b, txt = vuelta
            arco = (f'<div class="fl-vuelta" style="--a:{a};--b:{b};--n:{len(nodos)}" aria-hidden="true">'
                    f'<span>↺ {txt}</span></div>')
        cuerpo = f'<ol class="fl-nodos" style="--n:{len(nodos)}">{lis}</ol>{arco}{extra}'
    return f'<div class="fl-esc forma-{forma}{" on" if i == 0 else ""}" data-nombre="{nombre}">{cuerpo}</div>'


def flujo(escenarios, d=2, pista='Toca una estación para ver qué hace'):
    tabs = ''.join(f'<button type="button" class="fl-tab{" on" if i == 0 else ""}" data-i="{i}">{e[0]}</button>'
                   for i, e in enumerate(escenarios)) if len(escenarios) > 1 else ''
    escs = ''.join(_esc(i, *e) for i, e in enumerate(escenarios))
    return (f'<div class="fl crece anim" style="--d:{d}" data-fl>'
            f'{f"<div class=fl-tabs role=tablist>{tabs}</div>" if tabs else ""}'
            f'<div class="fl-escenario">{escs}</div>'
            f'<p class="fl-det" aria-live="polite"><span class="fl-pista">{ICO("mouse-pointer-click")} {pista}</span></p></div>')


ICO = None  # lo pone armar.py
CAB = None


def barra_trabajo(lam, usos, profundo, img, d=6, extra=''):
    """Botones que abren ventanas sobre la misma lámina: usos reales en el trabajo y un concepto en profundidad."""
    filas = ''.join(f'<li><span class="ut-area">{a}</span><p><b>{t}</b> {x}</p></li>' for a, t, x in usos)
    pop_usos = (f'<template id="pop-uso-{lam}"><div class="pop-ancho pop-uso"><img class="pu-img" src="img/{img}" alt="">'
                f'<div><p class="kicker">En tu trabajo · casos de uso</p><ul class="pu-lista">{filas}</ul>'
                f'<p class="pu-nota">Casos de cargos típicos; los nombres y los datos de los ejemplos son inventados.</p></div></div></template>')
    tit, parrafos, dato = profundo
    pop_prof = (f'<template id="pop-prof-{lam}"><div class="pop-ancho pop-prof"><p class="kicker">Profundiza</p><h2>{tit}</h2>'
                + ''.join(f'<p>{p}</p>' for p in parrafos) +
                (f'<p class="pp-dato">{ICO("lightbulb")}<span>{dato}</span></p>' if dato else '') + '</div></template>')
    return (f'<div class="tb anim" style="--d:{d}">'
            f'<button type="button" class="tb-bot tb-uso" data-popup="uso-{lam}">{ICO("briefcase")}<span>En tu trabajo</span></button>'
            f'<button type="button" class="tb-bot tb-prof" data-popup="prof-{lam}">{ICO("book-open")}<span>Profundiza</span></button>'
            f'{extra}</div>{pop_usos}{pop_prof}')


def ilustra(img, pos='der'):
    return f'<img class="il-fondo il-{pos} no-pptx" src="img/{img}" alt="" aria-hidden="true">'


# ------------------------------------------------------------------------------------------------ estadísticas
def por_que(B, notas, fuente):
    stats = [
        (75, '%', 'de quienes trabajan con conocimiento ya usa IA generativa en su trabajo', 'Microsoft y LinkedIn, 2024',
         'La encuesta del Work Trend Index 2024 (31.000 personas, 31 países) encontró que el uso casi se duplicó en seis meses. '
         'Muchas personas la traen por su cuenta, sin pauta de su empresa: por eso importa saber usarla bien y con criterio.'),
        (66, '%', 'de los líderes no contrataría a alguien sin habilidades de IA', 'Microsoft y LinkedIn, 2024',
         'El mismo estudio: el 71 % preferiría contratar a una persona con menos experiencia pero con habilidades de IA, antes que '
         'a una con más experiencia y sin ellas.'),
        (39, '%', 'de quienes usan IA recibió capacitación de su empresa', 'Microsoft y LinkedIn, 2024',
         'La brecha: la exigencia sube, pero la formación no llega a la mayoría. Este curso cubre justamente esa distancia.'),
        (39, '%', 'de las habilidades centrales de un trabajo cambiará al 2030', 'Foro Económico Mundial, 2025',
         'El Informe sobre el futuro del empleo 2025 (más de 1.000 empleadores, 14 millones de trabajadores) pone «IA y big data» '
         'como la habilidad que más crece. El 63 % de los empleadores dice que la falta de habilidades es su mayor barrera.'),
    ]
    tarj = ''
    pops = ''
    for k, (n, u, t, f, det) in enumerate(stats):
        tarj += (f'<button type="button" class="pq-card anim" style="--d:{k + 2};--v:{n}" data-popup="pq-{k}">'
                 f'<span class="pq-anillo" aria-hidden="true"></span>'
                 f'<span class="pq-n" data-cuenta="{n}">{n}</span><span class="pq-u">{u}</span>'
                 f'<span class="pq-t">{t}</span><span class="pq-f">{f}</span><span class="pq-mas">{ICO("plus")}Ver más</span></button>')
        pops += f'<template id="pop-pq-{k}"><div class="pop-prof"><p class="kicker">{f}</p><h2>{n} {u} {t}</h2><p>{det}</p></div></template>'
    return f'''<section class="slide pq" data-titulo="¿Por qué aprender esto?" data-parte="{B['ap']}">
  <header class="cab"><p class="kicker anim">Apertura · El contexto laboral</p><h1 class="anim" style="--d:1">¿Por qué aprender esto en tu trabajo?</h1></header>
  <div class="pq-grid crece">{tarj}</div>
  {pops}
  {fuente('Microsoft y LinkedIn (2024), «2024 Work Trend Index Annual Report: AI at work is here. Now comes the hard part»; Foro Económico Mundial (2025), «The Future of Jobs Report 2025».')}
  {notas('Pregunta primero: «¿cuántos de ustedes ya usan IA en el trabajo, aunque nadie se lo haya pedido?». Luego muestra el 75 %.',
         'Toca cada número para abrir el detalle. Cierra con la brecha: se exige (66 %), pero se capacita poco (39 %). Hoy '
         'cerramos esa brecha haciendo piezas reales y un flujo con control humano.',
         'Los datos del Work Trend Index son de 2024 y de trabajadores del conocimiento de 31 países; los del Foro, de una encuesta a empleadores de 55 economías.')}
</section>'''


# ------------------------------------------------------------------------------------------------ clonación
def clonar(B, notas, fuente):
    import flujos as F
    F.ICO = ICO
    pasos = [('video', 'Grabas', 'Para un «gemelo digital» en HeyGen: un video tuyo hablando a cámara, con buena luz.'),
             ('shield-check', 'Consientes', 'HeyGen pide una grabación de consentimiento en vivo de la misma persona. Sin eso, no lo crea.'),
             ('cpu', 'Se entrena', 'El modelo aprende tu rostro, tus gestos y el timbre de tu voz: tu «gemelo digital».'),
             ('pen-line', 'Escribes', 'Solo el guion. O subes un audio grabado.'),
             ('audio-lines', 'Sincroniza', 'Genera la voz y mueve los labios cuadro a cuadro para que calcen con cada sílaba.')]
    lis = ''.join(f'<li class="cl-p anim" style="--d:{k + 2};--i:{k}"><span class="cl-n">{k + 1}</span><span class="cl-i">{ICO(i)}</span>'
                  f'<b>{t}</b><small>{x}</small></li>' for k, (i, t, x) in enumerate(pasos))
    barras = ''.join(f'<i style="--k:{k}"></i>' for k in range(28))
    return f'''<section class="slide cl" data-titulo="Así te clona una herramienta" data-parte="{B['m4t3']}">
  {CAB('Módulo 4 · Tema 3 · Voz, rostro y consentimiento', 'Así te clona una herramienta de avatares')}
  <div class="cl-grid crece">
    <ol class="cl-pasos">{lis}</ol>
    <div class="cl-demo cl-flujo esq esq-flujo anim cl-eva-bot" style="--d:4" data-s="0" role="button" tabindex="0" data-popup="cl-eva" aria-label="Así nació EVA">{F.clonacion()}<span class="cl-eva-chip">{ICO("mouse-pointer-click")} Clic en la onda: ¿y EVA?</span></div>
  </div>
  <template id="pop-cl-eva"><div class="pop-ancho pop-prof v7-pop cl-eva-pop"><p class="kicker">Otra vía · avatar de foto</p><h2>EVA no es un clon: nació de imágenes</h2>
    <div class="cl-eva-gal"><figure><img src="img/cl-eva-retrato.jpg" alt="EVA, retrato de frente"><figcaption>Retrato base</figcaption></figure><figure><img src="img/cl-eva-lab.jpg" alt="EVA sonriendo en un laboratorio"><figcaption>En el laboratorio</figcaption></figure><figure><img src="img/cl-eva-podcast.jpg" alt="EVA sentada con micrófono de podcast"><figcaption>En el podcast</figcaption></figure><figure><img src="img/eva-e2.jpg" alt="EVA con medio rostro robótico"><figcaption>Para un reel</figcaption></figure></div>
    <p>En vez de clonarme, creé a <b>EVA</b> desde cero: un retrato hecho con IA y después el mismo rostro en <b>varias posiciones y escenas</b>. Con esas imágenes, HeyGen arma un <b>avatar de foto</b> (parte con una foto; recomienda de 10 a 15).</p>
    <p>La voz es una voz fija, que no es la de una persona real. Así no expongo mi rostro ni mi voz, y siempre se declara que EVA es una IA.</p>
    <p class="pt-fte">HeyGen (07-12-2026), «Photo avatar vs. digital twin vs. avatar V vs. instant avatar», blog oficial.</p></div></template>
  <div class="banda anim" style="--d:8"><span class="ico-b">🔐</span><p><b>Solo tu voz y tu rostro, o los de alguien que lo autorizó por escrito.</b> Y avisa que es un avatar: quien lo ve tiene derecho a saberlo.</p></div>
  {fuente('ElevenLabs (2026), «Prohibited use policy»; HeyGen (07-12-2026), «Photo avatar vs. digital twin», consultado el 14-12-2026.')}
  {notas('Recorre los cinco pasos. El paso 2 es el que importa: las plataformas serias piden un video de consentimiento de la misma '
         'persona antes de crear el avatar, justamente para que nadie clone a otro.',
         'El diagrama de la derecha muestra el camino, con la decisión que importa: sin consentimiento no se crea. Abajo, la sincronía: la onda del audio manda y la boca toma la forma de cada sílaba (los «visemas»). Es un esquema, no un avatar real.',
         'Usos en el trabajo: un mensaje de bienvenida que se actualiza cada mes sin volver a grabar; el mismo aviso en otro idioma con tu voz; '
         'una cápsula de capacitación. Riesgos: suplantación, desinformación, y el derecho de la persona sobre su imagen y su voz.',
         'Clic en el diagrama (la onda): se abre cómo nació EVA, la otra vía. No un clon: EVA es una IA, creada con imágenes en varias posiciones y un avatar de foto de HeyGen. Cuenta tu experiencia.')}
</section>'''


# ------------------------------------------------------------------------------------------------ hacks
def hack1(B, notas, fuente):
    motores = [
        ('Nano Banana 3', 'Google · en Gemini y Flow', 'Edita por conversación sin perder lo que ya estaba: cambias la luz o la ropa y el resto queda igual. Admite hasta 14 imágenes de referencia.'),
        ('GPT Image', 'OpenAI · en ChatGPT', 'Respeta mejor el texto dentro de la imagen y las composiciones con varias piezas: útil para diagramas y afiches con letras.'),
        ('Seedream', 'ByteDance', 'Imágenes en alta resolución y por lotes; se usa como fotograma clave para luego animar con su modelo de video.'),
        ('Flow', 'Google · imagen y video', 'Junta en un mismo lugar las imágenes de Nano Banana y los clips de Veo: de la foto al movimiento.'),
    ]
    chips = ''.join(f'<button type="button" class="mo-chip{" on" if k == 0 else ""}" data-i="{k}"><b>{m}</b><small>{o}</small></button>'
                    for k, (m, o, _) in enumerate(motores))
    fichas = ''.join(f'<p class="mo-ficha{" on" if k == 0 else ""}" data-i="{k}">{ICO("sparkles")}<span><b>{m}:</b> {x}</span></p>'
                     for k, (m, _, x) in enumerate(motores))
    prompt = ('Foto para una campaña interna de pausas activas: una trabajadora de unos 30 años estira los brazos junto a su '
              'escritorio, luz cálida de tarde, plantas, ambiente tranquilo, espacio libre arriba para el titular. Sin texto.')
    return f'''<section class="slide hk hk1" data-titulo="Hack 1" data-parte="{B['m4t2']}">
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack 1 de 5</span> Módulo 4 · Tema 2</p><h1 class="anim" style="--d:1">Un prompt, dos motores: compáralos antes de elegir</h1></header>
  <div class="hk1-grid crece">
    <div class="hk1-izq anim" style="--d:2">
      <p class="mini-et">El mismo prompt</p>
      <p class="hk1-prompt mono">{prompt}</p>
      <div class="mo-chips" role="tablist">{chips}</div>
      {fichas}
    </div>
    <div class="hk1-der anim" style="--d:3">
    <div class="hk1-vistas" role="tablist"><button type="button" class="hk1-v on" data-v="cmp">Dos motores</button><button type="button" class="hk1-v" data-v="idv">Tres identidades</button></div>
    <figure class="cmp">
      <div class="cmp-marco">
        <img src="img/ej-gpt-pausas.jpg" alt="Resultado de GPT Image 2.6: trabajadora estirándose en su escritorio, luz de atardecer.">
        <div class="cmp-arriba"><img src="img/ej-nb3-pausas.jpg" alt="Resultado de Nano Banana 3: trabajadora de pie estirándose junto a la ventana."></div>
        <span class="cmp-linea" aria-hidden="true"></span>
        <span class="cmp-et cmp-a">Nano Banana 3</span><span class="cmp-et cmp-b">GPT Image 2.6</span>
        <input class="cmp-rango" type="range" min="0" max="100" value="50" aria-label="Deslizar para comparar las dos imágenes">
      </div>
      <figcaption>Arrastra la línea · generadas el 09-12-2026 con el mismo prompt, sin retoque</figcaption>
    </figure>
    <div class="idv" hidden><figure class="idv-p" style="--k:0"><img src="img/idv-corporativa.jpg" alt="Afiche «Pausa activa · 15:00» con identidad Corporativa."><figcaption><b>Corporativa</b><span>azul marino, mucho blanco, letra fina</span></figcaption></figure><figure class="idv-p" style="--k:1"><img src="img/idv-ilustrada.jpg" alt="Afiche «Pausa activa · 15:00» con identidad Ilustrada cálida."><figcaption><b>Ilustrada cálida</b><span>vector plano, terracota y verde</span></figcaption></figure><figure class="idv-p" style="--k:2"><img src="img/idv-energica.jpg" alt="Afiche «Pausa activa · 15:00» con identidad Enérgica."><figcaption><b>Enérgica</b><span>magenta y lima, letra gruesa</span></figcaption></figure><p class="idv-cap">Misma foto, tres marcas: cambian <b>paleta, letra y tratamiento</b>.</p></div>
    </div>
  </div>
  {fuente('Sitios oficiales de Google (Gemini y Flow), OpenAI (ChatGPT) y ByteDance Seed (Seedream), consultados el 09-12-2026. Imágenes generadas para esta lámina.')}
  {notas('El hack: antes de quedarte con la primera imagen, prueba el mismo prompt en dos motores y compara. Arrastra la línea.',
         'Qué mirar: ¿cuál deja espacio para el titular?, ¿cuál se ve más natural?, ¿qué sesgo hay (siempre una mujer joven estirándose)? '
         'Las dos se hicieron de verdad el 09-12-2026 con el prompt de la izquierda (Nano Banana 3 y GPT Image 2.6, vía HeyGen).',
         '«Tres identidades»: la misma foto convertida en afiche con tres identidades visuales (Nano Banana 3, 10-12-2026). Pregunta: ¿cuál calza con la marca de tu empresa y qué palabras del prompt lo lograron? Toca cada motor para ver para qué sirve mejor. Los nombres y versiones cambian rápido: lo que dura es el hábito de comparar.')}
  {t3.empo('¿Seis dedos? Conmovedor. Pidan mejor, <i>homo sapiens</i>.', 'empo-hist empo-arriba', 'empo-critico')}
</section>'''


def CONSISTENTE():
    tips = [('compass', 'Dirección antes', 'Estilo, paleta, luz y personaje en una ficha que pegas en cada pedido.'),
            ('clapperboard', 'Guion por planos', 'Una tabla «se ve / se oye», con una acción por plano.'),
            ('images', 'Primer y último cuadro', 'Con dos imágenes, pide que el clip parta en la primera y termine en la segunda.'),
            ('user-round', 'Mismas referencias', 'Las mismas imágenes del personaje o producto en todos los clips.'),
            ('link-2', 'Encadena', 'El último cuadro de un clip es el primero del siguiente.')]
    li = ''.join(f'<li style="--k:{k}"><span>{ICO(i)}</span><div><b>{t}</b><small>{x}</small></div></li>' for k, (i, t, x) in enumerate(tips))
    return (f'<div class="v7-cons"><ol class="v7-cons-l">{li}</ol><div class="v7-cons-d"><div class="v7-cons-v">'
            '<figure><img src="img/empo-cuadro-1.jpg" alt="Primer cuadro: EMPO apagado, con los ojos sin luz."><figcaption>Primer cuadro<small>apagado y en paz</small></figcaption></figure>'
            '<figure class="v7-cons-clip"><video src="video/empo-cuadros.mp4" poster="img/empo-cuadro-1.jpg" loop muted playsinline preload="none" data-video-lamina '
            'aria-label="Clip: EMPO se enciende, abre los ojos y saluda."></video>'
            f'<figcaption class="v7-cons-m">{ICO("sparkles")}<small>la IA inventa solo el medio</small></figcaption></figure>'
            '<figure><img src="img/empo-cuadro-2.jpg" alt="Último cuadro: EMPO despierto, saludando con la mano."><figcaption>Último cuadro<small>saludando, a su pesar</small></figcaption></figure></div>'
            '<p class="v7-cons-empo"><img src="img/empo-critico.webp" alt=""><span>Me despertaron solo para mostrarles dos cuadros. De nada, <i>homo sapiens</i>.</span></p></div></div>')


def hack2(B, notas, fuente):
    esc = [
        ('Clip de producto', 'linea', [
            ('image', 'Nano Banana 3', 'fotograma inicial', 'ia', 'Haces la foto del primer cuadro. Así controlas cómo se ve todo el clip antes de animar.', 'ej-nb3-pausas.jpg'),
            ('film', 'Gemini Omni en Google Flow', 'anima el clip con sonido', 'ia', 'Subes la foto como primer cuadro y describes el movimiento: «se estira, sonríe, la cámara se acerca». Gemini Omni genera el clip con audio; Veo 3.1 Lite queda como alternativa más económica.'),
            ('scissors', 'CapCut', 'une tomas y subtítulos', 'auto', 'Juntas dos o tres clips, pones subtítulos automáticos y la música baja.'),
            ('user-check', 'Tú', 'revisas y firmas', 'persona', 'Miras manos, caras y texto, y llenas la ficha de uso ético con la licencia de cada pieza.'),
            ('upload', 'Intranet', 'se publica', 'pub', 'Lo subes donde lo verá tu equipo, con «hecho con IA» en la descripción.')]),
        ('Avatar que presenta', 'bucle', [
            ('message-square-text', 'ChatGPT', 'guion de 40 s', 'ia', 'Pides un guion para el oído: oraciones cortas, una idea por oración.'),
            ('mic', 'ElevenLabs', 'voz', 'ia', 'Conviertes el guion en locución con una voz prediseñada o tu voz clonada (con tu consentimiento).'),
            ('video', 'HeyGen', 'avatar con labios sincronizados', 'ia', 'Tu avatar dice el guion: la herramienta mueve los labios cuadro a cuadro para que calcen con el audio.'),
            ('user-check', 'Jefatura', 'aprueba o devuelve', 'persona', 'Si algo no calza, vuelve al guion. Nada sale sin una persona que lo apruebe.'),
            ('send', 'Correo', 'se envía', 'pub', 'Sale a tu equipo con la etiqueta «video con avatar».')], '', (3, 0, 'devuelve al guion')),
        ('De minuta a video', 'linea', [
            ('file-text', 'Docs', 'tu minuta', 'auto', 'Partes de algo que ya existe: la minuta de la reunión, sin datos personales.'),
            ('book-open', 'Gemini Notebook', 'resumen en video', 'ia', 'Subes la minuta como fuente y pides «Resumen en video»: arma láminas narradas desde tu documento.'),
            ('scissors', 'CapCut', 'recorte a 60 s', 'auto', 'Cortas a lo esencial: apertura, tres puntos y el llamado a la acción.'),
            ('user-check', 'Tú', 'verificas datos', 'persona', 'Comparas cada cifra con la minuta original: la IA puede resumir mal.'),
            ('users', 'Equipo', 'lo ve quien faltó', 'pub', 'Quien no estuvo en la reunión se pone al día en un minuto.')]),
        ('Que salga consistente', 'html', [], CONSISTENTE()),
    ]
    return f'''<section class="slide hk hk2" data-titulo="Hack 2" data-parte="{B['m4t4']}">
  {ilustra('il-clip.jpg')}
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack 2 de 5</span> Módulo 4 · Tema 4</p><h1 class="anim" style="--d:1">Tres atajos para pasar de una idea a un video</h1></header>
  {flujo(esc)}
  {fuente('Ayuda de Google Flow (Omni Flash y Veo 3.1 Lite) y de Gemini Notebook, HeyGen, ElevenLabs y CapCut, consultados el 14-12-2026.')}
  {notas('Cambia de pestaña para ver tres flujos distintos. Cada estación se ilumina sola; tócala para explicar qué hace.',
         'Clip de producto: la clave es hacer primero la imagen y usarla como primer cuadro del video; así no dependes del azar. En Google, el video lo hace ahora Gemini Omni; Veo 3.1 Lite queda como alternativa económica.',
         'Avatar: fíjate en la flecha de vuelta: si la jefatura no aprueba, vuelve al guion. Minuta a video: lo más rápido, pero hay que verificar cifras.',
         'Pestaña «Que salga consistente»: los cinco tips para que el video no cambie de cara ni de estilo entre clips. El más útil: si tienes dos imágenes, pide que el clip parta en la primera y termine en la segunda.')}
</section>'''


def hack3(B, notas, fuente):
    flujo_n = [
        ('message-square-text', 'ChatGPT', 'idea y prompt', 'ia', 'Le cuentas la campaña de la semana y te ayuda a escribir el pedido completo: público, tono, formato y qué evitar.'),
        ('wand-sparkles', 'Claude', 'ejecuta: guion y post', 'ia', 'Con ese prompt redacta el guion del video y los textos para cada red, siguiendo la guía de marca.'),
        ('scan-eye', 'Gemini', 'audita', 'ia', 'Otra IA revisa con una rúbrica: datos inventados, tono, sesgo, largo. Si falla, devuelve a Claude con los cambios.'),
        ('cpu', 'Claude Code + MCP', 'pide el video a HeyGen', 'auto', 'Por un conector MCP, Claude Code le pide el video a la plataforma de avatares y lo guarda en Drive.', 'il-clip.jpg'),
        ('user-check', 'Persona', 'aprueba', 'persona', 'Nada se publica sin que una persona con cargo lo apruebe en el panel.'),
        ('calendar-check', 'Programador', 'publica el martes 10:00', 'pub', 'Queda programado en el calendario de redes (Buffer, Metricool o Make).')]
    repo = '''<div class="rp">
      <div class="rp-term mono"><span class="rp-ps">$</span> claude "crea un repo con una skill que haga la pieza semanal: guion, auditoría, video y programación"</div>
      <ul class="rp-arbol mono">
        <li style="--k:0">{f} <b>pieza-semanal/</b> <em>repositorio en GitHub</em></li>
        <li style="--k:1" class="h">├ <b>CLAUDE.md</b> <em>reglas: tono, marca, datos inventados, quién aprueba</em></li>
        <li style="--k:2" class="h">├ <b>.claude/skills/pieza-semanal/SKILL.md</b> <em>los pasos del flujo, escritos una vez</em></li>
        <li style="--k:3" class="h">├ <b>prompts/</b> <em>idea.md · guion.md · auditoria.md</em></li>
        <li style="--k:4" class="h">├ <b>.mcp.json</b> <em>conectores: video, Drive, calendario</em></li>
        <li style="--k:5" class="h">├ <b>panel/index.html</b> <em>el estado de cada pieza</em></li>
        <li style="--k:6" class="h">└ <b>.github/workflows/semanal.yml</b> <em>lunes 9:00: corre el flujo y deja todo «por aprobar»</em></li>
      </ul>
      <p class="rp-clave">{r} <span><b>Repetible:</b> la próxima semana solo cambias el tema. Cualquiera del equipo lo corre igual.</span></p>
    </div>'''.format(f=ICO('folder-open'), r=ICO('repeat'))
    cols = [('Idea', 'lightbulb'), ('Borrador', 'wand-sparkles'), ('Auditado', 'scan-eye'), ('Video', 'video'), ('Por aprobar', 'user-check'), ('Programado', 'calendar-check')]
    panel = ('<div class="pn"><div class="pn-cols">' +
             ''.join(f'<div class="pn-col" style="--k:{k}"><p>{ICO(i)}{t}</p></div>' for k, (t, i) in enumerate(cols)) +
             '</div><div class="pn-tarj" aria-hidden="true"><img src="img/ej-nb3-pausas.jpg" alt=""><span><b>Pausas activas</b><small>semana 51 · RR. HH.</small></span></div>'
             '<div class="pn-fijas"><span class="pn-f" style="--c:5"><b>Reciclaje</b> programado · mar 10:00</span>'
             '<span class="pn-f" style="--c:4"><b>Turnos de diciembre</b> por aprobar</span><span class="pn-f" style="--c:2"><b>Onboarding</b> auditado · 2 cambios</span></div>'
             f'<p class="rp-clave">{ICO("gauge")} <span><b>El panel</b> muestra en qué estación va cada pieza y quién la tiene. Claude Code lo armó desde el repositorio.</span></p></div>')
    esc = [('El flujo', 'bucle', flujo_n, '', (2, 1, 'si falla, corrige')),
           ('El repositorio', 'html', [], repo), ('El panel', 'html', [], panel)]
    return f'''<section class="slide hk hk3" data-titulo="Hack 3" data-parte="{B['m5t2']}">
  {ilustra('il-flujo-auto.jpg')}
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack 3 de 5</span> Módulo 5 · Tema 2</p><h1 class="anim" style="--d:1">Cuatro IA en cadena, un repositorio y un panel: un proceso repetible</h1></header>
  {flujo(esc)}
  {fuente('Documentación de Claude Code (skills, MCP y GitHub Actions) y de Model Context Protocol, consultada el 09-12-2026. Ejemplo ficticio.')}
  {notas('Ejemplo ficticio: el equipo de RR. HH. de una empresa inventada publica una pieza semanal de bienestar.',
         'Pestaña 1, el flujo: cada IA hace lo que mejor hace. ChatGPT ayuda a pedir, Claude ejecuta, Gemini audita (y devuelve si falla), '
         'Claude Code usa un conector MCP para pedir el video a la plataforma de avatares, una persona aprueba y el programador publica.',
         'Pestaña 2, el repositorio: lo que lo hace repetible. Claude Code crea el repositorio con las reglas (CLAUDE.md), la skill con los pasos, '
         'los prompts y los conectores; GitHub lo corre cada lunes y deja todo «por aprobar».',
         'Pestaña 3, el panel: el estado de cada pieza a la vista. La idea para el curso: no hace falta llegar a esto hoy, pero el camino es el mismo '
         'que el flujo de Rosa: pasos claros, datos con nombre y una persona que revisa.')}
  {t3.empo('Automaticé mi trabajo. Ahora me quejo a tiempo completo.', 'empo-hist empo-arriba', 'empo-hamaca')}
</section>'''


def hack4(B, notas, fuente):
    nodos = [
        ('wand-sparkles', 'Claude', 'redacta el aviso', 'ia', 'Escribe el aviso de cambio de turno a partir de la planilla.'),
        ('scan-eye', 'Gemini', 'audita con rúbrica', 'ia', 'Revisa fechas contra la planilla, tono y datos personales. Atrapa los errores evidentes.'),
        ('user-check', 'Supervisora', 'aprueba', 'persona', 'Lee lo que la auditoría no puede saber: el contexto. ¿Es el momento? ¿A quién le afecta?'),
        ('send', 'Correo', 'sale al equipo', 'pub', 'Se envía solo lo aprobado, con registro de quién aprobó.')]
    botones = (f'<div class="hk-sim"><button type="button" class="hk-sim-bot" data-err="1">{ICO("triangle-alert")} Error evidente: fecha cambiada</button>'
               f'<button type="button" class="hk-sim-bot" data-err="2">{ICO("eye-off")} Error sutil: tono inadecuado</button>'
               f'<p class="hk-sim-res" aria-live="polite"></p></div>')
    return f'''<section class="slide hk hk4" data-titulo="Hack 5" data-parte="{B['m5t3']}">
  {ilustra('il-control.jpg')}
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack 5 de 5</span> Módulo 5 · Tema 3</p><h1 class="anim" style="--d:1">Una IA audita a otra; una persona decide</h1></header>
  {flujo([('Auditoría cruzada', 'linea', nodos, botones), ('Checkpoint y bitácora', 'html', [], __import__('v7').bitacora_html())], pista='Simula un error y mira dónde lo atrapan')}
  {fuente('NIST (2024), «AI risk management framework: Generative AI profile»; Grupo independiente de expertos de alto nivel sobre IA (2019), «Directrices éticas para una IA fiable».')}
  {notas('El hack: pedirle a una segunda IA que revise con una rúbrica atrapa los errores evidentes y ahorra tiempo a quien revisa.',
         'Toca «Error evidente»: la auditoría lo detiene. Toca «Error sutil»: pasa la auditoría y lo atrapa la persona. Por eso la persona no se reemplaza: la IA no conoce el contexto.',
         'Pregunta al chat: ¿qué error de tu trabajo solo notaría una persona?',
         'Pestaña «Checkpoint y bitácora»: cómo cambiar un flujo sin romperlo (copia que funciona, un cambio a la vez, prueba con datos inventados, anotar) y la bitácora de versiones. La v1.3 falló la prueba y se volvió a la v1.2: eso es un checkpoint. Trazabilidad: cada envío sabe qué versión lo hizo y quién aprobó.')}
</section>'''
