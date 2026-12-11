/* =====================================================================
   Espacio de trabajo guiado (pedido del 03-12-2026): en las salas hay unos
   16 a 20 minutos por entrega, así que la página muestra un paso a la vez, como la
   guía de calificar en Moodle: a la izquierda, qué haces y el prompt listo;
   a la derecha, solo los campos de ese paso. Las tablas largas se llenan ficha
   por ficha. Todo cabe en una pantalla, sin bajar.

   No cambia el formulario: formulario.js lo arma, lo guarda y descarga el
   Word, el PDF o la planilla; aquí solo se ordena en pasos. «Ver todo en una
   página» vuelve al formulario completo.
   ===================================================================== */
(function () {
  'use strict';

  var P = window.PLANTILLAS;
  var id = document.body.getAttribute('data-entrega');
  var entrega = P && P.entregas.filter(function (e) { return e.id === id; })[0];
  var main = document.getElementById('contenido');
  var form = document.getElementById('formulario');
  if (!entrega || !main || !form) return;
  var AY = (window.AYUDAS || {})[id] || {};
  var MINUTOS = id.charAt(1) === '4' ? 16 : 20;   // los mismos que dice la presentación en «A trabajar»
  var HERRAMIENTAS = {
    gemini: { nombre: 'Gemini', url: 'https://gemini.google.com/app' }
  };

  /* Los pasos de cada entrega: qué haces (una línea), qué campos llenas y qué pasos del aula (con su prompt) lo apoyan.
     ver: un campo anterior que conviene tener a la vista; partirDe: botón para copiar ese campo y editarlo. */
  var RUTA = {
    'm4-1': { tipo: 'Ficha comparativa', pasos: [
      { t: 'Tu pieza', que: 'Una pieza visual o sonora de tu cargo: qué tipo es, para quién y dónde se verá o escuchará.', partes: ['pieza'], aula: [0] },
      { t: 'Compara dos herramientas', que: 'Las dos deben hacer ese tipo de pieza. Mismos tres puntos: tipo de pieza, licencia y un riesgo.', partes: ['comparacion'], aula: [1], ver: 'pieza' },
      { t: 'Lee sus términos', que: 'De la que más te sirva: qué permite y qué prohíbe su plan gratuito, y la fecha en que lo leíste.', partes: ['terminos', 'fecha'], aula: [2] },
      { t: 'Tu elección', que: 'Dos líneas: con cuál te quedas, por qué y qué vas a cuidar al usarla.', partes: ['eleccion'], aula: [3], ver: 'terminos' }
    ] },
    'm4-2': { tipo: 'Nota de tu afiche', pasos: [
      { t: 'Tu mensaje', que: 'Lo que tu equipo necesita recordar o cambiar, en no más de seis palabras.', partes: ['mensaje'], aula: [0] },
      { t: 'Tres versiones', que: 'Genera en Gemini tres versiones, cambiando un solo detalle cada vez, y anota qué viste en cada una.', partes: ['versiones'], aula: [1, 2] },
      { t: 'Prompt final y corrección', que: 'El prompt de la versión que elegiste y el sesgo o defecto que corregiste.', partes: ['prompt', 'sesgo'], aula: [2], ver: 'versiones' }
    ], final: { t: 'Compón, descarga y sube', corto: 'Subir', que: 'Compón el afiche en Canva, descarga esta nota y sube los dos archivos juntos.' } },
    'm4-3': { tipo: 'Nota de tu audio', pasos: [
      { t: 'Tu aviso y su uso', que: 'Un aviso de tu cargo que se entienda mejor escuchado: quién lo escucha, dónde y para qué.', partes: ['uso'], aula: [0] },
      { t: 'Guion para el oído', que: 'De 20 a 40 segundos leído en voz alta. Es el texto que pegas en ElevenLabs.', partes: ['guion'], aula: [1, 2], ver: 'uso' },
      { t: 'Tu nota de tres líneas', que: 'Herramientas y uso, derechos de la voz y la música, y consentimiento.', partes: ['herramienta', 'derechos', 'consentimiento'], aula: [3] }
    ], final: { t: 'Junta, descarga y sube', corto: 'Subir', que: 'Exporta un solo audio (MP3 o M4A), descarga esta nota y sube los dos juntos.' } },
    'm4-4': { tipo: 'Guion y ficha de uso ético', pasos: [
      { t: 'Guion por secuencias', que: 'De 5 a 7 secuencias, una idea cada una; los segundos suman 60.', partes: ['guion'], aula: [0] },
      { t: 'Tu clip', que: 'Qué cuenta, para quién y cuánto dura al final (de 55 a 65 segundos).', partes: ['clip'], aula: [1, 2] },
      { t: 'Ficha de uso ético', que: 'Cada recurso del clip con su herramienta, su plan, su licencia y su atribución, y el consentimiento.', partes: ['recursos', 'consentimiento'], aula: [3] }
    ], final: { t: 'Exporta, descarga y sube', corto: 'Subir', que: 'Exporta el clip en MP4, descarga la ficha y sube los dos (o el enlace del clip).' } },
    'm5-1': { tipo: 'Matriz de impacto y riesgo', pasos: [
      { t: 'Tres tareas y seis preguntas', que: 'Tres tareas de tu cargo y a qué preguntas de impacto y de riesgo respondiste «sí».', partes: ['preguntas'], aula: [0, 1] },
      { t: 'Tu matriz', que: 'Cada tarea con verbo y objeto, su impacto, su riesgo y su cuadrante.', partes: ['matriz'], aula: [2], ver: 'preguntas' },
      { t: 'Cuál va primero', que: 'Dos líneas: la tarea, su cuadrante, una razón de impacto y otra de riesgo.', partes: ['primero'], aula: [3], ver: 'matriz' }
    ] },
    'm5-2': { tipo: 'Flujo probado', pasos: [
      { t: 'Tu tarea', que: 'Una tarea que se repite (la de tu matriz u otra) y con qué la vas a armar.', partes: ['tarea'], aula: [0] },
      { t: 'Los pasos del flujo', que: 'De 3 a 5 pasos con lo que recibe y entrega cada uno; uno con IA y otro con correo, planilla o calendario.', partes: ['pasos'], aula: [1] },
      { t: 'Hazlo correr', que: 'Constrúyelo con datos inventados y toma 2 capturas: el flujo armado y un resultado.', partes: ['capturas'], aula: [2] },
      { t: 'Una falla corregida', que: 'Pruébalo con un caso hecho para fallar: qué probaste, qué falló, dónde, qué cambiaste y cómo salió.', partes: ['falla'], aula: [3], ver: 'pasos' }
    ], final: { t: 'Pega las capturas y sube', corto: 'Subir', que: 'Descarga en Word, pega tus 2 capturas en su recuadro y sube el archivo en PDF o Word.' } },
    'm5-3': { tipo: 'Supervisión y contingencia', pasos: [
      { t: 'El flujo', que: 'El tuyo del tema 2 o el de Rosa, con sus pasos en una línea.', partes: ['flujo'], aula: [0] },
      { t: 'Riesgos y controles', que: 'Una fila por paso: qué puede salir mal, tipo, nivel y, si es alto, el control y su responsable.', partes: ['controles'], aula: [0, 1], ver: 'flujo' },
      { t: 'Plan de contingencia', que: 'Seis respuestas cortas, sin depender de la herramienta que falló.', partes: ['contingencia'], aula: [2] },
      { t: 'Efecto de los controles', que: 'Dos líneas: qué errores detendrían y si valen el tiempo que piden.', partes: ['efecto'], aula: [3], ver: 'controles' }
    ] }
  };
  /* Cuándo está listo cada paso */
  var LISTO = {
    'm4-1': ['Dice tipo, para quién y dónde.', 'Las dos herramientas con los tres puntos completos.', 'Lo que permite, lo que prohíbe y la fecha.', 'Dos líneas: elección, porqué y uso ético.'],
    'm4-2': ['Seis palabras o menos.', 'Tres versiones, cada una con un solo detalle distinto.', 'El prompt final y un sesgo o defecto concreto, ya corregido.'],
    'm4-3': ['Qué aviso, quién lo escucha, dónde y para qué.', 'Se lee en 20 a 40 segundos, en oraciones cortas.', 'Las tres líneas, con plan, condiciones y consentimiento.'],
    'm4-4': ['Apertura, puntos clave, llamado a la acción y cierre; suma 60.', 'Dura de 55 a 65 segundos.', 'Todos los recursos del clip, con licencia, y el consentimiento.'],
    'm5-1': ['Tres tareas con sus «sí» anotados.', 'Cada tarea con verbo y objeto, y un cuadrante que calza.', 'Dos líneas con una razón de impacto y otra de riesgo.'],
    'm5-2': ['Dice la tarea y la herramienta.', 'De 3 a 5 pasos, cada uno con lo que recibe y entrega.', 'Las 2 capturas, listas para pegar en el Word.', 'Las cinco filas de la falla completas.'],
    'm5-3': ['Los pasos del flujo, en una línea.', 'Cada paso con su riesgo; cada riesgo alto con control y responsable.', 'Seis respuestas concretas.', 'Dos líneas sobre el efecto.']
  };
  /* Ayuda de cada paso: haz (qué haces, en orden) y ojo (el error más común) */
  var AYUDA = {
    'm4-1': [
      { haz: ['Piensa en una pieza que de verdad necesites: un afiche, un aviso de audio.', 'Escribe si es imagen o audio, para quién y dónde se verá o escuchará.'], ojo: 'Una sola pieza: es la base de toda la ficha.' },
      { haz: ['Elige dos herramientas gratuitas que hagan ese tipo de pieza.', 'Llena las dos filas con los mismos tres puntos.', 'En «licencia», copia lo que dicen sus términos, no lo que crees.'], ojo: 'Si una no hace ese tipo de pieza, no sirve para comparar.' },
      { haz: ['Abre la página de términos o condiciones de la que más te sirve.', 'Copia entre comillas lo que permite y lo que prohíbe el plan gratuito.', 'Escribe la fecha de hoy.'], ojo: 'Sin fecha, el criterio de la licencia queda a medias.' },
      { haz: ['Línea 1: con cuál te quedas y por qué, según su licencia.', 'Línea 2: qué vas a cuidar al usarla.'], ojo: 'La elección tiene que calzar con lo que dicen los términos.' }
    ],
    'm4-2': [
      { haz: ['Piensa en algo que tu equipo olvida o debería cambiar.', 'Escríbelo como orden o recordatorio, en seis palabras o menos.'], ojo: 'Si no cabe en seis palabras, no se lee de lejos.' },
      { haz: ['Copia el prompt, cambia los [corchetes] y genera la versión 1.', 'Cambia un solo detalle y genera la 2; otro y genera la 3.', 'En cada fila anota el detalle y lo que viste: quién actúa, quién mira, diversidad, letras, cosas raras.'], ojo: 'Pide la imagen sin texto: el mensaje va en Canva.' },
      { haz: ['Pega el prompt de la versión que elegiste.', 'Nombra el sesgo o defecto y cómo lo corregiste.'], ojo: '«Revisé los sesgos» no basta: di cuál.' }
    ],
    'm4-3': [
      { haz: ['Elige un aviso de tu cargo que alguien escucharía: en una reunión, un altavoz, un mensaje de voz.', 'Escribe quién, dónde y para qué.'], ojo: 'Si se entiende mejor leído, elige otro.' },
      { haz: ['Copia el prompt y pide el borrador.', 'Léelo en voz alta con cronómetro y ajústalo a 20-40 segundos.', 'Pégalo en ElevenLabs y escúchalo completo.'], ojo: 'Lo que la voz lee mal se arregla en el texto.' },
      { haz: ['Línea 1: herramientas y plan de la voz, la música y el montaje.', 'Línea 2: qué permiten sus condiciones y si piden atribución, con fecha.', 'Línea 3: de quién es la voz y su consentimiento.'], ojo: 'Revisa las condiciones de la voz y también las de la música.' }
    ],
    'm4-4': [
      { haz: ['Copia el prompt y pide el guion a Gemini.', 'Pasa cada secuencia a su fila: parte, texto, imagen y segundos.', 'Cronometra la locución y ajusta hasta que sume 60.'], ojo: 'Una sola idea por secuencia.' },
      { haz: ['Genera o reutiliza las imágenes, la voz y la música.', 'Monta en CapCut o Canva y exporta en MP4.', 'Anota aquí qué cuenta el clip, para quién y cuánto dura.'], ojo: 'No aceleres la voz para que quepa: acorta el texto.' },
      { haz: ['Una fila por recurso: imágenes, voz, música y montaje.', 'Para cada uno, herramienta y plan, licencia y si pide atribución.', 'Escribe el consentimiento o «no aparecen personas ni voces reales».'], ojo: 'Si falta un recurso del clip, baja el criterio de la ficha.' }
    ],
    'm5-1': [
      { haz: ['Escribe tres tareas de tu cargo con verbo y objeto.', 'Pásalas por las tres preguntas de impacto y las tres de riesgo.', 'Anota a cuáles respondiste «sí».'], ojo: 'Un área («administración») no es una tarea.' },
      { haz: ['Copia cada tarea en su fila.', 'Dos o tres «sí» = alto; cero o uno = bajo.', 'Elige el cuadrante que corresponde.'], ojo: 'El cuadrante tiene que calzar con el impacto y el riesgo.' },
      { haz: ['Nombra la tarea que va primero y su cuadrante.', 'Da una razón de impacto y otra de riesgo.'], ojo: 'Si eliges una tarea «Con supervisión», di por qué igual va primero.' }
    ],
    'm5-2': [
      { haz: ['Toma la tarea que va primero en tu matriz (o trae la de la actividad 5).', 'Escribe con qué la vas a armar: Make, Gemini o ChatGPT.'], ojo: 'Conecta solo una cuenta de práctica.' },
      { haz: ['Una fila por paso: qué hace, qué recibe y qué entrega.', 'Revisa que lo que entrega un paso sea lo que recibe el siguiente.', 'Marca cuál usa IA y cuál usa correo, planilla o calendario.'], ojo: 'Menos de 3 o más de 5 pasos no cumple.' },
      { haz: ['Arma el flujo con datos inventados y hazlo correr.', 'Toma una captura del flujo armado y otra del resultado.', 'Aquí anota qué muestra cada una; las pegas en el Word.'], ojo: 'Tapa cualquier correo o nombre real.' },
      { haz: ['Prueba una fila casi vacía o una que la condición debe detener.', 'Mira el historial: ¿en qué paso falló?', 'Corrige la causa, repite y anota cómo salió.'], ojo: 'Si no falla, prueba un caso más difícil.' }
    ],
    'm5-3': [
      { haz: ['Escribe los pasos de tu flujo en una línea, o usa el de Rosa.'], ojo: 'Si tu flujo no funcionó, el de Rosa sirve igual.' },
      { haz: ['Una fila por paso: qué puede salir mal y de qué tipo es.', 'Marca bajo o alto.', 'Para cada alto: dónde revisa una persona y qué cargo es responsable.'], ojo: 'Lo que sale hacia otras personas se revisa antes de salir.' },
      { haz: ['Responde las seis preguntas con acciones concretas.', 'La de «a mano» tiene que funcionar sin la herramienta que falló.'], ojo: '«El equipo» o «el sistema» no deciden: nombra un cargo.' },
      { haz: ['Línea 1: qué errores detendrían tus controles.', 'Línea 2: cuánto tiempo piden y si valen la pena.'], ojo: 'Sin estas dos líneas, el primer criterio queda a medias.' }
    ]
  };
  var AYUDA_INICIO = { haz: ['Escribe tu nombre y tu cargo: salen impresos en el archivo.', 'Mira la ruta: son los pasos de esta actividad.',
    '¿No tienes un caso a mano? Abre los datos de prueba o carga el ejemplo y cámbialo por el tuyo.'],
    ojo: 'Lo que escribes se guarda en este navegador: puedes cerrar y volver.' };
  var AYUDA_FINAL = { haz: ['Revisa la lista: cada paso dice si está listo.', 'Descarga tu archivo.',
    'En el aula, entra al tema → «Entrega y revisión docente» → «Agregar entrega», adjunta el archivo y pulsa «Guardar cambios».'],
    ojo: 'Si se acaba el tiempo, descarga y sube lo que tengas: tienes un reenvío.' };

  var ruta = RUTA[id];
  if (!ruta) return;
  ruta.pasos.forEach(function (p, k) {
    if (LISTO[id] && LISTO[id][k]) p.listo = LISTO[id][k];
    if (AYUDA[id] && AYUDA[id][k]) p.ayuda = AYUDA[id][k];
  });

  /* ---------- Piezas ---------- */
  function h(tag, props, hijos) {
    var el = document.createElement(tag);
    Object.keys(props || {}).forEach(function (k) {
      var v = props[k];
      if (v == null || v === false) return;
      if (k === 'class') el.className = v;
      else if (k === 'text') el.textContent = v;
      else if (k === 'html') el.innerHTML = v;
      else if (k.indexOf('on') === 0) el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v === true ? '' : v);
    });
    (hijos || []).forEach(function (c) { if (c != null) el.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return el;
  }
  function campo(clave) { return document.getElementById('f-' + clave.replace(/\./g, '-')); }
  function parteDe(pid) { return entrega.partes.filter(function (p) { return p.id === pid; })[0]; }
  function alPortapapeles(texto) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(texto);
    return new Promise(function (ok, falla) {
      var t = h('textarea', { readonly: true, class: 'fuera' });
      t.value = texto; document.body.appendChild(t); t.select();
      try { if (document.execCommand('copy')) ok(); else falla(new Error('copy')); } catch (e) { falla(e); }
      t.remove();
    });
  }
  function decir(el, texto, esError) {
    el.textContent = ''; el.classList.toggle('alerta', !!esError);
    setTimeout(function () { el.textContent = texto; }, 60);
  }

  /* ---------- Lo que ya armó formulario.js ---------- */
  var encabezado = main.querySelector('.encabezado');
  var ayudaEjemplo = main.querySelector('.ayuda-ejemplo');
  var kit = main.querySelector('#kit');
  var planillaGuiada = main.querySelector('.planilla-guiada');
  var enBlanco = main.querySelector('.en-blanco');
  var cierre = main.querySelector('.cierre');
  var donde = main.querySelector('.donde');
  var otras = main.querySelector('.otras');
  var pasoAPaso = main.querySelector('.paso-a-paso');
  var persona = form.querySelector('.persona');
  var bloques = {};
  var sinSeccion = entrega.partes.filter(function (p) { return p.tipo !== 'seccion'; });
  Array.prototype.forEach.call(form.querySelectorAll('.parte'), function (b, k) { if (sinSeccion[k]) bloques[sinSeccion[k].id] = b; });
  // En qué página va cada parte (solo la presentación tiene secciones)
  var seccionDe = {}, seccionActual = null;
  entrega.partes.forEach(function (p) { if (p.tipo === 'seccion') seccionActual = p.titulo; else seccionDe[p.id] = seccionActual; });

  /* ---------- Los pasos: 0 = antes de empezar; luego los de la ruta; al final, descargar y subir ---------- */
  var AYUDA_PIDE = { haz: ['Lee qué pide la actividad: son los pasos del aula, en corto.', 'Mira qué archivo subes, en qué formato y dónde.',
    'Lee la rúbrica: el nivel «logrado» de cada criterio es lo que revisa el facilitador.', 'Repasa los tips y los errores que más bajan la nota.'],
    ojo: 'Puedes volver a este paso cuando quieras: está en la barra de arriba como «Qué pide».' };
  var pasos = [{ t: 'Tus datos y tu caso', corto: 'Inicio', inicio: true, ayuda: AYUDA_INICIO }]
    .concat(entrega.pide ? [{ t: 'Lo que pide la actividad', corto: 'Qué pide', pide: true, ayuda: AYUDA_PIDE }] : [])
    .concat(ruta.pasos.map(function (p) { return Object.assign({ corto: p.t }, p); }))
    .concat([Object.assign({ t: 'Descarga y sube', corto: 'Descarga', final: true, ayuda: AYUDA_FINAL }, ruta.final || {})]);
  var total = pasos.length;
  var actual = 0, arrancado = false;

  // Las tablas con encabezado y más de dos filas se llenan ficha por ficha; las demás, como formulario
  function tipoDeBloque(b) {
    var tabla = b.querySelector('table.tabla');
    if (!tabla) return b.classList.contains('parte-planilla') ? 'planilla' : 'texto';
    var conRotulo = !!tabla.querySelector('.rotulo-fila');
    var filas = tabla.tBodies[0].rows.length;
    return (!tabla.classList.contains('sin-encabezado') && !conRotulo && filas > 2) ? 'fichas' : 'formulario';
  }

  /* ---------- Estructura ---------- */
  var reloj = h('button', { type: 'button', class: 'g-reloj', 'aria-live': 'off', title: 'Cuenta regresiva de la entrega' });
  var progreso = h('ol', { class: 'g-progreso', 'aria-label': 'Pasos de la entrega' });
  var vista = h('button', { type: 'button', class: 'g-vista', text: 'Ver todo en una página' });
  var barra = h('div', { class: 'g-barra' }, [progreso, h('div', { class: 'g-herr' }, [reloj, vista])]);

  var contador = h('p', { class: 'g-contador' });
  var titulo = h('h2', { class: 'g-titulo', tabindex: '-1' });
  var seccion = h('p', { class: 'g-seccion' });
  var que = h('p', { class: 'g-que' });
  var extra = h('div', { class: 'g-extra' });
  var anterior = h('button', { type: 'button', class: 'btn sec g-ant', text: '← Anterior' });
  var siguiente = h('button', { type: 'button', class: 'btn g-sig', text: 'Siguiente →' });
  var puntos = h('div', { class: 'g-puntos', 'aria-hidden': 'true' });
  var ayudaPaso = h('button', { type: 'button', class: 'g-ayuda-paso', 'aria-haspopup': 'dialog' },
    [h('span', { 'aria-hidden': 'true', text: '?' }), '¿Dudas con este paso?']);
  var panel = h('aside', { class: 'g-panel', 'aria-labelledby': 'g-titulo' }, [
    contador, titulo, seccion, que, extra,
    h('div', { class: 'g-nav' }, [ayudaPaso, anterior, siguiente])
  ]);
  titulo.id = 'g-titulo';

  var inicio = h('div', { class: 'g-inicio', 'data-paso': '0' });
  var finalB = h('div', { class: 'g-final', 'data-paso': String(total - 1) });
  var escenario = h('section', { class: 'g-escenario', 'aria-label': 'Tu trabajo' });
  var espacio = h('div', { class: 'g-espacio' }, [panel, escenario]);

  encabezado.insertAdjacentElement('afterend', barra);
  barra.insertAdjacentElement('afterend', espacio);
  /* Pedido del 09-12-2026: lo que pide la actividad, cómo se entrega y cómo se evalúa, explícito y con tips */
  var RCV = (window.RECORRIDOS_HTML || {})[id], RCD = (window.RECORRIDOS || {})[id];
  var vistoPide = false;
  if (entrega.pide) {
    var pi = entrega.pide;
    var nPide = pasos.map(function (q) { return !!q.pide; }).indexOf(true);
    var bloquePide = h('section', { class: 'g-pide', 'data-paso': String(nPide), 'aria-label': 'Lo que pide la actividad' }, [
      h('p', { class: 'g-pide-para' }, [h('b', { text: 'Para qué: ' }), pi.para]),
      RCV ? h('div', { class: 'g-enun' }, [h('p', { class: 'g-enun-et', text: 'El enunciado del aula' }),
        h('p', {}, [RCD.enunciado + ' ', h('b', { text: 'Formato: ' }), RCD.formato])]) : null,
      RCV ? h('div', { class: 'g-rc' }, [h('h3', { text: 'Tu recorrido: qué haces aquí y qué en otra herramienta' }),
        h('p', { class: 'rc-leyenda', html: '<span style="--c:var(--fu)">En la plantilla</span><span style="--c:var(--ce)">En otra herramienta</span><span style="--c:#fff">En el aula</span>' }),
        h('div', { html: RCV.recorrido })]) : null,
      RCV ? h('div', { class: 'g-rc', html: RCV.subes }) : null,
      RCV && RCV.herramientas ? h('div', { class: 'g-rc' }, [h('h3', { text: 'Herramientas: enlace y minitutorial' }),
        h('p', { class: 'g-rc-nota', text: 'Toca «Cómo se usa» para ver los pasos; «Abrir» la abre en otra pestaña.' }),
        h('div', { html: RCV.herramientas })]) : null,
      h('div', { class: 'g-pide-col' }, [
        h('div', { class: 'g-pide-caja' }, [h('h3', { text: 'Lo que vas a hacer' }),
          h('ol', { class: 'g-pide-pasos' }, pi.haces.map(function (x) { return h('li', { text: x }); }))]),
        h('div', { class: 'g-pide-caja g-pide-ent' }, [h('h3', { text: 'Cómo se entrega' }),
          h('dl', {}, [].concat.apply([], pi.entregas.map(function (e) { return [h('dt', { text: e[0] }), h('dd', { text: e[1] })]; })))])
      ]),
      h('div', { class: 'g-pide-caja' }, [h('h3', { text: 'Cómo se evalúa' }),
        h('table', { class: 'g-pide-rub' }, [
          h('thead', {}, [h('tr', {}, [h('th', { text: 'Criterio' }), h('th', { text: 'Peso' }), h('th', { text: 'Para lograrlo (100 %)' })])]),
          h('tbody', {}, pi.rubrica.map(function (r) {
            return h('tr', {}, [h('td', { text: r.criterio }), h('td', { class: 'g-pide-peso', text: r.peso + ' %' }), h('td', { text: r.logrado })]);
          }))
        ]),
        h('p', { class: 'g-pide-nota', text: pi.aprueba })]),
      h('div', { class: 'g-pide-col' }, [
        h('div', { class: 'g-pide-caja g-pide-tips' }, [h('h3', { text: 'Tips' }),
          h('ul', {}, pi.tips.map(function (x) { return h('li', { text: x }); }))]),
        h('div', { class: 'g-pide-caja g-pide-err' }, [h('h3', { text: 'Errores que bajan la nota' }),
          h('ul', {}, pi.errores.map(function (x) { return h('li', { text: x }); }))])
      ])
    ]);
    escenario.appendChild(bloquePide);
  }
  escenario.appendChild(form);
  escenario.appendChild(inicio);
  escenario.appendChild(finalB);
  if (ayudaEjemplo) inicio.appendChild(ayudaEjemplo);
  if (kit) inicio.appendChild(kit);
  if (persona) { persona.setAttribute('data-paso', '0'); }
  [cierre, donde, otras].forEach(function (s) { if (s) finalB.appendChild(s); });

  // Cada bloque al paso que lo usa
  pasos.forEach(function (p, n) {
    (p.partes || []).forEach(function (pid) {
      var b = bloques[pid];
      if (!b) return;
      b.setAttribute('data-paso', String(n));
      b.setAttribute('data-ui', tipoDeBloque(b));
    });
    if (p.planilla && planillaGuiada) {
      var primero = bloques[p.partes[0]];
      planillaGuiada.setAttribute('data-paso', String(n));
      primero.parentNode.insertBefore(planillaGuiada, primero);
    }
    if (p.partes && p.partes.length === 1 && bloques[p.partes[0]] && tipoDeBloque(bloques[p.partes[0]]) === 'texto') {
      bloques[p.partes[0]].classList.add('g-grande');
    }
  });
  Array.prototype.forEach.call(form.querySelectorAll('.seccion'), function (s) { s.setAttribute('data-paso', '-1'); });

  /* ---------- Fichas: una fila a la vez ---------- */
  var fichas = {};   // pid -> { filas, actual, pestañas }
  Object.keys(bloques).forEach(function (pid) {
    var b = bloques[pid];
    if (b.getAttribute('data-ui') !== 'fichas') return;
    var filas = Array.prototype.slice.call(b.querySelector('table.tabla').tBodies[0].rows);
    var pes = h('div', { class: 'g-fichas-pes', role: 'tablist', 'aria-label': 'Fichas' });
    var f = { filas: filas, actual: 0, pes: pes, botones: [] };
    var parte = parteDe(pid);
    filas.forEach(function (tr, k) {
      var nombre = (parte.filas[k] && (parte.filas[k].nombre || parte.filas[k].titulo)) || ('Ficha ' + (k + 1));
      var bt = h('button', { type: 'button', role: 'tab', class: 'g-ficha-bt', onclick: function () { verFicha(pid, k, true); } },
        [h('span', { class: 'g-ficha-n', text: String(k + 1) }), h('span', { class: 'g-ficha-t', text: nombre })]);
      f.botones.push(bt);
      pes.appendChild(bt);
      if (tr.querySelector('.opcional')) bt.classList.add('opcional');
    });
    b.querySelector('.tabla-marco').insertAdjacentElement('beforebegin', pes);
    fichas[pid] = f;
  });
  function verFicha(pid, k, enfocar) {
    var f = fichas[pid];
    f.actual = k;
    f.filas.forEach(function (tr, i) { tr.classList.toggle('g-activa', i === k); });
    f.botones.forEach(function (b, i) { b.setAttribute('aria-selected', String(i === k)); });
    if (enfocar) { var c = f.filas[k].querySelector('textarea, select, input'); if (c) c.focus(); }
    if (arrancado) window.dispatchEvent(new Event('resize'));   // los recuadros de la ficha se miden de nuevo
    pintarNav();
  }
  Object.keys(fichas).forEach(function (pid) { verFicha(pid, 0, false); });

  /* ---------- ¿Qué tan lleno está cada paso? ---------- */
  function camposDe(n) {
    var cont = n === 0 ? [persona] : (pasos[n].partes || []).map(function (pid) { return bloques[pid]; });
    var lista = [];
    cont.forEach(function (c) {
      if (!c) return;
      Array.prototype.forEach.call(c.querySelectorAll('[data-clave]'), function (el) {
        var tr = el.closest('tr');
        lista.push({ el: el, opcional: !!(tr && tr.querySelector('.opcional')) });
      });
    });
    return lista;
  }
  function estado(n) {
    if (pasos[n].final) return null;
    if (pasos[n].pide) return vistoPide ? 'listo' : 'vacio';
    var cs = camposDe(n);
    var oblig = cs.filter(function (c) { return !c.opcional; });
    var llenos = oblig.filter(function (c) { return c.el.value.trim(); }).length;
    var alguno = cs.some(function (c) { return c.el.value.trim(); });
    if (pasos[n].planilla) return alguno ? 'listo' : 'vacio';
    return oblig.length && llenos === oblig.length ? 'listo' : (alguno ? 'empezado' : 'vacio');
  }
  function estadoFila(tr) {
    var cs = Array.prototype.slice.call(tr.querySelectorAll('[data-clave]'));
    var llenos = cs.filter(function (el) { return el.value.trim(); }).length;
    return llenos === cs.length ? 'listo' : (llenos ? 'empezado' : 'vacio');
  }

  /* ---------- Barra de progreso ---------- */
  var chips = pasos.map(function (p, n) {
    var b = h('button', { type: 'button', class: 'g-chip', onclick: function () { ir(n); } }, [
      h('span', { class: 'g-chip-n', text: p.inicio ? '·' : (p.final ? '↓' : String(n)) }),
      h('span', { class: 'g-chip-t', text: p.corto })
    ]);
    progreso.appendChild(h('li', {}, [b]));
    return b;
  });
  pasos.forEach(function () { puntos.appendChild(h('span')); });

  function pintarEstados() {
    chips.forEach(function (b, n) {
      var e = estado(n);
      b.classList.toggle('listo', e === 'listo');
      b.classList.toggle('empezado', e === 'empezado');
      b.setAttribute('aria-label', 'Paso ' + n + ': ' + pasos[n].t + (e === 'listo' ? ' (listo)' : e === 'empezado' ? ' (empezado)' : ''));
    });
    Object.keys(fichas).forEach(function (pid) {
      fichas[pid].botones.forEach(function (b, i) {
        var e = estadoFila(fichas[pid].filas[i]);
        b.classList.toggle('listo', e === 'listo');
        b.classList.toggle('empezado', e === 'empezado');
      });
    });
    if (pasos[actual].final) pintarExtra(actual);
  }

  /* ---------- Panel: qué haces y el prompt de ese paso ---------- */
  function tarjetaPrompt(pa) {
    var hta = HERRAMIENTAS[pa.abrir || 'gemini'];
    var aviso = h('p', { class: 'g-aviso', role: 'status', 'aria-live': 'polite' });
    var boton = h('button', { type: 'button', class: 'btn g-copiar', text: 'Copiar y abrir ' + hta.nombre });
    boton.addEventListener('click', function () {
      var hecho = alPortapapeles(pa.prompt);
      window.open(hta.url, '_blank', 'noopener');
      hecho.then(function () { decir(aviso, 'Copiado. Pégalo en ' + hta.nombre + ' (Ctrl + V) y cambia lo que está entre [corchetes].'); },
        function () { decir(aviso, 'No se pudo copiar: selecciona el texto y cópialo con Ctrl + C.', true); });
    });
    var texto = h('pre', { class: 'g-prompt-txt', tabindex: '0' });
    texto.innerHTML = pa.prompt.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\[([^\]]+)\]/g, '<mark>[$1]</mark>');
    return h('div', { class: 'g-prompt' }, [h('p', { class: 'g-et', text: 'Prompt para ' + hta.nombre }), texto, boton, aviso]);
  }
  function valorDe(pid) {
    var p = parteDe(pid);
    if (!p) return '';
    if (p.tipo === 'caja') { var c = campo(pid); return c ? c.value.trim() : ''; }
    if (!p.filas || !p.columnas) return '';
    var lineas = [];
    p.filas.forEach(function (fila, i) {
      var vals = [];
      p.columnas.forEach(function (col, j) { if (!col.rotulo) { var c = campo(pid + '.' + i + '.' + j); if (c && c.value.trim()) vals.push(c.value.trim()); } });
      if (vals.length) lineas.push((fila.rotulo || fila.nombre || (i + 1)) + ': ' + vals.join(' · '));
    });
    return lineas.join('\n');
  }
  function pintarExtra(n) {
    var p = pasos[n];
    extra.textContent = '';
    if (p.inicio) {
      if (entrega.bajada) extra.appendChild(h('p', { class: 'g-bajada', text: entrega.bajada }));
      // La ruta completa, de un vistazo: cada paso es un botón
      extra.appendChild(h('ol', { class: 'g-ruta', 'aria-label': 'Tu ruta' }, pasos.map(function (q, k) {
        if (q.inicio) return null;
        return h('li', {}, [h('button', { type: 'button', class: 'g-ruta-bt', onclick: function () { ir(k); } }, [
          h('span', { class: 'g-ruta-n', text: q.final ? '↓' : String(k) }), h('span', { text: q.t })])]);
      })));
      extra.appendChild(h('ul', { class: 'g-lista' }, [
        h('li', {}, ['Unos ', h('b', { text: MINUTOS + ' minutos' }), '. Se guarda solo en este navegador; nada se envía.']),
        h('li', { class: 'g-teclas', text: 'Puedes pasar de paso con las flechas ← → cuando no estás escribiendo.' })
      ]));
      return;
    }
    if (p.pide) {
      extra.appendChild(h('ul', { class: 'g-lista' }, [
        h('li', {}, [h('b', { text: 'Subes: ' }), entrega.subir]),
        h('li', {}, [h('b', { text: 'Ojo: ' }), 'con datos reales la entrega queda en 0 puntos.'])
      ]));
      return;
    }
    if (p.final) {
      var faltan = pasos.filter(function (q, k) { return !q.inicio && !q.final && estado(k) !== 'listo'; });
      extra.appendChild(h('ul', { class: 'g-check' }, pasos.map(function (q, k) {
        if (q.final) return null;
        var e = estado(k);
        return h('li', { class: e }, [h('button', { type: 'button', class: 'g-link', text: q.t, onclick: function () { ir(k); } }),
          h('span', { text: e === 'listo' ? ' · listo' : e === 'empezado' ? ' · a medias' : ' · vacío' })]);
      })));
      extra.appendChild(h('p', { class: 'g-nota', text: faltan.length ? 'Toca un paso para volver a él. Si se acaba el tiempo, descarga y sube lo que tengas: tienes un reenvío.'
        : 'Todo listo: descarga tu archivo y súbelo en el aula.' }));
      if (RCV) extra.appendChild(h('div', { class: 'g-rc g-rc-final', html: RCV.subes }));
      extra.appendChild(h('div', { class: 'g-tut' }, [
        h('p', { class: 'g-tut-t' }, [h('b', { text: 'Mira dónde se sube ' }), '(con voz y subtítulos)']),
        h('video', { class: 'g-tut-v', src: '../video/tutorial-' + id + '.mp4', poster: '../video/tutorial-' + id + '.jpg', controls: '', preload: 'none', playsinline: '' }),
        h('p', { class: 'g-tut-pie' }, [h('img', { src: '../img/empo-saludo.webp', alt: '', width: '34', height: '34' }),
          h('span', {}, ['¿Primera vez? Mira el ', h('a', { href: 'index.html#tutorial', text: 'minitutorial completo' }), '.'])])
      ]));
      if (enBlanco) extra.appendChild(enBlanco);
      return;
    }
    if (p.listo) extra.appendChild(h('p', { class: 'g-listo' }, [h('b', { text: 'Listo cuando: ' }), p.listo]));
    if (p.ver) {
      var v = valorDe(p.ver);
      if (v) extra.appendChild(h('div', { class: 'g-ver' }, [h('p', { class: 'g-et', text: 'A la vista: ' + parteDe(p.ver).titulo.toLowerCase() }),
        h('p', { class: 'g-ver-txt', text: v })]));
    }
    if (p.partirDe) {
      var aviso = h('p', { class: 'g-aviso', role: 'status', 'aria-live': 'polite' });
      extra.appendChild(h('div', { class: 'g-partir' }, [h('button', { type: 'button', class: 'btn sec', text: 'Partir de la ' + parteDe(p.partirDe).titulo.replace('Plantilla · ', ''),
        onclick: function () {
          var de = campo(p.partirDe), a = campo(p.partes[0]);
          if (!de || !de.value.trim()) { decir(aviso, 'Primero escribe la ' + parteDe(p.partirDe).titulo.toLowerCase() + '.', true); return; }
          if (a.value.trim() && !window.confirm('Esto reemplaza lo que ya escribiste aquí. ¿Seguir?')) return;
          a.value = de.value;
          a.dispatchEvent(new Event('input', { bubbles: true }));
          a.focus();
          decir(aviso, 'Listo: ahora cambia una sola cosa.');
        } }), aviso]));
    }
    var conPrompt = (p.aula || []).map(function (k) { return (AY.pasos || [])[k]; }).filter(function (pa) { return pa && pa.prompt; });
    if (conPrompt.length) {
      // Las tres jugadas de un paso con IA, en una fila
      var hta0 = HERRAMIENTAS[conPrompt[0].abrir || 'gemini'].nombre;
      extra.appendChild(h('ol', { class: 'g-como', 'aria-label': 'Cómo se hace' }, [
        h('li', { title: 'Copia el prompt y abre ' + hta0 }, [h('b', { text: 'Copia' })]),
        h('li', { title: 'En ' + hta0 + ', cambia lo que está entre [corchetes] por tu caso' }, [h('b', { text: 'Cambia [ ]' })]),
        h('li', { title: 'Pega aquí el resultado y revísalo' }, [h('b', { text: 'Pega y revisa' })])
      ]));
    }
    if (conPrompt.length === 1) extra.appendChild(tarjetaPrompt(conPrompt[0]));
    else if (conPrompt.length > 1) {
      // Dos prompts en un paso: uno a la vez, en orden, para que el panel quepa sin bajar
      var tarjetas = conPrompt.map(tarjetaPrompt);
      var distintas = conPrompt.some(function (pa) { return (pa.abrir || 'gemini') !== (conPrompt[0].abrir || 'gemini'); });
      var pes = h('div', { class: 'g-pes', role: 'tablist', 'aria-label': 'Prompts de este paso' });
      var verPrompt = function (i) {
        tarjetas.forEach(function (t, k) { t.hidden = k !== i; });
        Array.prototype.forEach.call(pes.children, function (b, k) { b.setAttribute('aria-selected', String(k === i)); });
      };
      conPrompt.forEach(function (pa, i) {
        var nombre = (i + 1) + '.º prompt' + (distintas ? ' · ' + HERRAMIENTAS[pa.abrir || 'gemini'].nombre : (i ? ' · ajuste' : ''));
        pes.appendChild(h('button', { type: 'button', role: 'tab', class: 'g-pes-bt', text: nombre, onclick: function () { verPrompt(i); } }));
      });
      extra.appendChild(pes);
      tarjetas.forEach(function (t) { extra.appendChild(t); });
      verPrompt(0);
    }
  }

  /* ---------- Ayuda del paso: una ventana con qué hacer, un ejemplo ficticio y el error común ---------- */
  var dialogo = h('dialog', { class: 'g-dialogo', 'aria-labelledby': 'g-dialogo-t' });
  document.body.appendChild(dialogo);
  function ejemploDe(p) {
    var EJ = AY.ejemplo || {};
    var trozos = [];
    (p.partes || []).forEach(function (pid) {
      if (EJ[pid]) { trozos.push(EJ[pid]); return; }
      // En una tabla, la primera fila del ejemplo
      var fila = Object.keys(EJ).filter(function (k) { return k.indexOf(pid + '.0.') === 0; }).map(function (k) { return EJ[k]; });
      if (fila.length) trozos.push(fila.join(' · '));
    });
    var t = trozos.join('\n\n').replace(/\n{3,}/g, '\n\n');
    return t.length > 420 ? t.slice(0, 400).replace(/\s+\S*$/, '') + '…' : t;
  }
  function abrirAyuda() {
    var p = pasos[actual], a = p.ayuda;
    if (!a) return;
    dialogo.textContent = '';
    var ej = (p.inicio || p.final) ? '' : ejemploDe(p);
    var cerrarBt = h('button', { type: 'button', class: 'btn g-dialogo-ok', text: 'Entendido', onclick: function () { dialogo.close(); } });
    dialogo.appendChild(h('div', { class: 'g-dialogo-c' }, [
      h('div', { class: 'g-dialogo-arriba' }, [
        h('p', { class: 'g-et', text: p.inicio ? 'Antes de empezar' : p.final ? 'Último paso' : 'Paso ' + actual + ' de ' + (total - 2) }),
        h('button', { type: 'button', class: 'g-dialogo-x', 'aria-label': 'Cerrar', text: '×', onclick: function () { dialogo.close(); } })
      ]),
      h('h2', { class: 'g-dialogo-t', id: 'g-dialogo-t', text: p.t }),
      h('ol', { class: 'g-dialogo-haz' }, a.haz.map(function (t) { return h('li', { text: t }); })),
      ej ? h('div', { class: 'g-dialogo-ej' }, [h('p', { class: 'g-et', text: 'Ejemplo ficticio' + (AY.quien ? ' · ' + AY.quien.split(',')[0] : '') }),
        h('p', { class: 'g-dialogo-ej-t', text: ej })]) : null,
      a.ojo ? h('p', { class: 'g-dialogo-ojo' }, [h('b', { text: 'Ojo: ' }), a.ojo]) : null,
      cerrarBt
    ]));
    dialogo.showModal();
    cerrarBt.focus();
  }
  ayudaPaso.addEventListener('click', abrirAyuda);
  dialogo.addEventListener('click', function (e) { if (e.target === dialogo) dialogo.close(); });   // tocar fuera cierra

  /* ---------- Ir a un paso ---------- */
  function fichaDelPaso(n) {
    var pid = (pasos[n].partes || []).filter(function (x) { return fichas[x]; })[0];
    return pid ? fichas[pid] : null;
  }
  function pintarNav() {
    var f = fichaDelPaso(actual);
    anterior.disabled = actual === 0 && !(f && f.actual > 0);
    if (f && f.actual < f.filas.length - 1) siguiente.textContent = 'Siguiente ficha →';
    else siguiente.textContent = actual === total - 2 ? 'Descargar →' : 'Siguiente →';
    siguiente.hidden = actual === total - 1;
  }
  function ir(n, desdeAtras) {
    actual = Math.max(0, Math.min(total - 1, n));
    var p = pasos[actual];
    if (p.pide && !vistoPide) { vistoPide = true; setTimeout(pintarEstados, 0); }
    Array.prototype.forEach.call(document.querySelectorAll('[data-paso]'), function (el) {
      el.classList.toggle('g-activo', el.getAttribute('data-paso') === String(actual));
    });
    chips.forEach(function (b, k) { b.classList.toggle('actual', k === actual); if (k === actual) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); });
    Array.prototype.forEach.call(puntos.children, function (s, k) { s.className = k === actual ? 'actual' : ''; });
    contador.textContent = p.inicio ? 'Antes de empezar' : p.final ? 'Último paso' : 'Paso ' + actual + ' de ' + (total - 2);
    titulo.textContent = p.t;
    var sec = (p.partes || []).map(function (pid) { return seccionDe[pid]; }).filter(Boolean)[0];
    seccion.textContent = sec ? 'Va en: ' + sec.toLowerCase() : '';
    seccion.hidden = !sec;
    que.textContent = p.inicio ? 'Escribe tu nombre y tu cargo: van en el archivo. Si no tienes un caso a mano, abre los datos de prueba.'
      : p.final ? (p.que || 'Revisa lo que falta, descarga tu archivo y súbelo en el aula.')
      : p.pide ? 'Léelo antes de empezar: es lo que revisa el facilitador. A la derecha tienes los pasos, el formato, la rúbrica y los tips.' : p.que;
    pintarExtra(actual);
    ayudaPaso.hidden = !p.ayuda;
    var f = fichaDelPaso(actual);
    if (f && desdeAtras) verFicha(Object.keys(fichas).filter(function (k) { return fichas[k] === f; })[0], f.filas.length - 1, false);
    pintarNav();
    escenario.scrollTop = 0;
    // En el celular todo va en una columna: al cambiar de paso, se vuelve al comienzo del panel
    if (window.innerWidth <= 900 && arrancado) {
      var y = barra.getBoundingClientRect().top + window.scrollY - 8;
      if (window.scrollY > y) window.scrollTo(0, y);
    }
    // Los recuadros que estaban ocultos se miden de nuevo
    window.dispatchEvent(new Event('resize'));
    try { sessionStorage.setItem('plantillas-paso-' + id, String(actual)); } catch (e) { /* sin almacenamiento */ }
  }
  function avanzar() {
    var f = fichaDelPaso(actual);
    if (f && f.actual < f.filas.length - 1) {
      verFicha(Object.keys(fichas).filter(function (k) { return fichas[k] === f; })[0], f.actual + 1, true);
      return;
    }
    ir(actual + 1);
    titulo.focus({ preventScroll: true });
  }
  function retroceder() {
    var f = fichaDelPaso(actual);
    if (f && f.actual > 0) {
      verFicha(Object.keys(fichas).filter(function (k) { return fichas[k] === f; })[0], f.actual - 1, true);
      return;
    }
    ir(actual - 1, true);
    titulo.focus({ preventScroll: true });
  }
  siguiente.addEventListener('click', avanzar);
  anterior.addEventListener('click', retroceder);
  document.addEventListener('keydown', function (e) {
    if (!document.body.classList.contains('guiado') || dialogo.open) return;
    var t = e.target.tagName;
    if (t === 'TEXTAREA' || t === 'INPUT' || t === 'SELECT' || e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); avanzar(); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); retroceder(); }
  });
  form.addEventListener('input', function () { clearTimeout(form._g); form._g = setTimeout(pintarEstados, 250); });
  form.addEventListener('change', pintarEstados);
  // Cargar el ejemplo, vaciar o traer de otra entrega cambian los campos sin escribir
  if (ayudaEjemplo) ayudaEjemplo.addEventListener('click', function () { setTimeout(pintarEstados, 120); });

  /* ---------- Cuenta regresiva (opcional) ---------- */
  var fin = 0, tic = 0;
  function mmss(s) { return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }
  function pintarReloj() {
    if (!fin) { reloj.textContent = '⏱ ' + MINUTOS + ' min · empezar'; reloj.className = 'g-reloj'; return; }
    var s = Math.max(0, Math.round((fin - Date.now()) / 1000));
    reloj.textContent = s ? '⏱ ' + mmss(s) : '⏱ ¡Tiempo! Descarga lo que tengas';
    reloj.className = 'g-reloj corriendo' + (s <= 120 ? ' poco' : '') + (s === 0 ? ' fin' : '');
    if (!s) clearInterval(tic);
  }
  reloj.addEventListener('click', function () {
    if (fin) { fin = 0; clearInterval(tic); }
    else { fin = Date.now() + MINUTOS * 60000; tic = setInterval(pintarReloj, 1000); }
    pintarReloj();
  });
  pintarReloj();

  /* ---------- El espacio de trabajo ocupa lo que queda de la pantalla ---------- */
  function medir() {
    if (!document.body.classList.contains('guiado') || window.innerWidth <= 900) { espacio.style.removeProperty('--g-alto'); return; }
    var arriba = espacio.getBoundingClientRect().top + window.scrollY;
    espacio.style.setProperty('--g-alto', Math.max(400, window.innerHeight - arriba - 18) + 'px');
  }
  window.addEventListener('resize', function () { clearTimeout(medir._t); medir._t = setTimeout(medir, 120); });

  /* ---------- Guiado o todo en una página ---------- */
  function modo(guiado) {
    document.body.classList.toggle('guiado', guiado);
    // En la página completa, el ejemplo y el paso a paso van antes del formulario, como antes
    if (guiado) escenario.insertBefore(inicio, finalB);
    else { escenario.insertBefore(inicio, form); if (pasoAPaso) escenario.insertBefore(pasoAPaso, form); }
    medir();
    vista.textContent = guiado ? 'Ver todo en una página' : 'Volver al paso a paso';
    try { localStorage.setItem('plantillas-vista', guiado ? 'guiado' : 'todo'); } catch (e) { /* sin almacenamiento */ }
    window.dispatchEvent(new Event('resize'));
  }
  vista.addEventListener('click', function () { modo(!document.body.classList.contains('guiado')); if (document.body.classList.contains('guiado')) ir(actual); });

  var pref = null, guardadoPaso = 0;
  try { pref = localStorage.getItem('plantillas-vista'); guardadoPaso = parseInt(sessionStorage.getItem('plantillas-paso-' + id), 10) || 0; } catch (e) { /* sin almacenamiento */ }
  document.body.setAttribute('data-tipo', ruta.tipo);
  modo(pref !== 'todo');
  ir(guardadoPaso);
  arrancado = true;
  pintarEstados();

  // Para el recorrido de bienvenida (recorrido.js)
  window.GUIA = {
    id: id, entrega: entrega, pasos: pasos, ruta: ruta, minutos: MINUTOS, fichas: fichas,
    ir: function (n) { if (!document.body.classList.contains('guiado')) modo(true); ir(n); },
    actual: function () { return actual; },
    conPrompt: function () {   // el primer paso que trae un prompt
      for (var n = 1; n < total - 1; n++) {
        if ((pasos[n].aula || []).some(function (k) { return ((AY.pasos || [])[k] || {}).prompt; })) return n;
      }
      return -1;
    },
    conFichas: function () {
      for (var n = 1; n < total - 1; n++) { if ((pasos[n].partes || []).some(function (x) { return fichas[x]; })) return n; }
      return -1;
    }
  };
  document.dispatchEvent(new Event('guia-lista'));
})();
