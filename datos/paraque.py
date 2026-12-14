"""Láminas «¿Para qué sirve en tu trabajo?»: una al comienzo de cada tema de los módulos 4 y 5 (14-12-2026).

Cada lámina: la pregunta del tema, casos reales (cada uno abre su ventana con la fuente), y dos botones:
«Usos en tu oficina» y «Demo para hoy». Los casos están verificados en docs/fuentes-14-12.md.
"""
import html as _h

ICO = None  # lo pone armar.py


def _copia(texto, rot='Copiar el prompt'):
    return (f'<button type="button" class="v7-copia" data-copia="{_h.escape(texto, quote=True)}">{ICO("copy")}'
            f'<span>{rot}</span></button>')


def lamina(B, notas, fuente, key, kicker, titulo, casos, usos, demo, clave, fte, notas_txt, cuerpo=None,
           usos_tit=('En distintos trabajos', '¿Dónde lo usarías el lunes?')):
    """casos: [(icono, organización, país·año, línea, [párrafos], fuente, url)]
    usos: [(área, ejemplo)] · demo: (título, [pasos], prompt o None) · cuerpo: HTML que reemplaza las tarjetas."""
    pops, tarjetas = '', ''
    for k, (ico, org, donde, linea, parr, f, url) in enumerate(casos):
        pid = f'pq-{key}-{k}'
        tarjetas += (f'<button type="button" class="pq-caso anim" style="--d:{k + 2}" data-popup="{pid}">'
                     f'<span class="pq-ico">{ICO(ico)}</span><span class="pq-donde">{donde}</span>'
                     f'<b>{org}</b><span class="pq-linea">{linea}</span><span class="pq-mas">{ICO("plus")} Ver el caso</span></button>')
        enlace = f' <a href="{url}" target="_blank" rel="noopener">Abrir la fuente</a>' if url else ''
        pops += (f'<template id="pop-{pid}"><div class="pop-prof v7-pop"><p class="kicker">Caso real · {donde}</p><h2>{org}</h2>'
                 + ''.join(f'<p>{p}</p>' for p in parr) + f'<p class="pt-fte">{f}.{enlace}</p></div></template>')
    filas = ''.join(f'<li><span>{a}</span><p>{x}</p></li>' for a, x in usos)
    pops += (f'<template id="pop-pq-{key}-usos"><div class="pop-prof v7-pop"><p class="kicker">{usos_tit[0]}</p><h2>{usos_tit[1]}</h2>'
             f'<ul class="pq-usos">{filas}</ul>' + ('' if cuerpo else '<p class="pt-fte">Ejemplos de rubros y cargos distintos; los datos de cada ejercicio son inventados.</p>') + '</div></template>')
    dt, dpasos, dprompt = demo
    pops += (f'<template id="pop-pq-{key}-demo"><div class="pop-prof v7-pop"><p class="kicker">Demo para hoy</p><h2>{dt}</h2>'
             f'<ol class="v7-lista">{"".join(f"<li>{p}</li>" for p in dpasos)}</ol>'
             + (f'<p class="v7-lectura pq-prompt">{_h.escape(dprompt)}</p>{_copia(dprompt)}' if dprompt else '') + '</div></template>')
    centro = cuerpo or f'<div class="pq-casos" style="--n:{len(casos)}">{tarjetas}</div>'
    return f'''<section class="slide pq-sirve" data-titulo="¿Para qué sirve? · {kicker}" data-parte="{B[key]}">
  <header class="cab"><p class="kicker anim">{kicker} · ¿Para qué sirve en tu trabajo?</p><h1 class="anim" style="--d:1">{titulo}</h1></header>
  {centro}
  <div class="pq-pie anim" style="--d:6">
    <p class="pq-clave">{ICO("lightbulb")}<span>{clave}</span></p>
    <div class="pq-bots"><button type="button" class="tb-bot" data-popup="pq-{key}-usos">{ICO("briefcase")}<span>Usos en tu trabajo</span></button>
    <button type="button" class="tb-bot v7-hackbot" data-popup="pq-{key}-demo">{ICO("sparkles")}<span>Demo para hoy</span></button></div>
  </div>
  {pops}
  {fuente(fte)}
  {notas(*notas_txt)}
</section>'''


# ======================================================================================= Módulo 4
def m4t1(B, notas, fuente):
    prods = [('image', 'Afiche', 'para pasillos y bodegas'), ('volume-2', 'Aviso de 30 s', 'por altavoz o radio'),
             ('video', 'Video de 1 min', 'para quien entra nuevo'), ('list-checks', 'Checklist', 'de bolsillo, para el turno'),
             ('languages', 'En otro idioma', 'para compañeros extranjeros'), ('headphones', 'Pódcast de 3 min', 'para escuchar en el trayecto')]
    cuerpo = ('<div class="pq-uno anim" style="--d:2"><div class="pq-doc">' + ICO('file-text')
              + '<b>Procedimiento de evacuación</b><small>Un solo documento (ficticio)</small></div><div class="pq-prods">'
              + ''.join(f'<div class="pq-prod" style="--k:{k}"><span>{ICO(i)}</span><div><b>{t}</b><small>{x}</small></div></div>'
                        for k, (i, t, x) in enumerate(prods)) + '</div></div>')
    usos = [('Consultar un dato exacto', 'Documento escrito'), ('Entender un proceso de una mirada', 'Infografía'),
            ('Aprender mientras manejas o caminas', 'Audio'), ('Ver cómo se hace una tarea', 'Video tutorial'),
            ('Ensayar una situación difícil', 'Video de simulación'), ('Llegar a quien habla otro idioma', 'Audio o video traducido'),
            ('Imaginar una propuesta antes de gastar', 'Imagen conceptual'), ('Revisar cifras', 'Gráfico con datos verificados')]
    demo = ('Un documento, tres formatos',
            ['Pega en Gemini o ChatGPT un procedimiento ficticio de una página.', 'Pide las tres versiones con el prompt de abajo.',
             '¿Alguna versión agregó algo que no estaba en el documento? Eso es lo primero que se revisa.'],
            'Con este procedimiento (ficticio) crea: 1) el texto de un afiche de 25 palabras; 2) un guion de 30 segundos para leer por altavoz, '
            'escrito para el oído; 3) un guion de video de 60 segundos en 4 escenas. Usa solo la información del documento; si algo falta, márcalo con [FALTA].')
    return lamina(B, notas, fuente, 'm4t1', 'Módulo 4 · Tema 1', '¿Qué de lo que hoy escribes se entendería mejor como imagen, audio o video?',
                  [], usos, demo, 'Una sola fuente, muchos formatos: cambia según quién lo recibe, nunca lo que dice.',
                  'Ejemplo ficticio. Idea de «reutilizar contenidos»: un original, varias piezas para públicos distintos.',
                  ('Abre el módulo con esta pregunta y deja que respondan en el chat antes de mostrar nada.',
                   'El mismo procedimiento sirve para un afiche, un aviso por altavoz, un video para nuevos, un checklist, otro idioma o un pódcast. Lo que cambia es quién lo recibe y dónde.',
                   '«Usos en tu trabajo» abre una tabla para elegir el formato según la necesidad. Remata: un contrato hecho pódcast ayuda a entenderlo, pero no reemplaza leerlo.'),
                  cuerpo=cuerpo, usos_tit=('¿Qué formato elijo?', 'Según lo que necesita quien lo recibe'))


def m4t2(B, notas, fuente):
    casos = [
        ('shield-alert', 'Peligros en obras viales', 'EE. UU. · 2026', 'Imágenes generadas de 75 accidentes reales para capacitar en seguridad.',
         ['Investigadores de la Universidad de Pittsburgh generaron 750 imágenes a partir de 75 relatos de accidentes graves en obras viales, para usarlas como material de capacitación.',
          'Con una imagen por caso, 8 de cada 10 resultaron aceptables para enseñar. La ventaja: mostrar el peligro sin exponer a nadie.'],
         'Neece, Smetana y Khazanovich (2026), Universidad de Pittsburgh, arXiv 2605.11276; incluido en el repositorio SCALE de Stanford',
         'https://scale.stanford.edu/ai/repository/generative-ai-visualizing-highway-construction-hazards-through-synthetic-images-and'),
        ('palette', 'Envases de Barbie', 'Mattel · 2024', 'Sus diseñadores generan ideas de imagen y color; después las pulen personas.',
         ['El equipo de envases de Barbie usa un generador de imágenes con instrucciones de texto para proponer ideas de fondo y paletas de color.',
          'Lo usa en la etapa de ideas, para ponerse de acuerdo antes; marketing aprueba y los diseñadores terminan cada pieza.'],
         'Adobe (27-06-2024), blog; DIELINE (16-10-2024)', 'https://blog.adobe.com/en/publish/2024/06/27/barbie-adobe-firefly-bringing-magic-to-mattels-packaging'),
        ('shopping-bag', 'Currys', 'Reino Unido · 2025', 'Su campaña de vuelta a clases partió de imágenes de referencia con su estilo.',
         ['La cadena de tecnología generó imágenes y plantillas para su campaña de vuelta a clases a partir de imágenes de referencia de su marca, y las adaptó a distintos formatos.',
          'El equipo creativo planea usarlo en otras campañas.'],
         'Retail Technology Innovation Hub (17-04-2025)', 'https://retailtechinnovationhub.com/home/2025/4/16/currys-helps-marketing-team-by-embedding-adobe-firefly-generative-ai-tech-into-creative-workflow')]
    usos = [('Prevención de riesgos', 'Una imagen con siete peligros escondidos para que el equipo los encuentre.'),
            ('Salud', 'Una lámina simple para explicar a pacientes cómo prepararse para un examen.'),
            ('Educación', 'Ilustraciones propias para una guía de estudiantes.'),
            ('Comercio', 'Foto de producto con fondo limpio para el catálogo o las redes.'),
            ('Mantención y obras', 'Cómo podría quedar un espacio antes de pedir presupuesto.'),
            ('Logística', 'Señalética clara para la bodega o el estacionamiento.'),
            ('Atención de público', 'Afiche con el horario y los pasos de un trámite.'),
            ('Comunicaciones', 'Un personaje propio, como EMPO, para todas las campañas.')]
    demo = ('Encuentra los siete riesgos',
            ['Genera la imagen con el prompt de abajo en Gemini o ChatGPT.', 'Muéstrala: el chat busca los riesgos contra el reloj.',
             'Pide una segunda versión con los riesgos marcados y revisa que estén los siete: a veces falta uno.'],
            'Genera una ilustración realista de una bodega ficticia con siete riesgos laborales escondidos: un cable suelto en el paso, una salida bloqueada, '
            'líquido junto a un enchufe, cajas mal apiladas, una escalera inestable, un extintor tapado y una persona sin calzado de seguridad. '
            'No marques los riesgos: es un ejercicio de capacitación.')
    return lamina(B, notas, fuente, 'm4t2', 'Módulo 4 · Tema 2', '¿Qué necesitas mostrar para que se entienda sin leer?',
                  casos, usos, demo, 'La imagen muestra; tú verificas: textos, cifras y detalles pueden salir mal aunque se vea perfecta.',
                  'Universidad de Pittsburgh (2026); Adobe (2024); DIELINE (2024); Retail Technology Innovation Hub (2025).',
                  ('Pregunta y deja responder en el chat. Después, los tres casos: uno de seguridad, uno de diseño de envases y uno de comercio.',
                   'El de obras viales es una investigación, no una empresa: sirve para mostrar peligros sin exponer a nadie.',
                   '«Demo para hoy»: genera la bodega con siete riesgos y que el chat los busque.'))


def m4t3(B, notas, fuente):
    casos = [
        ('phone', 'Municipalidad de Temuco', 'Chile · 2025', 'Una línea con IA atiende trámites las 24 horas, junto a personas.',
         ['La Municipalidad creó una línea telefónica con IA que atiende las 24 horas: por ahí se piden trámites, como información de patentes comerciales.',
          'Para lograrlo, primero actualizó la información de todos sus trámites y preguntas frecuentes. Espera unas 32.000 llamadas al año y combina la IA con atención humana.',
          'Lo expuso en un seminario de modernización del Estado del Ministerio de Hacienda.'],
         'Ministerio de Hacienda (25-07-2025); Universidad de Chile (25-07-2025)',
         'https://www.hacienda.cl/index.php/noticias-y-eventos/noticias/mejoras-en-educacion-salud-y-pensiones-a-partir-de-ia-los-casos-de-exito'),
        ('eye', 'Centro cultural de Leżajsk', 'Polonia · 2026', 'Audiodescripciones de 18 pinturas para personas con discapacidad visual o cognitiva.',
         ['El centro cultural municipal grabó con voces generadas una audiodescripción por cada obra de una exposición. Más de 500 visitantes las usaron, entre ellos grupos de escuelas especiales.',
          'También usa esas voces en anuncios y en una ruta turística.'],
         'ElevenLabs (24-07-2026), caso publicado por el proveedor', 'https://elevenlabs.io/blog/how-mck-leajsk-uses-elevenlabs-to-make-culture-accessible'),
        ('mic', 'Cámara de los Lores', 'Reino Unido · 2026', 'Una parlamentaria habló con su propia voz, recreada con IA.',
         ['Jane Campbell tiene atrofia muscular espinal; desde 2012 otra persona leía sus discursos.',
          'Con grabaciones antiguas de su voz generó el audio de su discurso y lo reprodujo con un dispositivo de asistencia. Es su voz y con su consentimiento: el uso correcto de clonar.'],
         'ElevenLabs (13-10-2026), caso publicado por el proveedor', 'https://elevenlabs.io/blog/first-ever-ai-voiced-speech-uk-parliament')]
    usos = [('Transporte y terreno', 'Instrucciones de seguridad para escuchar en ruta.'),
            ('Salud', 'Indicaciones después de la consulta, en audio para el paciente.'),
            ('Comercio', 'Aviso por altavoz de cierre o de una promoción.'),
            ('Atención telefónica', 'Mensaje de bienvenida con horarios y opciones.'),
            ('Recursos humanos', 'Inducción en audio para el primer día.'),
            ('Educación', 'Resumen en audio de una guía para estudiantes.'),
            ('Turismo y cultura', 'Audioguía de un recorrido.'),
            ('Capacitación', 'Un reclamo ficticio para ensayar la atención.')]
    demo = ('Ensaya con un cliente molesto',
            ['Pide el diálogo con el prompt de abajo.', 'Dale voz a cada personaje en ElevenLabs (el plan gratis sirve para practicar).',
             'Reprodúcelo: el chat encuentra los dos errores de atención.'],
            'Escribe un diálogo de 6 líneas entre un cliente que lleva tres semanas esperando una respuesta y la persona que lo atiende. '
            'Incluye dos errores de atención (por ejemplo, interrumpir o culpar a otra área) para que un grupo los encuentre. Datos inventados.')
    return lamina(B, notas, fuente, 'm4t3', 'Módulo 4 · Tema 3', '¿Quién necesita escuchar lo que hoy solo está escrito?',
                  casos, usos, demo, 'Audio gratis no es audio para publicar: el plan gratuito de ElevenLabs no permite uso comercial.',
                  'Ministerio de Hacienda (2025); ElevenLabs (2026), casos del proveedor; ElevenLabs (s. f.), centro de ayuda sobre el plan gratuito.',
                  ('Los tres casos van de lo cercano a lo humano: un municipio chileno, un museo accesible y una parlamentaria que recuperó su voz.',
                   'El de la Cámara de los Lores conecta con «Así te clona»: clonar la propia voz, con consentimiento, es el uso correcto.',
                   'Plan gratis de ElevenLabs: uso personal, sin uso comercial y con atribución.'))


def m4t4(B, notas, fuente):
    casos = [
        ('plane', 'LATAM Airlines', 'Chile', 'Más de 300 videos de capacitación con IA, en tres idiomas.',
         ['Capacita con videos generados con IA a carga, tripulación de cabina, ventas, finanzas y recursos humanos, en español, portugués e inglés: más de 16.000 personas.',
          'Un video tomaba de 30 a 60 días; ahora, cinco días como máximo. Para actualizarlo editan el guion y lo vuelven a generar.'],
         'Synthesia (s. f.), caso publicado por el proveedor', 'https://www.synthesia.io/es/case-studies/latam-airlines'),
        ('landmark', 'Municipio de Walsall', 'Reino Unido', 'Explica sus servicios en video, en 52 idiomas.',
         ['Usa videos con avatares de sus propios funcionarios para explicar limpieza de calles, asistencia social, educación y beneficios; también para capacitación interna.',
          'Un mismo video se traduce a 52 idiomas y producirlo pasó de una semana a dos días.'],
         'Synthesia (s. f.), caso publicado por el proveedor', 'https://www.synthesia.io/case-studies/walsall-council'),
        ('shield-check', 'SENAPRED', 'Chile', 'Un tótem con avatar responde preguntas sobre emergencias.',
         ['En el museo de SENAPRED, niños y visitantes le preguntan en tiempo real a un avatar sobre terremotos, tsunamis, incendios y el kit de emergencia.',
          'Lo desarrollaron empresas chilenas; no encontramos datos publicados por el propio SENAPRED.'],
         'IA360 (s. f.); Tecnoinver (s. f.), casos publicados por los proveedores', 'https://avatar.tecnoinver.cl/casos/senapred')]
    usos = [('Inducción', 'Bienvenida y qué hacer la primera semana.'), ('Salud', 'Cómo prepararse para un examen.'),
            ('Prevención', 'Qué hacer en una emergencia, paso a paso.'), ('Ciberseguridad', 'Una llamada falsa simulada para aprender a sospechar.'),
            ('Atención de público', 'Cómo pedir un certificado, en varios idiomas.'), ('Educación', 'Una cápsula de un minuto por semana.'),
            ('Mantención y terreno', 'Cómo usar un equipo nuevo.'), ('Ventas', 'Video vertical de un producto.')]
    demo = ('De manual a video en minutos',
            ['Sube a Gemini Notebook un manual ficticio de dos páginas.', 'En el panel Studio, «Resumen de vídeo», formato breve.',
             'Pega el foco de abajo y revisa que no agregue nada que no esté en el manual.'],
            'Explica este procedimiento a una persona que entra nueva: qué necesita, en qué orden y qué errores evitar. Usa solo la información de las fuentes.')
    return lamina(B, notas, fuente, 'm4t4', 'Módulo 4 · Tema 4', '¿Qué explicas una y otra vez que podría quedar en video?',
                  casos, usos, demo, 'Estos casos los publican los proveedores: muestran lo posible, no prueban que funcione igual en tu equipo.',
                  'Synthesia (s. f.), casos de LATAM Airlines y Walsall Council; IA360 y Tecnoinver (s. f.), caso SENAPRED. Publicados por los proveedores.',
                  ('Dos casos chilenos y uno municipal. Destaca LATAM: actualizan el video editando el guion, sin volver a grabar.',
                   'Aclara que son casos publicados por las empresas que venden la herramienta: buen ejemplo, no evaluación independiente.',
                   '«Demo para hoy»: un manual ficticio convertido en video breve con Gemini Notebook.'))


# ======================================================================================= Módulo 5
def m5t1(B, notas, fuente):
    casos = [
        ('landmark', 'Gobierno del Reino Unido', 'Reino Unido · 2024', '20.000 funcionarios probaron un asistente de IA: 26 minutos menos al día.',
         ['Durante tres meses, unos 20.000 funcionarios de 12 organismos usaron un asistente de IA para redactar documentos, resumir correos y preparar presentaciones.',
          'En promedio dijeron ahorrar 26 minutos al día; el 17 % no notó ahorro. Es lo que informaron los propios usuarios.'],
         'GOV.UK (02-06-2025), informe del gobierno británico',
         'https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report/microsoft-365-copilot-experiment-cross-government-findings-report-html'),
        ('scale', 'Ministerio del Trabajo británico', 'Reino Unido · 2025', 'La comparación más rigurosa: 19 minutos al día, siempre con revisión.',
         ['Compararon a 3.549 funcionarios que usaban el asistente con 2.535 que no lo tenían.',
          'Ahorraron 19 minutos al día, sobre todo al buscar información, redactar correos y resumir. Los usuarios insisten: lo que produce necesita revisión humana.'],
         'GOV.UK (29-01-2026), evaluación del DWP',
         'https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial'),
        ('file-text', 'Municipalidad de Renca', 'Chile · desde 2023', 'Un robot de software tramita las licencias médicas del personal municipal.',
         ['«RencaBot» lee las licencias en el portal, cruza los datos del trabajador y sus liquidaciones, tramita la licencia y, cuando corresponde, el reembolso.',
          'Es automatización con reglas, sin IA generativa: no todo lo que se automatiza necesita IA.'],
         'Municipalidad de Renca, presentación publicada por la Asociación Chilena de Municipalidades (12-2025)',
         'https://www.achm.cl/wp-content/uploads/2025/12/Innovaciones-Municipales.pdf')]
    usos = [('Administración', 'Registrar las facturas que llegan por correo.'), ('Salud', 'Confirmar horas y recordar indicaciones.'),
            ('Educación', 'Ordenar y responder las consultas frecuentes de apoderados.'), ('Comercio', 'Actualizar stock y precios desde una planilla.'),
            ('Logística', 'Avisar al cliente cuando un despacho se atrasa.'), ('Recursos humanos', 'Tramitar solicitudes que siempre siguen los mismos pasos.'),
            ('Atención de público', 'Clasificar reclamos por tema.'), ('Terreno', 'Pasar notas de voz a un informe de visita.')]
    demo = ('Tu matriz en dos minutos',
            ['Escribe cinco tareas que haces cada semana.', 'Pega el prompt de abajo en Gemini, ChatGPT o Claude.',
             'Elige la de impacto alto y riesgo bajo: esa va primero.'],
            'Estas son cinco tareas que hago cada semana: [lista]. Para cada una dime cuántas veces se repite, si sigue reglas claras, '
            'qué riesgo hay si sale mal (bajo, medio o alto) y si conviene automatizarla ahora, más adelante o nunca. Devuélvelo en una tabla y no inventes datos que no te di.')
    return lamina(B, notas, fuente, 'm5t1', 'Módulo 5 · Tema 1', '¿Cuánto de tu semana se va en tareas que se repiten igual?',
                  casos, usos, demo, 'Según la OIT, uno de cada cuatro empleos está expuesto a la IA generativa: lo más probable es que cambie, no que desaparezca.',
                  'GOV.UK (2025 y 2026); Municipalidad de Renca vía ACHM (2025); OIT y NASK (20-05-2025), índice mundial de exposición a la IA generativa.',
                  ('Dos mediciones oficiales del Reino Unido: unos 20 a 26 minutos al día. No es magia, son minutos que se suman.',
                   'Renca muestra que mucha automatización útil no usa IA: reglas claras, un robot de software y listo.',
                   'Cierra con la OIT: la cifra mide exposición, no despidos. Los empleos administrativos son los más expuestos.'))


def m5t2(B, notas, fuente):
    casos = [
        ('message-circle', 'Municipalidad de Puerto Varas', 'Chile · 2026', 'Denuncias ambientales por WhatsApp: la IA las clasifica y las deriva.',
         ['El vecino escribe por WhatsApp y envía foto, ubicación y descripción. La IA clasifica la denuncia (microbasural, residuos voluminosos o mascotas) y la deriva a la unidad que corresponde.',
          'Es un piloto desde noviembre de 2026: la meta es responder en 5 días hábiles en vez de 10. Aún no hay resultados medidos.'],
         'El Desconcierto (25-11-2026)',
         'https://eldesconcierto.cl/hoja-ruta/puerto-varas-suma-ia-via-whatsapp-recibir-denuncias-ambientales-y-responderlas-la-mitad-del-tiempo-n5464399'),
        ('phone', 'Tesorería General de la República', 'Chile · 2025', 'Un agente de voz resolvió el 60 % de las consultas de la Operación Renta.',
         ['Responde por teléfono más de 50 tipos de consultas. Cuando hacen falta datos sensibles, transfiere la llamada a un ejecutivo con el contexto.',
          'Atendió más de 43.000 llamadas y resolvió el 60 % sin intervención humana, según el proveedor.'],
         'Portal Innova (23-07-2026), contenido del proveedor', 'https://portalinnova.cl/?p=251262'),
        ('users', 'Servicio Civil de Uruguay', 'Uruguay · 2026', 'Un asistente responde o deriva: 2.000 consultas en tres meses.',
         ['Un asistente disponible todo el día responde las consultas sobre concursos públicos o las deriva a un equipo especializado.',
          'El 40 % se respondió solo y el 28 % pasó a personas; más de la mitad llegó fuera del horario de oficina.'],
         'Gobierno de Uruguay, gub.uy (29-06-2026)',
         'https://www.gub.uy/oficina-nacional-servicio-civil/comunicacion/noticias/asistente-virtual-onsc-respondio-2000-consultas-sus-primeros-tres-meses')]
    usos = [('Atención de público', 'Consulta por WhatsApp → la IA la clasifica → llega al área correcta.'),
            ('Salud', 'Reserva → recordatorio automático → confirmación del paciente.'),
            ('Educación', 'Entrega de una tarea → la IA la resume → el profesor revisa.'),
            ('Comercio', 'Pedido web → la IA redacta la confirmación → despacho.'),
            ('Recursos humanos', 'Postulación → la IA resume el CV → una persona decide.'),
            ('Mantención', 'Reporte con foto → ticket → técnico asignado.'),
            ('Administración', 'Factura por correo → planilla → aviso a finanzas.'),
            ('Comunicaciones', 'Noticia interna → la IA la adapta a tres canales → aprobación.')]
    demo = ('Dibuja tu flujo con la IA',
            ['Elige una tarea que siempre haces en los mismos pasos.', 'Pega el prompt de abajo.',
             'Marca dónde revisa una persona: ese paso no se salta.'],
            'Quiero automatizar esta tarea: [describe]. Dibújala como flujo: qué la dispara, los pasos, qué hace la IA, dónde revisa una persona y qué sale al final. '
            'Máximo 6 pasos. Dime con qué herramienta gratuita haría cada paso y qué podría salir mal en cada uno.')
    return lamina(B, notas, fuente, 'm5t2', 'Módulo 5 · Tema 2', '¿Qué pasa hoy entre que llega una solicitud y alguien responde?',
                  casos, usos, demo, 'Todo flujo tiene la misma forma: llega algo, la IA ordena, una persona decide lo delicado y sale la respuesta.',
                  'El Desconcierto (25-11-2026); Portal Innova (23-07-2026), contenido del proveedor; gub.uy (29-06-2026).',
                  ('Tres flujos reales con la misma forma: disparador, IA que clasifica o responde, derivación a personas.',
                   'Fíjate en lo común: los tres derivan a una persona lo sensible. Tesorería pasa la llamada cuando hay datos personales.',
                   'Puerto Varas es un piloto: tiene metas, todavía no resultados. Es honesto decirlo.'))


def m5t3(B, notas, fuente):
    casos = [
        ('scale', 'Corte Suprema de Chile', 'Chile · 2026', 'Una abogada citó libros inexistentes, inventados por un chatbot.',
         ['Presentó un recurso con citas de libros que no existen, atribuidas a profesores reales; uno de ellos integraba la sala que la sancionó.',
          'Resultado: un mes de suspensión y multa de 5 UTM. El control que lo evitaba: verificar cada cita en la fuente original.'],
         'Emol (04-06-2026)', 'https://www.emol.com/noticias/Nacional/2026/06/04/1201844/abogada-sancionada-ia-citas-doctrinales.html'),
        ('plane', 'Air Canada', 'Canadá · 2024', 'Su chatbot inventó una regla de reembolso y la aerolínea tuvo que pagar.',
         ['El chatbot le dijo a un pasajero en duelo que podía pedir una tarifa especial después del viaje; la política real no lo permitía. La aerolínea alegó que el chatbot era «una entidad separada».',
          'El tribunal la hizo responsable. Control: que responda solo desde la política oficial y derive a una persona lo que involucra dinero.'],
         'CBS News (19-02-2024)', 'https://www.cbsnews.com/news/aircanada-chatbot-discount-customer'),
        ('landmark', 'Robodebt', 'Australia · 2016-2019', 'El Estado cobró deudas calculadas por un sistema, sin revisión humana.',
         ['Un sistema calculó deudas de personas con beneficios sociales promediando sus ingresos del año; los cálculos eran inexactos y no se ajustaban a la ley.',
          'La comisión investigadora recomendó más revisión humana de las decisiones automatizadas. Control: que una persona revise cada caso antes de cobrar.'],
         'Comisión Real sobre Robodebt (2023), resumen del informe final', 'https://www.apra.gov.au/sites/default/files/2024-02/Robodebt%20Royal%20Commision%20-%20Overview%20of%20Final%20Report.pdf')]
    usos = [('Salud', 'Una indicación que llega al paciente.'), ('Legal', 'Toda cita, ley o fallo antes de presentarlo.'),
            ('Finanzas', 'Pagos, montos y devoluciones.'), ('Recursos humanos', 'Decisiones sobre personas: contratar o desvincular.'),
            ('Atención de público', 'Respuestas sobre plazos, dinero o excepciones.'), ('Comunicaciones', 'Lo que sale con el nombre de la empresa.'),
            ('Educación', 'Notas y retroalimentación a estudiantes.'), ('Seguridad', 'Instrucciones de emergencia.')]
    demo = ('Pon a prueba una respuesta',
            ['Pega una política ficticia de devoluciones y una consulta de cliente.', 'Usa el prompt de abajo.',
             'Mira lo que la IA marcó: eso es lo que una persona revisa antes de enviar.'],
            'Te pego nuestra política (ficticia) de devoluciones: [política]. Responde a este cliente: [consulta]. Después, en una lista aparte, '
            'marca cada afirmación de tu respuesta que no esté en la política y dime qué debe revisar una persona antes de enviarla.')
    return lamina(B, notas, fuente, 'm5t3', 'Módulo 5 · Tema 3', '¿Qué pasa cuando nadie revisa lo que la IA entrega?',
                  casos, usos, demo, 'La responsabilidad no se delega: la empresa y la persona responden por lo que dice su IA.',
                  'Emol (04-06-2026); CBS News (19-02-2024); Comisión Real sobre Robodebt (2023), resumen publicado por APRA (2024).',
                  ('Tres escalas del mismo error: una persona (la abogada), una empresa (Air Canada) y un Estado (Robodebt).',
                   'En cada caso pregunta al chat: ¿dónde habría bastado una persona revisando?',
                   'Conecta con el juego siguiente: dónde poner a la persona en el flujo.'),
                  usos_tit=('Dónde poner a una persona', '¿Qué nunca sale sin revisión?'))
