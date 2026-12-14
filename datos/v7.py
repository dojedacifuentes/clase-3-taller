# -*- coding: utf-8 -*-
"""Cambios del 14-12-2026 (madrugada, pedidos por el usuario el día del taller).

- Lámina de espera con el GIF de EMPO tomando café (ChatGPT Images 2.6).
- Noticias de la semana: Nano Banana 3, GPT-6.3 Astra, Claude Duet, agentes de Gemini y Riemann.
- «¿Por qué aprender esto?»: Work Trend Index 2026, ILIA 2026 y Barómetro Digital 2026; los gráficos, tras un botón.
- Hack 1: Nano Banana 3 vs. ChatGPT Images 2.6 con EMPO, capas y GIF; tips de SynthID/C2PA y voces ajenas; prompt de cumplimiento.
- Flujo, automatización e IA (reemplaza «¿Qué hace por dentro un automatizador?»).
- Hack 3 más simple; juego «¿Dónde pones a la persona?»; checkpoint y bitácora en el Hack 5.
Fuentes verificadas el 14-12-2026 (ver docs/fuentes-14-12.md).
"""
import html as _h

ICO = CAB = None


def _pop(pid, kicker, titulo, parrafos, fte='', img='', clase='pop-prof'):
    im = f'<img src="img/{img}" alt="">' if img else ''
    ps = ''.join(p if p[:3] in ('<ul', '<ol', '<p ', '<p>', '<di') else f'<p>{p}</p>' for p in parrafos)
    f = f'<p class="pt-fte">{fte}</p>' if fte else ''
    return f'<template id="pop-{pid}"><div class="{clase} v7-pop">{im}<p class="kicker">{kicker}</p><h2>{titulo}</h2>{ps}{f}</div></template>'


def _copia(texto, rot='Copiar el prompt', ico='copy'):
    return (f'<button type="button" class="v7-copia" data-copia="{_h.escape(texto)}">{ICO(ico)}<span>{rot}</span></button>')


# ------------------------------------------------------------------------------------------- 0 · lámina de espera
def espera(sec):
    fig = ('<figure class="v7-cafe no-pptx" aria-hidden="false"><img src="img/empo-cafe-empezamos.gif" '
           'alt="EMPO, medio dormido, toma café. Texto: «Empezamos en breve»."><figcaption>GIF hecho con ChatGPT Images 2.6</figcaption></figure>')
    sec = sec.replace('class="slide v3-intro"', 'class="slide v3-intro v7-espera"', 1)
    i = sec.index('<aside class="notas">')
    j = sec.index('</aside>', i) + len('</aside>')
    notas = ('<aside class="notas"><p>Lámina de espera: déjala a la vista mientras se conectan. El GIF de EMPO con café se hizo '
             'con ChatGPT Images 2.6 a partir del EMPO real (14-12-2026): sirve de adelanto del Hack 1.</p>'
             '<p>Saluda a quienes van llegando por su nombre y pide que escriban en el chat desde dónde se conectan.</p></aside>')
    return sec[:i] + fig + notas + sec[j:]


# ------------------------------------------------------------------------------------------- noticias
NOTICIAS = [
    ('nb3', '08-12 · Google', 'Nano Banana 3: tus imágenes ahora vienen en capas', 'nv-nb3.jpg',
     '<span class="v7-chips"><i>Capas</i><i>Fondo transparente</i><i>Color #hex</i><i>Fuentes</i></span>',
     ['Separa una imagen en <b>capas: el fondo, los objetos y el texto</b>, y rellena lo que había detrás de cada pieza. '
      'Así mueves o cambias un elemento sin rehacer todo.',
      'Hace <b>fondos transparentes</b> para stickers e íconos, respeta el <b>color exacto por código hex</b> y la '
      '<b>fuente por su nombre</b>: tu marca deja de depender del azar.',
      'Todo lo que genera o edita lleva <b>SynthID</b> (marca de agua invisible) y credenciales <b>C2PA</b>: lo vemos en el Hack 1.',
      '<b>Para el chat:</b> «¿Qué afiche de tu trabajo arreglarías con capas?»'],
     'Google (08-12-2026), «Nano Banana 3», blog oficial de Google.'),
    ('astra', '11-12 · OpenAI', 'GPT-6.3 Astra: mejor en código, diseño y video', 'nv-astra.jpg', '',
     ['OpenAI presentó <b>GPT-6.3 Astra</b>, la nueva versión de su modelo más avanzado. Según OpenAI, es más creativo en '
      '<b>diseño visual</b>, «sustancialmente mejor» para <b>crear y editar video</b> y más preciso al <b>programar</b> '
      '(89,6 % en una prueba de migración de código).',
      '<b>Para el taller:</b> cambia la versión, no el método. Antes de quedarte con un motor, compara con el mismo pedido.',
      '<b>Para el chat:</b> «¿Notan la diferencia entre versiones?»'],
     'OpenAI (11-12-2026), «Introducing GPT-6.3 Astra»; Fortune (11-12-2026).'),
    ('duet', '10-12 · Anthropic', 'Claude Duet: la IA que te habla primero', 'nv-duet.jpg', '',
     ['<b>Claude Duet</b>, el agente proactivo de Anthropic, salió de la vista previa para los planes Pro, Max, Ultra y Team '
      '(Team, desde el 17-12). Está disponible en más de 150 países, aunque no en la Unión Europea, el Reino Unido ni Suiza.',
      'Revisa herramientas conectadas, como <b>tu correo y tu calendario</b>, y toma tareas <b>sin esperar que se las pidas</b>; '
      'antes de una acción importante, <b>te consulta</b>.',
      'Un día después, Anthropic retiró <b>Dispatch</b> de Cowork: para encargos recurrentes quedan Duet y las tareas programadas de Cowork.',
      '<b>Para el chat:</b> «¿Te gustaría que la IA te hablara primero?»'],
     'Anthropic (10-12-2026), «Claude Duet is out of research preview»; Anthropic (11-12-2026), «Dispatch is now retired»; Digital Trends (11-12-2026).'),
    ('minis', '09-12 · Google', 'Agentes con correo propio y un jefe humano', 'nv-minis.jpg', '',
     ['El agente de Gemini llega a empresas de todo el mundo, dentro de <b>Gmail, Docs, Sheets y Chat</b>.',
      'Sus <b>«team minis»</b> tienen cuenta, correo, Drive, calendario y computador en la nube propios, y '
      '<b>parten sin acceso</b> a tus datos privados: los permisos se dan uno a uno.',
      'El administrador puede sumar <b>modelos Claude</b> (Opus 5.5 y Sonnet 5.5) al agente.',
      'Un caso de Deloitte: el agente arma la presentación y el consultor la revisa y la envía. «Antes me tomaba un par de horas; ahora, menos de 30 minutos».',
      '<b>Para el chat:</b> «¿Qué permiso NO le darías a un mini?»'],
     'Google Workspace (09-12-2026), blog oficial; Google (09-12-2026), mensaje del CEO.'),
    ('riemann', '04-12 · MIT Tech. Review', 'Una IA ayudó con la hipótesis de Riemann', 'nv-riemann.jpg', '',
     ['Un matemático usó Claude para avanzar en el problema abierto más famoso de la matemática. Timothy Gowers lo llamó «un '
      'momento asombroso en la historia de la matemática».',
      '<b>Para el trabajo:</b> la misma capacidad de razonar es la que hoy ordena, resume y revisa documentos.'],
     'Heaven, W. D. (2026), «AI has helped crack the No. 1 problem in math. What now?», MIT Technology Review, 04-12-2026.'),
]


def noticias(B, notas, fuente, cab):
    tarj = pops = ''
    for k, (cl, fecha, tit, img, extra, mas, fte) in enumerate(NOTICIAS):
        tarj += (f'<div role="button" tabindex="0" class="nv-card nv-{cl} anim" style="--d:{2 + k}" data-popup="nv-{cl}" aria-label="{tit}. Leer más">'
                 f'<img class="nv-img" src="img/{img}" alt="" loading="lazy"><span class="nv-velo"></span>'
                 f'<div class="nv-pie"><p class="nv-fecha">{fecha}</p><h3>{tit}</h3>{extra}<span class="nv-mas">Leer más →</span></div></div>')
        pops += _pop(f'nv-{cl}', fecha, tit, mas, fte, img, 'pop-prof nv-pop')
    return f'''<section class="slide nv nv2 nv7" data-titulo="Noticias de la semana" data-parte="{B['ap']}">
  {cab('Apertura · Lo nuevo en IA', 'Noticias de la semana')}
  <div class="nv-bento crece">{tarj}</div>
  {pops}
  {fuente('Google, OpenAI y Anthropic (08 al 11-12-2026); MIT Technology Review (04-12-2026). Imágenes: Nano Banana 3 y ChatGPT.')}
  {notas('Pregunta al abrir: «¿cuál de estas cinco les cambia algo en su trabajo?». Que respondan en el chat con una palabra.',
         'Cada tarjeta abre la noticia completa con su pregunta para el chat. La grande (Nano Banana 3) conecta con el Hack 1; Duet y los minis, con el módulo 5 (agentes con permisos y una persona que aprueba).',
         'Dato de contexto: Sora (OpenAI) cerró su app y su sitio el 26-04-2026; en Google, el video lo hace ahora Gemini Omni (Veo 3.1 Lite queda como alternativa).')}
</section>'''


# ------------------------------------------------------------------------------------------- ¿por qué aprender esto?
ESTUDIOS = [
    ('wti', 'Microsoft · Work Trend Index 2026', '58', '%', 'produce trabajo que hace un año no podía hacer', '#ED1566',
     ['Encuesta a <b>20.000 personas que usan IA</b> en 10 países (informe del 05-05-2026).',
      '<ul class="v7-lista"><li><b>58 %</b> produce trabajo que hace un año no podía hacer.</li>'
      '<li><b>86 %</b> trata lo que entrega la IA como <b>punto de partida</b>, no como respuesta final.</li>'
      '<li>Solo el <b>13 %</b> dice que su organización premia reinventar el trabajo con IA, aunque no salga a la primera.</li>'
      '<li>Los agentes activos en Microsoft 365 se <b>multiplicaron por 15</b> en un año (Microsoft no publicó la cifra de partida).</li></ul>',
      '<p class="v7-lectura"><b>Lectura:</b> la «paradoja de la transformación»: las personas están listas; las organizaciones, no tanto.</p>'],
     'Microsoft (05-05-2026), «2026 Work Trend Index».'),
    ('ilia', 'CEPAL y CENIA · ILIA 2026', '71,4', '/100', 'Chile lidera la IA en América Latina por cuarto año', '#3D9BE9',
     ['El Índice Latinoamericano de Inteligencia Artificial (20-10-2026) pone a <b>Chile primero con 71,4 puntos</b>, '
      'por delante de Brasil (68,4) y Uruguay (67,0).',
      '<ul class="v7-lista"><li>Pero solo el <b>13,5 %</b> de las empresas chilenas usa IA.</li>'
      '<li>La inversión en I+D equivale al <b>0,39 % del PIB</b>.</li></ul>',
      '<p class="v7-lectura"><b>Lectura:</b> Chile es primero en la carrera, pero la mayoría de las empresas mira desde la tribuna.</p>'],
     'CEPAL y CENIA (20-10-2026), ILIA 2026, vía Emol (20-10-2026).'),
    ('baro', 'Barómetro Digital de Chile 2026', '76', '%', 'de las personas en Chile usa IA… y el 59 % no se siente preparado para detectar sus errores', '#F5B83D',
     ['Encuesta a más de <b>1.400 adultos</b> (Fundación Nativo Digital y Movistar Chile, con respaldo de Subtel; mayo de 2026).',
      '<ul class="v7-lista"><li><b>76 %</b> declara usar herramientas de IA.</li>'
      '<li><b>59 %</b> reconoce no sentirse preparado para detectar errores o sesgos.</li></ul>',
      '<p class="v7-lectura"><b>Lectura:</b> usar IA ya es común; revisarla con criterio, no. Eso es lo que practicamos hoy.</p>'],
     'Fundación Nativo Digital y Movistar Chile (2026), Barómetro Digital de Chile 2026, vía Portal Innova (26-05-2026).'),
]
BARRAS = [(58, 'produce trabajo nuevo con IA', 'WTI 2026', '#ED1566'), (86, 'usa la IA como punto de partida', 'WTI 2026', '#ED1566'),
          (13, 'dice que su organización premia reinventar', 'WTI 2026', '#ED1566'), (71.4, 'puntos de Chile en el ILIA (1.º)', 'ILIA 2026', '#3D9BE9'),
          (13.5, 'de las empresas chilenas usa IA', 'ILIA 2026', '#3D9BE9'), (76, 'en Chile usa IA', 'Barómetro 2026', '#F5B83D'),
          (59, 'no se siente preparado para detectar errores', 'Barómetro 2026', '#F5B83D')]


def por_que(B, notas, fuente):
    tarj = pops = ''
    for k, (pid, org, n, u, t, c, mas, fte) in enumerate(ESTUDIOS):
        tarj += (f'<button type="button" class="v7-est anim" style="--d:{k + 2};--c:{c}" data-popup="pq7-{pid}">'
                 f'<span class="v7-est-org">{org}</span><span class="v7-est-n">{n}<small>{u}</small></span>'
                 f'<span class="v7-est-t">{t}</span><span class="v7-est-mas">{ICO("plus")}Ver el estudio</span></button>')
        pops += _pop(f'pq7-{pid}', org, f'{n} {u} {t}', mas, fte)
    barras = ''.join(f'<li style="--v:{v};--c:{c};--k:{k}"><span class="v7-b-n">{str(v).replace(".", ",")}{"" if "puntos" in t else " %"}</span>'
                     f'<span class="v7-b-barra"><i></i></span><span class="v7-b-t">{t}<small>{f}</small></span></li>'
                     for k, (v, t, f, c) in enumerate(BARRAS))
    return f'''<section class="slide pq pq7" data-titulo="¿Por qué aprender esto?" data-parte="{B['ap']}">
  <header class="cab"><p class="kicker anim">Apertura · El contexto laboral · Cifras de 2026</p><h1 class="anim" style="--d:1">¿Por qué aprender esto en tu trabajo?</h1></header>
  <div class="v7-pq crece">
    <div class="v7-est-fila">{tarj}</div>
    <div class="v7-graf" hidden><ul class="v7-barras">{barras}</ul></div>
    <button type="button" class="v7-ver anim" style="--d:6" data-alt="Volver a los estudios">{ICO("chart-bar")}<span>Ver las cifras en un gráfico</span></button>
  </div>
  {pops}
  {fuente('Microsoft (05-05-2026), «2026 Work Trend Index»; CEPAL y CENIA (20-10-2026), ILIA 2026, vía Emol; Fundación Nativo Digital y Movistar Chile (2026), Barómetro Digital de Chile, vía Portal Innova (26-05-2026).')}
  {notas('Pregunta primero: «¿cuántos de ustedes ya usan IA en el trabajo, aunque nadie se lo haya pedido?».',
         'Toca cada estudio para abrir sus cifras. El hilo: las personas ya la usan (76 % en Chile) y producen cosas nuevas (58 %), pero la mayoría no se siente capaz de detectar errores (59 %) y pocas empresas acompañan (13 % y 13,5 %). Hoy practicamos justamente eso: crear y revisar.',
         'El botón «Ver las cifras en un gráfico» muestra todas juntas en barras. El ILIA es un índice de 0 a 100, no un porcentaje.')}
</section>'''


# ------------------------------------------------------------------------------------------- Hack 1
PROMPT_EMPO = ('Crea una imagen 16:9 con este personaje EXACTO (EMPO: robot esférico blanco y negro, visor negro con ojos blancos '
               'en forma de C y O, luces magenta, SIN boca; respeta su diseño). Escena divertida: EMPO es crítico de arte en una galería '
               'elegante, con boina y monóculo, juzgando un afiche corporativo horrible colgado en la pared. El afiche dice exactamente '
               '«PAUSAS ACTIVAS · 11:00» y muestra una mano con seis dedos. EMPO levanta un cartelito de puntaje que dice «3,2». Detrás, '
               'una fila de robots pequeños espera nerviosa con sus propios afiches. Fondo azul noche #00060F, acentos magenta #ED1566. '
               'Estilo 3D cinematográfico, iluminación dramática, muy expresivo solo con los ojos.')
PROMPT_CUMPLE = ('Actúa como asesor de cumplimiento. Para [herramienta] en su plan [gratis/pago], dame una tabla: ¿uso comercial '
                 'permitido?, ¿atribución obligatoria?, ¿marca de agua?, ¿dónde verifico en los términos oficiales? Marca con ⚠️ lo que '
                 'no puedas confirmar.')


def hack1(B, notas, fuente, empo):
    tips = [
        ('synth', 'eye-off', 'Invisible no es inexistente',
         ['Google dice que <b>todo lo generado o editado con Nano Banana 3</b> lleva SynthID y credenciales C2PA.',
          '<b>SynthID</b> es una marca de agua de Google que va <b>dentro de los píxeles</b>: no se ve, está diseñada para resistir '
          'ediciones comunes y permite comprobar después que la imagen la hizo una IA de Google.',
          '<b>C2PA</b> (Content Credentials) es un estándar abierto: una «etiqueta nutricional» firmada dentro del archivo que dice '
          'con qué herramienta se hizo y qué ediciones tuvo.',
          '<b>Qué significa para ti:</b> aunque no veas ninguna marca, la imagen puede reconocerse como IA. No la presentes como foto '
          'real y decláralo: «imagen generada con IA».'],
         'Google (08-12-2026), «Nano Banana 3»; Google DeepMind (s. f.), «SynthID»; C2PA (s. f.), c2pa.org.'),
        ('voces', 'mic-off', 'No clones voces ajenas',
         ['ElevenLabs prohíbe clonar la voz de una persona <b>sin su consentimiento explícito e informado</b>, y antes de crear una '
          'voz clonada pide confirmar que tienes los derechos sobre esa voz.',
          '<b>Las repercusiones:</b> la plataforma puede suspender o cerrar tu cuenta; la persona puede reclamar por el uso de su voz '
          'y su imagen, que también son datos personales; en tu empresa, puede ser una falta grave. Y una voz clonada es la base de '
          'estafas por suplantación.',
          '<b>La regla:</b> tu voz, una voz prediseñada o la de alguien que lo autorizó por escrito. Y avisa que es una voz generada.'],
         'ElevenLabs (s. f.), «Prohibited use policy»; ElevenLabs (s. f.), guía de clonación de voz.'),
    ]
    bt = ''.join(f'<button type="button" class="v7-tip" data-popup="hk1-{i}">{ICO(ic)}<span>{t}</span></button>' for i, ic, t, _, _ in tips)
    pops = ''.join(_pop(f'hk1-{i}', 'Tip · Hack 1', t, ps, f) for i, _, t, ps, f in tips)
    vistas = [('cmp', 'Dos motores'), ('capas', 'Capas'), ('gif', 'GIF animado'), ('idv', 'Tres identidades')]
    tabs = ''.join(f'<button type="button" class="hk1-v v7-tab{" on" if k == 0 else ""}" data-v="{v}">{t}</button>' for k, (v, t) in enumerate(vistas))
    return f'''<section class="slide hk hk1 hk1v7" data-titulo="Hack 1" data-parte="{B['m4t2']}">
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack 1 de 5</span> Módulo 4 · Tema 2</p><h1 class="anim" style="--d:1">Nano Banana 3 vs. ChatGPT Images 2.6: un prompt, dos motores</h1></header>
  <div class="hk1-grid crece">
    <div class="hk1-izq anim" style="--d:2">
      <p class="mini-et">El mismo prompt en los dos</p>
      <p class="hk1-prompt mono">EMPO crítico de arte, con boina y monóculo, juzga un afiche «PAUSAS ACTIVAS · 11:00» con una mano de seis dedos y le pone un 3,2…</p>
      {_copia(PROMPT_EMPO, 'Copiar el prompt completo')}
      <p class="v7-vota">{ICO("message-circle")}<span>Vota en el chat: <b>¿cuál y por qué?</b></span></p>
      <p class="mini-et">Tips · antes de publicar</p>
      <div class="v7-tips">{bt}</div>
      {_copia(PROMPT_CUMPLE, 'Copiar el prompt de cumplimiento', 'shield-check')}
    </div>
    <div class="hk1-der v7-tabs anim" style="--d:3">
      <div class="hk1-vistas" role="tablist">{tabs}</div>
      <figure class="cmp v7-panel" data-v="cmp">
        <div class="cmp-marco">
          <img src="img/hk1-empo-img26.jpg" alt="Resultado de ChatGPT Images 2.6: EMPO crítico en una galería morada, con su cartel 3,2.">
          <div class="cmp-arriba"><img src="img/hk1-empo-nb3.jpg" alt="Resultado de Nano Banana 3: EMPO crítico en una galería oscura, junto a una fila de robots."></div>
          <span class="cmp-linea" aria-hidden="true"></span>
          <span class="cmp-et cmp-a">Nano Banana 3</span><span class="cmp-et cmp-b">ChatGPT Images 2.6</span>
          <input class="cmp-rango" type="range" min="0" max="100" value="50" aria-label="Deslizar para comparar las dos imágenes">
        </div>
        <figcaption>Arrastra la línea · mismo prompt y el mismo EMPO de referencia, 14-12-2026, sin retoque</figcaption>
      </figure>
      <figure class="v7-panel v7-capas" data-v="capas" hidden><img src="img/nv-nb3.jpg" alt="EMPO separa un afiche en tres capas de vidrio: fondo, objeto y texto.">
        <figcaption><b>Nano Banana 3 · capas:</b> fondo, objetos y texto por separado; colores por código hex.</figcaption></figure>
      <figure class="v7-panel v7-gif" data-v="gif" hidden><img src="img/empo-cafe-empezamos.gif" alt="GIF de EMPO tomando café: «Empezamos en breve».">
        <figcaption><b>ChatGPT Images 2.6 · GIF:</b> el mismo EMPO, ahora en movimiento (la lámina de espera).</figcaption></figure>
      <div class="idv v7-panel" data-v="idv" hidden><figure class="idv-p" style="--k:0"><img src="img/idv-corporativa.jpg" alt="Afiche «Pausa activa · 15:00» con identidad Corporativa."><figcaption><b>Corporativa</b><span>azul marino, mucho blanco</span></figcaption></figure><figure class="idv-p" style="--k:1"><img src="img/idv-ilustrada.jpg" alt="Afiche «Pausa activa · 15:00» con identidad Ilustrada cálida."><figcaption><b>Ilustrada cálida</b><span>vector plano, terracota</span></figcaption></figure><figure class="idv-p" style="--k:2"><img src="img/idv-energica.jpg" alt="Afiche «Pausa activa · 15:00» con identidad Enérgica."><figcaption><b>Enérgica</b><span>magenta y lima</span></figcaption></figure><p class="idv-cap">Misma foto, tres marcas: cambian <b>paleta, letra y tratamiento</b>.</p></div>
    </div>
  </div>
  {pops}
  {fuente('Google (08-12-2026); OpenAI (04-11-2026); ElevenLabs (s. f.). Imágenes generadas con el prompt que se muestra.')}
  {notas('El hack: el mismo prompt en dos motores, y el grupo vota. Copia el prompt completo y pégalo en vivo en Gemini (Nano Banana 3) y en ChatGPT (Images 2.6), subiendo la misma imagen de EMPO como referencia. Mientras cargan, arrastra la línea y pide la votación: «¿cuál y por qué?».',
         'Qué mirar: ¿cuál respeta mejor a EMPO?, ¿cuál escribió bien «PAUSAS ACTIVAS · 11:00»?, ¿alguno dibujó de verdad los seis dedos? Pestaña «Capas»: lo nuevo de Nano Banana 3 (fondo, objetos y texto separados, color por código hex). Pestaña «GIF»: lo nuevo de Images 2.6.',
         'Tips: «Invisible no es inexistente» (SynthID y C2PA) y «No clones voces ajenas». Para cerrar, copia el prompt de cumplimiento y haz la demostración con la herramienta que elija el grupo; lo que la IA no pueda confirmar queda marcado con ⚠️ y se verifica en los términos oficiales.')}
  {empo('¿Seis dedos? Conmovedor. Pidan mejor, <i>homo sapiens</i>.', 'empo-hist empo-arriba', 'empo-critico')}
</section>'''


# ------------------------------------------------------------------------------------------- flujo, automatización e IA
def conceptos(B, notas, fuente, cab):
    # (clase, ícono, nombre, en una línea, qué es, la clave, quién decide el paso siguiente, en el flujo de Rosa)
    con = [
        ('workflow', 'list-ordered', 'Flujo de trabajo', 'los pasos de la tarea',
         'La <b>secuencia de pasos</b> de una tarea: qué se hace, en qué orden y quién lo hace.',
         'Existe aunque todo se haga a mano. Es el mapa sobre el que trabaja todo lo demás.',
         'Una persona.', 'Rosa revisa la agenda, escribe a cada paciente y anota quién confirmó.'),
        ('auto', 'cog', 'Automatización', 'reglas fijas',
         'Una máquina <b>ejecuta pasos con reglas fijas</b>: «si pasa esto, entonces haz aquello».',
         'Misma entrada, <b>siempre</b> el mismo resultado. No entiende: obedece.',
         'La regla que alguien escribió.', 'A las 16:00 lee la planilla y envía un correo por fila.'),
        ('ia', 'sparkles', 'Inteligencia artificial', 'interpreta y genera',
         'Un modelo que <b>interpreta o genera</b> lenguaje, imágenes o voz.',
         'Misma entrada, resultados <b>distintos</b>: útil, pero hay que revisarla.',
         'Nadie: responde a lo que le piden y se detiene.', 'Redacta cada recordatorio con un tono amable.'),
        ('agente', 'bot', 'Agente', 'IA que decide y actúa',
         'Una IA con un <b>objetivo, herramientas y permisos</b>: elige qué paso dar, lo ejecuta y mira el resultado.',
         'No sigue un orden fijo: <b>elige el camino</b>. A más autonomía, más supervisión.',
         'La IA, dentro de los permisos que le diste.',
         'Recibe «que todos confirmen»: revisa la agenda, escribe y, si alguien no responde, propone llamar o cambiar la hora.'),
    ]
    # (clases de los dos extremos, rótulo del botón, título, cómo se relacionan, ojo, en el flujo de Rosa)
    rel = [
        ('workflow', 'auto', 'se automatiza', 'Flujo + automatización',
         'La automatización <b>toma los pasos repetibles</b> del flujo, los que tienen una regla clara, y los ejecuta sola.',
         'Primero se dibuja el flujo. Automatizar un flujo desordenado solo repite el desorden más rápido.',
         'De los tres pasos de Rosa se automatiza uno: el envío de las 16:00.'),
        ('auto', 'ia', 'llama a la IA', 'Automatización + IA',
         'La regla decide <b>cuándo</b> se actúa; la IA resuelve <b>lo que no cabe en una regla</b>: redactar, resumir, clasificar.',
         'La IA es un paso dentro del flujo, no el flujo entero. Su resultado se revisa antes de que salga.',
         'La regla se dispara a las 16:00 y la IA redacta el texto de cada recordatorio.'),
        ('ia', 'agente', 'decide y actúa', 'IA + agente',
         'Un agente es <b>IA más herramientas más un objetivo</b>: ya no solo responde, decide el paso siguiente y lo hace.',
         'Lo que puede hacer depende de los permisos. Lo que cuesta caro si sale mal lo aprueba una persona.',
         'El agente nota que un paciente no respondió y propone llamarlo; Rosa aprueba antes de que se cambie la agenda.'),
    ]
    cad, pan = [], []
    for k, (c, i, t, linea, que, clave, decide, rosa) in enumerate(con):
        on = ' on' if k == 0 else ''
        cad.append(f'<button type="button" class="v7-rel-b v7-{c}{on}" data-i="c{k}" aria-pressed="{"true" if k == 0 else "false"}">'
                   f'<span class="v7-con-ico">{ICO(i)}</span><b>{t}</b><small>{linea}</small></button>')
        pan.append(f'<article class="v7-rel-p v7-{c}{on}" data-i="c{k}"><h3><span class="v7-con-ico">{ICO(i)}</span>{t}</h3><dl>'
                   f'<div><dt>Qué es</dt><dd>{que}</dd></div><div><dt>La clave</dt><dd>{clave}</dd></div>'
                   f'<div><dt>¿Quién decide el paso siguiente?</dt><dd>{decide}</dd></div>'
                   f'<div class="v7-rel-rosa"><dt>En el flujo de Rosa</dt><dd>{rosa}</dd></div></dl></article>')
        if k < len(rel):
            a, b, rot, tit, como, ojo, rosa2 = rel[k]
            cad.append(f'<button type="button" class="v7-rel-u" data-i="r{k}" aria-pressed="false"><span>{rot}</span>{ICO("arrow-right")}</button>')
            pan.append(f'<article class="v7-rel-p v7-rel-pu" data-i="r{k}"><h3><span class="v7-con-ico">{ICO("link-2")}</span>{tit}</h3><dl>'
                       f'<div><dt>Cómo se relacionan</dt><dd>{como}</dd></div><div><dt>Ojo</dt><dd>{ojo}</dd></div>'
                       f'<div class="v7-rel-rosa"><dt>En el flujo de Rosa</dt><dd>{rosa2}</dd></div></dl></article>')
    return f'''<section class="slide v7-conceptos" data-titulo="Flujo, automatización, IA y agente" data-parte="{B['m5t1']}">
  {cab('Módulo 5 · Tema 1 · Cuatro palabras que no son lo mismo', 'Flujo, automatización, IA y agente')}
  <div class="v7-rel crece anim" style="--d:2" data-rel>
    <p class="mini-et">{ICO("mouse-pointer-click")} Toca un concepto, o la flecha entre dos, para ver cómo se relacionan</p>
    <div class="v7-rel-cad">{''.join(cad)}</div>
    <div class="v7-rel-pan" aria-live="polite">{''.join(pan)}</div>
  </div>
  {fuente('University of Bath (s. f.), «Automation standards for Microsoft Power Automate»; NIST (2023), «AI RMF 1.0».')}
  {notas('Cuatro palabras que se usan como sinónimos.',
         'Cada botón abre su ficha; las flechas abren la relación entre dos conceptos.',
         'Idea fuerza: no todo lo automático es IA, y no todo necesita IA.')}
</section>'''


# ------------------------------------------------------------------------------------------- Hack 3 (simplificado)
def hack3(B, notas, fuente, flujo, ilustra, empo):
    flujo_n = [
        ('message-square-text', 'ChatGPT', 'te ayuda a pedir', 'ia', 'Le cuentas la campaña de la semana y te ayuda a escribir el pedido completo: público, tono y qué evitar.'),
        ('wand-sparkles', 'Claude', 'redacta', 'ia', 'Con ese pedido escribe el guion del video y el texto de cada red, siguiendo la guía de marca.'),
        ('scan-eye', 'Gemini', 'audita', 'ia', 'Otra IA revisa con una rúbrica: datos inventados, tono, largo. Si falla, devuelve a Claude.'),
        ('user-check', 'Tú', 'apruebas', 'persona', 'Nada se publica sin que una persona lo apruebe.'),
        ('calendar-check', 'Programador', 'publica el martes', 'pub', 'Queda programado en el calendario de redes.')]
    receta = [('scroll-text', 'Reglas', 'Tono, marca, datos inventados y quién aprueba. Se escriben <b>una vez</b>.'),
              ('list-checks', 'Pasos', 'La cadena de la pestaña 1, escrita como <b>receta</b>: una skill en Claude o un GPT en ChatGPT.'),
              ('alarm-clock', 'Calendario', 'Una <b>tarea programada</b> la corre cada lunes a las 9:00 y deja todo «por aprobar».')]
    rec = ('<div class="v7-receta">' + ''.join(f'<article class="v7-rc" style="--k:{k}"><span>{ICO(i)}</span><h3>{t}</h3><p>{x}</p></article>'
                                               for k, (i, t, x) in enumerate(receta))
           + f'<p class="rp-clave">{ICO("repeat")} <span><b>Sin programar:</b> en Claude, una skill + una tarea programada; en ChatGPT, un GPT + una tarea programada (página «Scheduled»).</span></p></div>')
    antes = ('<div class="v7-ad"><div class="v7-ad-c antes"><p>Antes</p><b>3 h</b><span>cada lunes, entre cuatro personas</span></div>'
             f'<span class="v7-ad-f">{ICO("arrow-right")}</span><div class="v7-ad-c despues"><p>Después</p><b>20 min</b><span>de una persona que revisa y aprueba</span></div>'
             '<p class="v7-ad-n">Ejemplo ficticio · lo que no cambia: una persona decide qué se publica</p></div>')
    esc = [('1 · La cadena', 'bucle', flujo_n, '', (2, 1, 'si falla, corrige')), ('2 · La receta', 'html', [], rec), ('3 · Antes y después', 'html', [], antes)]
    return f'''<section class="slide hk hk3" data-titulo="Hack 3" data-parte="{B['m5t2']}">
  {ilustra('il-flujo-auto.jpg')}
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack 3 de 5</span> Módulo 5 · Tema 2</p><h1 class="anim" style="--d:1">Haz la tarea una vez; después, que se repita sola</h1></header>
  {flujo(esc)}
  {fuente('Documentación de Claude (skills y tareas programadas) y de ChatGPT (GPT y tareas programadas), consultada el 14-12-2026. Ejemplo ficticio.')}
  {notas('Ejemplo ficticio: el equipo de RR. HH. de una empresa inventada publica una pieza semanal de bienestar.',
         'Pestaña 1, la cadena: cada IA hace lo que mejor hace. ChatGPT ayuda a pedir, Claude redacta, Gemini audita y devuelve si falla, una persona aprueba y el programador publica.',
         'Pestaña 2, la receta: lo que la hace repetible son tres cosas escritas una vez: reglas, pasos y calendario. No hace falta programar.',
         'Pestaña 3: el efecto. Pregunta al chat: «¿qué tarea de tu semana harías receta?».')}
  {empo('Automaticé mi trabajo. Ahora me quejo a tiempo completo.', 'empo-hist empo-arriba', 'empo-hamaca')}
</section>'''


# ------------------------------------------------------------------------------------------- juego: dónde revisa
def donde_revisa(B, notas, fuente, cab, ilustra):
    nodos = [('clock', 'Disparador', '16:00'), ('table', 'Planilla', 'hora: 01:30 ⚠'), ('sparkles', 'La IA redacta', '12 recordatorios'),
             ('filter', 'Filtro', 'falta hora o correo'), ('mail', 'Envía', 'a cada paciente')]
    res = [('mal', 'Muy temprano', 'A esa hora aún no hay nada que revisar: la hora mal escrita pasa igual y llega a 12 pacientes.'),
           ('medio', 'A medias', 'Atrapas la hora mal escrita en la planilla… pero no lo que la IA invente o el tono raro del correo.'),
           ('bien', '¡Ahí!', 'Ves el mensaje final antes de que salga: atrapas la hora mala y el tono. Es la respuesta del aula.'),
           ('bien', 'También sirve', 'Revisas justo antes de enviar, con el filtro ya aplicado. Lo importante: antes de que salga.')]
    fila = ''
    for k, (i, t, s) in enumerate(nodos):
        fila += f'<div class="v7-dn" style="--k:{k}"><span>{ICO(i)}</span><b>{t}</b><small>{s}</small></div>'
        if k < 4:
            e, tt, x = res[k]
            fila += (f'<button type="button" class="v7-gap" data-r="{e}" data-t="{tt}" data-x="{_h.escape(x)}" aria-label="Poner la revisión en el punto {k + 1}">'
                     f'<i>{k + 1}</i><em>{ICO("user-check")}</em></button>')
    return f'''<section class="slide v7-juego" data-titulo="¿Dónde revisa una persona?" data-parte="{B['m5t3']}">
  {ilustra('il-revisa.jpg')}
  {cab('Módulo 5 · Tema 3 · Juego · Voten en el chat: 1, 2, 3 o 4', 'Una hora mal escrita viaja por el flujo. ¿Dónde pones a la persona?')}
  <div class="v7-dr crece anim" style="--d:2">
    <div class="v7-dr-fila">{fila}<span class="v7-bala" aria-hidden="true">01:30</span></div>
    <div class="v7-dr-res" aria-live="polite"><p class="v7-dr-t">Toca un número para poner ahí a la persona</p><p class="v7-dr-x">En la planilla alguien escribió 01:30 en vez de 10:30. Sin control, 12 pacientes reciben la hora equivocada.</p></div>
    <button type="button" class="v7-sin">{ICO("circle-x")}<span>Sin control</span></button>
  </div>
  {fuente('NIST (2024), «AI risk management framework: Generative AI profile»; Grupo independiente de expertos de alto nivel sobre IA (2019), «Directrices éticas para una IA fiable».')}
  {notas('Pide primero el voto en el chat: 1, 2, 3 o 4. Después toca «Sin control» para que vean el error llegar a los pacientes, y luego el número más votado.',
         'La 3 (entre «la IA redacta» y el envío) es la respuesta del aula: lo que sale hacia otras personas se revisa antes de salir. La 4 también sirve. La 2 atrapa la hora mala, pero no lo que invente la IA. La 1 llega demasiado temprano.',
         'Para la actividad 7: una fila por paso con qué puede salir mal, tipo de riesgo y si es bajo o alto; cada riesgo alto con su control y su responsable.')}
</section>'''


# ------------------------------------------------------------------------------------------- Hack 5: checkpoint y bitácora
def bitacora_html():
    pasos = [('save', 'Guarda una copia que funciona', 'Antes de tocar nada: «v1.2 · funciona».'),
             ('pencil', 'Cambia una sola cosa', 'Si cambias tres, no sabrás cuál falló.'),
             ('flask-conical', 'Prueba con datos inventados', 'Tres filas de prueba, no la planilla real.'),
             ('notebook-pen', 'Anota y decide', 'Si falla, vuelves a la copia. Si funciona, queda en la bitácora.')]
    p = ''.join(f'<li style="--k:{k}"><span>{ICO(i)}</span><div><b>{t}</b><small>{x}</small></div></li>' for k, (i, t, x) in enumerate(pasos))
    filas = [('v1.0', '02-12', 'Flujo inicial', 'Recordatorios a mano', 'Rosa', 'ok', '✓'),
             ('v1.1', '05-12', 'Filtro «sin hora»', 'Salió un correo sin hora', 'Supervisora', 'ok', '✓'),
             ('v1.2', '09-12', 'Prompt con tono amable', 'Quejas por correos fríos', 'Supervisora', 'ok', '✓'),
             ('v1.3', '12-12', 'Planilla nueva', 'Cambio de sistema', '—', 'mal', '✗ falló la prueba → vuelta a v1.2')]
    tr = ''.join(f'<tr class="{c}" style="--k:{k}"><td class="mono">{v}</td><td>{f}</td><td>{q}</td><td>{pq}</td><td>{a}</td><td>{r}</td></tr>'
                 for k, (v, f, q, pq, a, c, r) in enumerate(filas))
    return (f'<div class="v7-bit"><div class="v7-bit-izq"><p class="mini-et">Checkpoint: antes de cambiar el flujo</p><ol class="v7-cp">{p}</ol></div>'
            f'<div class="v7-bit-der"><p class="mini-et">Bitácora de cambios · flujo de Rosa</p><table class="v7-tabla"><tr><th>Versión</th><th>Fecha</th>'
            f'<th>Qué cambió</th><th>Por qué</th><th>Aprobó</th><th>Resultado</th></tr>{tr}</table>'
            f'<p class="rp-clave">{ICO("fingerprint")} <span><b>Trazabilidad:</b> cada correo enviado guarda qué versión lo hizo, qué fila usó y quién aprobó.</span></p></div></div>')


# ------------------------------------------------------------------------------------------- Hack: voz propia como skill
def voz_skill(B, notas, fuente, flujo, empo):
    empo_n = [('mic', 'Voz de Windows', 'gratis', 'auto', 'Parte de «Microsoft Laura», la voz en español que ya trae Windows. No cuesta nada.'),
              ('audio-lines', 'Un script', 'la vuelve metálica', 'auto', 'Cambia la altura y el timbre: queda una voz sintética, de robot.'),
              ('user-check', 'Tú eliges', 'entre 20 muestras', 'persona', 'Se probaron unas veinte versiones y se eligió una. Desde ahí no se cambia.'),
              ('save', 'Skill', 'la guarda', 'repo', 'Guarda el script, las marcas para hablar más grave o más agudo, la pronunciación y cómo habla.'),
              ('scan-eye', 'Revisión', '¿se entiende?', 'auto', 'Cada audio se transcribe solo: si la máquina no lo entiende, se corrige.')]
    eva_n = [('users', 'Catálogo', 'elige una voz', 'persona', 'Se eligió una voz del catálogo de HeyGen, que usa el motor de ElevenLabs.'),
             ('gauge', 'Ajustes', 'fijos', 'auto', 'Español neutro con «tú», velocidad normal y siempre el mismo modelo.'),
             ('type', 'Pronunciación', 'reglas', 'auto', 'Los nombres difíciles se escriben como se dicen.'),
             ('shield-check', 'Prohibido', 'cambiarla', 'persona', 'Ni una voz «parecida»: si algo falla, se avisa; no se reemplaza.'),
             ('save', 'Skill', 'la guarda', 'repo', 'Todo queda en una receta: cada audio de EVA suena igual.')]
    tuya = [('wand-sparkles', 'Diséñala', '«Voice Design» de ElevenLabs: la describes y eliges entre tres.'),
            ('gauge', 'Ajústala', '«Stability», «Similarity» y «Speed», una sola vez.'),
            ('save', 'Guárdala', 'como skill: cada audio sale igual.')]
    prompt = ('Crea una skill llamada «mi-voz» que guarde mi voz, sus ajustes (estabilidad, similitud y velocidad), '
              'cómo se pronuncian los nombres difíciles y cómo hablo. Úsala cada vez que te pida un audio.')
    rec = ('<div class="v7-receta">' + ''.join(f'<article class="v7-rc" style="--k:{k}"><span>{ICO(i)}</span><h3>{t}</h3><p>{x}</p></article>'
                                               for k, (i, t, x) in enumerate(tuya))
           + f'<div class="v7-rc-pie">{_copia(prompt, "Copiar el prompt de la skill")}</div></div>')
    esc = [('EMPO', 'linea', empo_n, ''), ('EVA', 'linea', eva_n, ''), ('Tu voz', 'html', [], rec)]
    return f'''<section class="slide hk v7-vozsk" data-titulo="Hack: tu voz como skill" data-parte="{B['m4t3']}">
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack</span> Módulo 4 · Tema 3</p><h1 class="anim" style="--d:1">Una voz, guardada como skill</h1></header>
  <div class="v7-oye anim" style="--d:2">{ICO("headphones")}<span>Escucha a EVA y a EMPO</span><audio controls preload="none" src="audio/eva-y-empo.mp3"></audio></div>
  {flujo(esc, pista='Toca un paso para ver cómo se hizo')}
  {fuente('ElevenLabs (s. f.), «Voice Design» y «Text to Speech»; consultado el 14-12-2026. Voces de EVA (HeyGen) y EMPO (skill propia).')}
  {notas('Primero el audio: diez segundos, EVA y después EMPO. Cada uno sale de su propia skill de voz.',
         'Pestaña EMPO: voz gratis de Windows, un script que la vuelve metálica, se eligió entre veinte y quedó guardada. Pestaña EVA: una voz de catálogo con ajustes fijos y la regla de no cambiarla.',
         'Pestaña «Tu voz»: diseñar en vez de clonar, ajustar una vez, guardar como skill. Copia el prompt y muéstralo en Claude.')}
</section>'''
