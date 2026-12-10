# -*- coding: utf-8 -*-
"""Piezas nuevas del taller 3 (pedido del 09-12-2026, segunda vuelta):

- portadillas tecnológicas hechas en Flow, sin logos y con una animación propia de cada tema;
- una lámina «Por dentro» por tema: cómo funciona la tecnología, con pasos que se abren al hacer clic;
- el simulador del flujo de Rosa (los datos viajan entre los pasos y se ven al hacer clic);
- EMPO, la mascota de Empoderatech, en pequeño.
Lo usa datos/armar.py.
"""


def empo(texto, clase='', img=None):
    """EMPO pequeño con un globo de texto. Es decorativo: no se hace clic en él.
    Tono (10-12-2026): robot que se cree intelectualmente superior, quejumbroso y cansado, pero gracioso.
    Con img, una escena de «El lunes de EMPO» (empo-cafe, empo-critico, empo-hamaca, empo-manta)."""
    fig = (f'<img class="empo-v empo-esc" src="img/{img}.webp" alt="" loading="lazy">' if img else
           f'<video class="empo-v" src="img/empo-habla.webm" poster="img/empo-1.webp" autoplay loop muted playsinline></video>')
    if isinstance(texto, (list, tuple)):          # diálogo: las frases rotan en el globo (js/clase3.js)
        lineas = ''.join(f'<span class="eg-l{" on" if k == 0 else ""}">{x}</span>' for k, x in enumerate(texto))
        return f'<div class="empo-tip no-pptx {clase}" aria-hidden="true">{fig}<p class="empo-globo empo-dialogo">{lineas}</p></div>'
    return f'<div class="empo-tip no-pptx {clase}" aria-hidden="true">{fig}<p class="empo-globo">{texto}</p></div>'


# estructura 3D de cada portadilla (js/exp-portadilla-t3.js) según el efecto que tenía
MODO_P3D = {'red': 'red', 'particulas': 'ruido', 'onda': 'onda', 'cabezal': 'cinta', 'grilla': 'grilla', 'paquetes': 'paquetes', 'escaner': 'escaner'}


def seccion_t3(B, ico, notas, clave, num, kicker, titulo, pregunta, img, fx):
    return f'''<section class="slide seccion t3-sec" data-titulo="{titulo}" data-parte="{B[clave]}" data-pie="no">
  <img class="fondo-img t3-sec-img" src="img/{img}" alt="">
  <div class="t3-vivo no-pptx" aria-hidden="true"><i class="t3-halo"></i><i class="t3-sujeto" style="background-image:url(img/{img})"></i><i class="t3-brillo"></i></div>
  <canvas class="t3-fx no-pptx" data-fx="{fx}" aria-hidden="true"></canvas>
  <div class="p3d no-pptx" data-exp="p3d" data-modo="{MODO_P3D.get(fx, 'red')}" data-img="img/{img}" aria-hidden="true"><canvas width="1280" height="720"></canvas></div>
  <div class="t3-sec-velo" aria-hidden="true"></div>
  <div class="t3-scan no-pptx" aria-hidden="true"></div>
  <div class="sec-cont">
    <p class="sec-num v3-num no-pptx anim" aria-hidden="true">{num:02d}</p>
    <div class="sec-txt">
      <p class="kicker anim" style="--d:1">{kicker}</p>
      <h1 class="titulo-xl anim" style="--d:2">{titulo}</h1>
      <p class="lead sec-pregunta anim" style="--d:3">{pregunta}</p><p class="ps-chat sec-chat anim" style="--d:4">{ico('message-circle')}<span>Responde en el chat</span></p>
    </div>
  </div>
  {notas('<b>Abre con la pregunta:</b> que respondan en el chat; lee dos o tres respuestas y conversa un par de minutos antes de explicar.',
         '<b>Apertura de unos 6 segundos:</b> una chispa sigue al mouse; con un clic o Enter (o sola, al segundo y medio) estalla en partículas que arman la estructura del tema y, después, la imagen de la portadilla, que queda viva y se mueve con el mouse. S salta al final y A la repite.', 'La imagen se hizo en Google Flow (Nano Banana 2.1); la animación es propia de la presentación.')}
</section>'''


# ---------------------------------------------------------------------------------------------- «Por dentro»
# (clave, kicker, título, visual, pasos [(ícono, nombre, explicación)], idea clave, fuente, notas, texto de EMPO)
TEC = {
    'm4t1': ('Por dentro · Módulo 4 · Tema 1', '¿Cómo un solo modelo hace texto, imagen y sonido?', 'red',
             [('type', 'Tokens', 'Tu pedido se corta en <b>tokens</b>: trozos de palabra que el modelo convierte en números.'),
              ('network', 'Un mapa de significados', 'Cada token es un <b>vector</b>: un punto en un mapa de miles de dimensiones donde «afiche» queda cerca de «cartel».'),
              ('layers', 'Varios formatos, un mismo mapa', 'Un modelo <b>multimodal</b> lleva también trozos de imagen y de audio a ese mapa: por eso puede mirar una foto y describirla.'),
              ('sparkles', 'Vuelta al formato', 'Un <b>decodificador</b> para cada formato traduce de vuelta: píxeles, una onda de sonido o cuadros de video.')],
             'El modelo aprendió de millones de obras: por eso cada herramienta fija en sus términos qué puedes hacer con lo que genera.',
             'Vaswani et al. (2017), «Attention is all you need»; OMPI (2024), «IA generativa: cómo abordar la propiedad intelectual».',
             ['Explica sin fórmulas: lo que importa es que todo, texto, imagen o sonido, termina como números en un mismo «mapa».',
              'Haz clic en cada paso. El cierre conecta con el tema: por eso la licencia no la pone el modelo sino la empresa que lo ofrece.'],
             'Todo termina siendo números: así un mismo modelo «entiende» texto, imagen y sonido.'),
    'm4t2': ('Por dentro · Módulo 4 · Tema 2', '¿Cómo nace una imagen desde el ruido?', 'difusion',
             [('waves', 'Ruido puro', 'La imagen parte como <b>ruido aleatorio</b>, como la estática de un televisor.'),
              ('type', 'Tu texto guía', 'Un codificador convierte tu prompt en vectores que <b>orientan cada paso</b>.'),
              ('wand-sparkles', 'Quitar ruido, paso a paso', 'En decenas de pasos el modelo <b>predice el ruido y lo resta</b>: primero aparecen formas, después detalles.'),
              ('image', 'La imagen final', 'Se decodifica a píxeles. Las letras salen raras porque el modelo <b>dibuja formas, no escribe</b>.')],
             'Si en los datos casi siempre una misma persona hace la tarea, la imagen lo repite: por eso revisas quién actúa y quién mira.',
             'Ho, Jain y Abbeel (2020), «Denoising diffusion probabilistic models»; Rombach et al. (2022), «High-resolution image synthesis with latent diffusion models».',
             ['Haz clic en los cuatro pasos: la imagen de la derecha pasa del ruido a la imagen limpia.',
              'Dos consecuencias prácticas para la actividad 2: pedir la imagen sin texto (el título va en Canva) y revisar sesgos.'],
             'Ruido → formas → detalles. Por eso el texto mejor lo pones tú en Canva.'),
    'm4t3': ('Por dentro · Módulo 4 · Tema 3', '¿Cómo se convierte un texto en una voz?', 'onda',
             [('text', 'Texto normalizado', '«16:00» pasa a «dieciséis horas»; las siglas se deletrean o se leen como palabra.'),
              ('audio-lines', 'Sonidos y entonación', 'Se decide cómo suena cada sílaba, <b>dónde va el acento</b> y dónde la pausa.'),
              ('bar-chart-3', 'Espectrograma', 'Un modelo acústico <b>dibuja el sonido</b> como un mapa de frecuencias en el tiempo.'),
              ('volume-2', 'Vocoder', 'Otro modelo convierte ese mapa en una <b>onda de audio</b> de miles de muestras por segundo.')],
             'Clonar una voz pide solo unos segundos de grabación: por eso la voz de otra persona va siempre con su consentimiento por escrito.',
             'Shen et al. (2018), «Natural TTS synthesis by conditioning WaveNet on mel spectrogram predictions»; ElevenLabs (2026), «Prohibited use policy».',
             ['Si escribes «Ud.» o «16:00», la voz tiene que adivinar cómo leerlo: por eso el guion se escribe como se dice.',
              'La puntuación es la partitura: comas y puntos marcan las pausas de la voz.'],
             'Escribe como se dice: la voz lee la puntuación como si fuera una partitura.'),
    'm4t4': ('Por dentro · Módulo 4 · Tema 4', '¿Por qué los clips con IA son tan cortos?', 'cinta',
             [('film', 'Cuadros', 'Un video son <b>24 a 30 imágenes por segundo</b>: un minuto son más de 1 400 imágenes.'),
              ('git-compare', 'Coherencia en el tiempo', 'El modelo genera los cuadros juntos y cuida que <b>la persona y la luz no cambien</b> de uno al siguiente.'),
              ('timer', 'Clips cortos', 'Mantener esa coherencia cuesta mucho cómputo: cada generación dura <b>pocos segundos</b>.'),
              ('scissors', 'Montaje', 'Por eso un clip de 60 s <b>se arma por secuencias</b> que se unen en CapCut o Canva.')],
             'Con imágenes fijas, voz y música ya tienes un clip de 60 s: el movimiento generado es un extra, no un requisito.',
             'Ho et al. (2022), «Video diffusion models»; OpenAI (2024), «Video generation models as world simulators».',
             ['La cinta de la derecha muestra los cuadros: haz clic en cada paso.',
              'Conecta con la actividad 4: guion por secuencias, una idea por secuencia, y montaje.'],
             '60 segundos son más de 1 400 imágenes: por eso se monta por secuencias.'),
    'm5t1': ('Por dentro · Módulo 5 · Tema 1', '¿Qué hace por dentro un automatizador?', 'reglas',
             [('zap', 'Disparador', 'Un evento <b>inicia el flujo</b>: una hora, un correo nuevo, una fila nueva en la planilla.'),
              ('git-branch', 'Reglas', 'Condiciones «si…, entonces…»: con la misma entrada <b>siempre hacen lo mismo</b>.'),
              ('sparkles', 'Paso con IA', 'Donde hay texto libre (resumir, clasificar, redactar) entra un modelo: útil, pero <b>probabilístico</b>.'),
              ('send', 'Acción', 'Escribe en la planilla, envía el correo o crea el evento a través de la <b>API</b> de cada servicio.')],
             'Lo repetitivo y con reglas claras se automatiza con reglas; la IA entra solo donde hay lenguaje que interpretar.',
             'University of Bath (s. f.), «Automation standards for Microsoft Power Automate»; NIST (2023), «AI RMF 1.0».',
             ['Diferencia clave: una regla es determinista (siempre da lo mismo); la IA puede dar respuestas distintas a la misma entrada.',
              'Por eso en la matriz pesa tanto el riesgo: cuanto más decide la IA sola, más supervisión.'],
             'Reglas para lo predecible; IA solo donde hay lenguaje.'),
    'm5t2': ('Por dentro · Módulo 5 · Tema 2', 'Lo que viaja entre los pasos: datos con nombre', 'json',
             [('clock', 'El disparador entrega un paquete', 'Cada ejecución parte con un <b>paquete de datos</b>: la fila, el correo o la hora que lo inició.'),
              ('braces', 'JSON', 'Ese paquete va en <b>JSON</b>: pares de nombre y valor, como <code>"hora": "10:30"</code>.'),
              ('link-2', 'Mapear campos', 'En el paso siguiente eliges <code>{{nombre}}</code> o <code>{{hora}}</code>: <b>el dato viaja solo</b>, no lo copias.'),
              ('gauge', 'Operaciones', 'Cada paso que corre cuenta como una <b>operación</b>; los planes gratuitos tienen un tope al mes.')],
             'Si un paso falla, mira qué recibió y qué entregó: casi siempre el error está en un campo vacío o mal mapeado.',
             'Bray (2017), «The JavaScript Object Notation (JSON) data interchange format» (RFC 8259); Zapier (2026), «Send data between steps by mapping fields».',
             ['Muestra el paquete JSON de la derecha: así ve Make la fila de la planilla.',
              'La lámina siguiente es el simulador del flujo de Rosa: ahí se ve viajar el paquete de un paso a otro.'],
             'Un flujo es un paquete de datos que pasa de mano en mano.'),
    'm5t3': ('Por dentro · Módulo 5 · Tema 3', '¿Por qué la IA se equivoca con tanta seguridad?', 'control',
             [('dices', 'Predice, no sabe', 'Elige la continuación <b>más probable</b>; si no tiene el dato, igual completa: eso es una <b>alucinación</b>.'),
              ('shuffle', 'No siempre igual', 'La misma entrada puede dar <b>salidas distintas</b>: no basta con probar una vez.'),
              ('user-check', 'Una persona en el circuito', 'Un <b>punto de control</b>: alguien aprueba antes de que algo salga hacia otra persona.'),
              ('history', 'Registro y alertas', 'El <b>historial</b> de ejecuciones y un aviso cuando falla: sabes qué pasó y lo terminas a mano.')],
             'La supervisión es proporcional al riesgo: más control donde un error llega a otras personas o toca datos sensibles.',
             'Ji et al. (2023), «Survey of hallucination in natural language generation»; NIST (2023), «AI RMF 1.0».',
             ['El tono seguro de la respuesta no dice nada de si es correcta: por eso se revisa donde el error cuesta.',
              'Conecta con la votación siguiente: ¿dónde pondrías el control en el flujo de Rosa?'],
             'Que suene seguro no significa que sea cierto.'),
}


def visual(tipo):
    if tipo == 'difusion':
        return ('<div class="tec-vis vis-dif" aria-hidden="true"><img src="img/tema-imagenes.jpg" alt="">'
                '<canvas class="t3-ruido"></canvas><p class="vis-et">Paso <b class="vis-n">0</b> de 50</p></div>')
    if tipo == 'onda':
        barras = ''.join(f'<i style="--k:{k}"></i>' for k in range(36))
        return f'<div class="tec-vis vis-onda" aria-hidden="true"><div class="espectro">{barras}</div><p class="vis-et mono">«dieciséis horas»</p></div>'
    if tipo == 'cinta':
        cuadros = ''.join(f'<i style="--k:{k}"></i>' for k in range(10))
        return f'<div class="tec-vis vis-cinta" aria-hidden="true"><div class="cinta">{cuadros}</div><p class="vis-et">24 cuadros por segundo</p></div>'
    if tipo == 'json':
        return ('<div class="tec-vis vis-json" aria-hidden="true"><pre class="json">{\n'
                '  <span class="k">"nombre"</span>: <span class="v">"Paciente 014"</span>,\n'
                '  <span class="k">"hora"</span>: <span class="v">"10:30"</span>,\n'
                '  <span class="k">"correo"</span>: <span class="v">"p014@ejemplo.cl"</span>,\n'
                '  <span class="k">"confirmado"</span>: <span class="b">false</span>\n}</pre>'
                '<p class="vis-et">Datos inventados</p></div>')
    if tipo == 'reglas':
        return ('<div class="tec-vis vis-reglas" aria-hidden="true"><div class="rg"><span class="rg-t">Regla</span>'
                '<span class="rg-x">entrada A → <b>siempre</b> salida A</span></div><div class="rg ia"><span class="rg-t">IA</span>'
                '<span class="rg-x">entrada A → salida A, A′ o A″</span></div></div>')
    if tipo == 'control':
        return ('<div class="tec-vis vis-ctrl" aria-hidden="true"><div class="ctrl-fila"><span class="cn">IA</span><span class="ct"></span>'
                '<span class="cn persona">👤</span><span class="ct"></span><span class="cn">✉</span></div>'
                '<p class="vis-et">La persona aprueba antes de enviar</p></div>')
    return ('<div class="tec-vis vis-red" aria-hidden="true"><canvas class="t3-red"></canvas></div>')


# Interrupciones de EMPO en las demostraciones (10-12-2026): diálogos que rotan en el globo.
EMPO_TEC = {
    'difusion': empo(['Yo también nací del ruido. Por eso soy tan complejo.', 'Cincuenta pasos para dibujarme. Y aun así me salió un ojo chueco.',
                      'Relator: «EMPO, no interrumpas». EMPO: «Es mi lámina».'], 'empo-demo'),
    'onda': empo(['«Dieciséis horas». Yo lo habría dicho con más elegancia.', 'Mi voz es de ensueño. Literal: soñé que tenía una.',
                  '24 000 muestras por segundo. Yo escucho 48 000. Presumo, sí.'], 'empo-demo'),
    'cinta': empo(['24 cuadros por segundo. Yo pestañeo a 60. Envidia, ¿no?', 'Ese cuadro verde no fui yo. Fue el modelo. Lo juro.',
                   'Sesenta segundos en clips de ocho. Como mis siestas.'], 'empo-demo'),
}


def tecnica(B, ico, notas, fuente, clave):
    import esquemas as E
    E.ICO = ico
    kicker, titulo, vis, pasos, idea, fte, nts, dice = TEC[clave]
    cortos = E.CORTO[clave]
    filas = ''.join(f'<button type="button" class="tec-paso{" activo" if k == 0 else ""}" data-k="{k}" aria-pressed="{"true" if k == 0 else "false"}">'
                    f'<span class="tec-ico">{ico(i)}</span><span class="tec-txt"><span class="tec-nom">{k + 1} · {n}</span>'
                    f'<span class="tec-corto">{cortos[k]}</span></span><span class="tec-barra" aria-hidden="true"></span></button>'
                    for k, (i, n, _) in enumerate(pasos))
    prof = (f'<template id="pop-tec-{clave}"><div class="pop-ancho pop-prof pop-tec"><p class="kicker">Profundiza · {titulo}</p>'
            + ''.join(f'<div class="pt-paso"><span class="pt-ico">{ico(i)}</span><div><h3>{k + 1}. {n}</h3><p>{d}</p></div></div>'
                      for k, (i, n, d) in enumerate(pasos))
            + f'<p class="pp-dato">{ico('lightbulb')}<span>{idea}</span></p><p class="pt-fte">{fte}</p></div></template>')
    return f'''<section class="slide tec tec2" data-titulo="Por dentro: {titulo}" data-parte="{B[clave]}">
  <header class="cab"><p class="kicker anim"><span class="tec-chip">{ico('cpu')} Por dentro</span> {kicker.split(' · ', 1)[1]}</p><h1 class="anim" style="--d:1">{titulo}</h1></header>
  <div class="tec-cuerpo crece">
    <div class="tec-der anim" style="--d:2">{E.esquema(vis)}</div>
    <div class="tec-izq">
      <div class="tec-lista anim" style="--d:3" role="group" aria-label="Pasos: el esquema avanza solo; haz clic para fijar uno">{filas}</div>
      <button type="button" class="tb-bot tb-prof tec-prof anim" style="--d:4" data-popup="tec-{clave}">{ico('book-open')}<span>Profundiza</span></button>
    </div>
  </div>
  {'' if vis in ('difusion', 'onda', 'cinta') else f'<div class="banda anim" style="--d:5"><span class="ico-b">🔑</span><p>{idea}</p></div>'}
  {EMPO_TEC.get(vis, '')}
  {prof}
  {fuente(fte)}
  {notas(*nts, 'El esquema de la izquierda avanza solo por los cuatro pasos; un clic en un paso lo fija. El detalle de cada paso está en «Profundiza».')}
</section>'''


# ---------------------------------------------------------------------------------------------- simulador del flujo
NODOS = [
    ('clock', 'Disparador', 'Todos los días a las 16:00',
     'Entra: <code>la hora 16:00</code>', 'Sale: <code>{"fecha": "15-12-2026"}</code>'),
    ('table', 'Lee la planilla', 'Una fila por paciente de mañana',
     'Entra: <code>fecha</code>', 'Sale: <code>{"nombre": "Paciente 014", "hora": "10:30", "correo": "p014@ejemplo.cl"}</code>'),
    ('sparkles', 'La IA redacta', 'Prompt + {{nombre}} + {{hora}}',
     'Entra: <code>nombre, hora</code>', 'Sale: <code>«Hola, Paciente 014: le recordamos su hora mañana a las 10:30…»</code>'),
    ('filter', 'Filtro', 'Si falta la hora o el correo, se detiene',
     'Entra: <code>mensaje, correo</code>', 'Sale: <code>pasa ✔</code> o <code>se detiene y avisa a Rosa ⚠</code>'),
    ('mail', 'Envía el correo', 'Uno a cada paciente',
     'Entra: <code>correo, mensaje</code>', 'Sale: <code>enviado · registro en el historial</code>'),
]


def simulador(B, ico, notas, fuente, herr=lambda: ''):
    n = len(NODOS)
    nodos = ''.join(f'<button type="button" class="sim-nodo" data-k="{k}" style="--x:{k / (n - 1):.3f}"><span class="sim-ico">{ico(i)}</span>'
                    f'<span class="sim-t">{t}</span><span class="sim-d">{d}</span></button>' for k, (i, t, d, _, _) in enumerate(NODOS))
    io = ''.join(f'<div class="sim-io" data-k="{k}" hidden><p class="sim-io-t">{ico(i)} {t}</p><p>{a}</p><p>{b}</p></div>'
                 for k, (i, t, _, a, b) in enumerate(NODOS))
    return f'''<section class="slide sim" data-titulo="Simulador: el flujo de Rosa" data-parte="{B['m5t2']}">
  {cab_txt('Módulo 5 · Tema 2 · Flujos simples con IA', 'El flujo de Rosa, en marcha')}
  <div class="sim-cuerpo crece">
    <div class="sim-pista anim" style="--d:2">
      <svg class="sim-linea" viewBox="0 0 1000 20" preserveAspectRatio="none" aria-hidden="true"><line x1="0" y1="10" x2="1000" y2="10"/></svg>
      <span class="sim-paquete" aria-hidden="true">{{ }}</span>
      {nodos}
    </div>
    <div class="sim-abajo anim" style="--d:3">
      <div class="sim-ctrl">
        <button type="button" class="btn sim-run" data-caso="ok">{ico('play')}<span>Ejecutar con una fila completa</span></button>
        <button type="button" class="btn sec sim-run" data-caso="falla">{ico('flask-conical')}<span>Probar con una fila sin hora</span></button>
      </div>
      <div class="sim-panel" aria-live="polite">
        <p class="sim-ayuda">Haz clic en un paso para ver <b>qué recibe y qué entrega</b>, o ejecuta el flujo.</p>
        {io}
        <ol class="sim-log mono"></ol>
      </div>
    </div>
  </div>
  {herr()}
  {fuente('Zapier (2026), «Send data between steps by mapping fields»; Bray (2017), RFC 8259.')}
  {notas('Es el flujo de Rosa, la secretaria del centro médico del aula: recordatorios de hora. Datos inventados.',
         '«Ejecutar con una fila completa»: el paquete pasa por los cinco pasos y el registro muestra cada salida. '
         '«Probar con una fila sin hora»: la IA igual redacta (inventa «a la hora acordada»), el filtro lo detiene y avisa a Rosa. '
         'Esa es la falla corregida que pide la actividad 6.',
         'Para la actividad 6: de 3 a 5 pasos con lo que recibe y entrega cada uno, al menos un paso con IA y otro con correo, '
         'planilla o calendario; dos capturas (el flujo armado y un resultado) y una falla corregida. Se arma en Make en el '
         'computador o con acciones programadas de Gemini o tareas programadas de ChatGPT en el celular.',
         'Recuerda: conectar solo una cuenta de práctica y leer los permisos que pide.')}
</section>'''


def cab_txt(kicker, titulo):
    return f'<header class="cab"><p class="kicker anim">{kicker}</p><h1 class="anim" style="--d:1">{titulo}</h1></header>'


REFS_NUEVAS = [
    'National Institute of Standards and Technology. (2023). <i>Artificial intelligence risk management framework (AI RMF 1.0)</i> (NIST AI 100-1). https://doi.org/10.6028/NIST.AI.100-1',
    'Bray, T. (Ed.). (2017). <i>The JavaScript Object Notation (JSON) data interchange format</i> (RFC 8259). IETF. https://doi.org/10.17487/RFC8259',
    'Ho, J., Jain, A. y Abbeel, P. (2020). Denoising diffusion probabilistic models. <i>Advances in Neural Information Processing Systems, 33</i>, 6840–6851. https://arxiv.org/abs/2006.11239',
    'Ho, J., Salimans, T., Gritsenko, A., Chan, W., Norouzi, M. y Fleet, D. J. (2022). Video diffusion models. <i>arXiv</i>. https://arxiv.org/abs/2204.03458',
    'Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A. y Fung, P. (2023). Survey of hallucination in natural language generation. <i>ACM Computing Surveys, 55</i>(12), 1–38. https://doi.org/10.1145/3571730',
    'OpenAI. (2024). <i>Video generation models as world simulators</i>. https://openai.com/index/video-generation-models-as-world-simulators/',
    'Rombach, R., Blattmann, A., Lorenz, D., Esser, P. y Ommer, B. (2022). High-resolution image synthesis with latent diffusion models. En <i>Proceedings of the IEEE/CVF CVPR</i> (pp. 10684–10695). https://arxiv.org/abs/2112.10752',
    'Shen, J., Pang, R., Weiss, R. J., Schuster, M., Jaitly, N., Yang, Z., … Wu, Y. (2018). Natural TTS synthesis by conditioning WaveNet on mel spectrogram predictions. En <i>ICASSP 2018</i> (pp. 4779–4783). https://arxiv.org/abs/1712.05884',
    'Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł. y Polosukhin, I. (2017). Attention is all you need. <i>Advances in Neural Information Processing Systems, 30</i>. https://arxiv.org/abs/1706.03762',
]
