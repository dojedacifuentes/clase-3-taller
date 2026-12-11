/* =====================================================================
   El enunciado en simple (11-12-2026). Los evaluadores dijeron que quienes
   recién parten con la IA no entendían qué hacer al abrir la plantilla.
   1 · Al abrir, una pantalla completa dice en general qué haces, qué
       entregas y dónde, con un ejemplo y las palabras nuevas.
   2 · Al cerrarla queda una franja arriba con la tarea y la entrega, y
       botones para volver a leerla o ver los videos de EMPO.
   Los textos resumen lo que pide el aula (entregas.js): si cambia el
   enunciado del aula, hay que cambiarlos aquí también.
   ===================================================================== */
(function () {
  'use strict';

  /* frase: qué vas a hacer · aclara: lo que suele confundir · pasos: [dónde, qué] ('' = en esta plantilla)
     sube: [extensión, qué es, de dónde sale] · palabras: [término, en simple] */
  var E = {
    'm4-1': {
      n: 1, corto: 'Compara dos herramientas de IA y elige una para un afiche o un audio de tu trabajo.', entrega: '1 ficha (PDF o Word)',
      frase: 'Vas a comparar dos herramientas de IA y elegir una para crear un afiche o un audio de tu trabajo.',
      aclara: 'No tienes que crear el afiche ni el audio: solo elegir bien la herramienta.',
      ejemplo: 'Camila quiere un afiche para que reciclen el papel. Compara Canva y Designer, y elige Canva porque le permite usarlo en la empresa.',
      pasos: [['', 'Piensa en un afiche, una imagen o un audio que te serviría en el trabajo.'],
        ['En el sitio de cada herramienta', 'Busca dos herramientas gratis que lo hagan. Lee qué permite y qué prohíbe la que más te sirva.'],
        ['', 'Anota las diferencias y explica en dos líneas cuál eliges.']],
      sube: [['PDF', 'La ficha, de 1 página', 'La arma esta plantilla']],
      palabras: [['Licencia', 'lo que la herramienta te deja hacer con lo que creas.'], ['Términos', 'sus reglas de uso; están al pie de su página.']]
    },
    'm4-2': {
      n: 2, corto: 'Crea un afiche con IA para recordarle algo a tu equipo.', entrega: '1 afiche + 1 nota',
      frase: 'Vas a crear un afiche con IA para recordarle algo a tu equipo.',
      aclara: 'Junto al afiche va una nota de tres líneas que cuenta cómo lo hiciste.',
      ejemplo: 'Camila hace un afiche que dice «El papel va al contenedor azul» para el diario mural de su oficina.',
      pasos: [['', 'Escribe el mensaje en seis palabras o menos.'],
        ['En Gemini', 'Pide tres versiones de la imagen, cambiando un solo detalle cada vez.'],
        ['', 'Elige una y anota qué error o prejuicio corregiste.'],
        ['En Canva', 'Pon el mensaje como título grande y descarga el afiche.']],
      sube: [['PNG', 'El afiche', 'Lo descargas de Canva'], ['PDF', 'La nota de tres líneas', 'La arma esta plantilla']],
      palabras: [['Prompt', 'lo que le escribes a la IA para pedirle algo.'], ['Sesgo', 'un prejuicio en la imagen; por ejemplo, que solo limpie una mujer.']]
    },
    'm4-3': {
      n: 3, corto: 'Crea un audio corto con IA que dé un aviso de tu trabajo.', entrega: '1 audio + 1 nota',
      frase: 'Vas a crear un audio corto con IA: una voz que da un aviso de tu trabajo, con música de fondo.',
      aclara: 'Dura entre 20 y 40 segundos. No grabas tu voz: usas una que trae la herramienta.',
      ejemplo: 'Camila hace un audio que recuerda reciclar el papel, para abrir la reunión mensual de su equipo.',
      pasos: [['', 'Elige el aviso y escribe lo que dirá la voz.'],
        ['En ElevenLabs', 'Pega el texto, elige una voz y crea también la música.'],
        ['En CapCut', 'Junta la voz y la música en un solo audio, con la música más baja.'],
        ['', 'Escribe la nota: qué usaste y qué permisos tienes.']],
      sube: [['MP3', 'El audio, con voz y música juntas', 'Lo exportas de CapCut'], ['PDF', 'La nota de tres líneas', 'La arma esta plantilla']],
      palabras: [['Locución', 'la voz que lee el aviso.'], ['Voz prediseñada', 'una voz que ya trae la herramienta; no copia a nadie de tu trabajo.']]
    },
    'm4-4': {
      n: 4, corto: 'Arma un video de 60 segundos con IA para tu equipo.', entrega: '1 video + 1 ficha',
      frase: 'Vas a armar un video de 60 segundos con IA para contarle algo a tu equipo.',
      aclara: 'Bastan imágenes fijas con voz y música. Puedes usar las de las actividades 2 y 3.',
      ejemplo: 'Camila junta su afiche y su audio de reciclaje en un video para la pantalla de la sala de reuniones.',
      pasos: [['', 'Escribe el guion: qué se dice y qué se ve en cada parte.'],
        ['En Gemini y ElevenLabs', 'Crea las imágenes, la voz y la música que te falten.'],
        ['En CapCut o Canva', 'Junta todo en 60 segundos y expórtalo en MP4.'],
        ['', 'Completa la ficha: qué herramienta usaste para cada cosa y qué permite.']],
      sube: [['MP4', 'El video (o su enlace, si pesa mucho)', 'Lo exportas de CapCut o Canva'], ['PDF', 'La ficha, de media página', 'La arma esta plantilla']],
      palabras: [['Secuencia', 'cada parte corta del video.'], ['Ficha de uso ético', 'la lista de lo que usaste, con sus permisos.']]
    },
    'm5-1': {
      n: 5, corto: 'Decide cuál de tus tareas repetitivas conviene automatizar primero.', entrega: '1 matriz (PDF o Word)',
      frase: 'Vas a decidir cuál de tus tareas repetitivas conviene automatizar primero.',
      aclara: 'Todavía no automatizas nada: solo eliges. Todo se hace en esta plantilla.',
      ejemplo: 'Rosa compara tres tareas. Parte por enviar los recordatorios de hora: los hace cada día y el riesgo es bajo.',
      pasos: [['', 'Escribe tres tareas que haces una y otra vez.'],
        ['', 'Para cada una, responde seis preguntas de sí o no: cuánto ganas y qué arriesgas.'],
        ['', 'Con eso, ubica cada tarea en la matriz y explica en dos líneas cuál va primero.']],
      sube: [['PDF', 'La matriz con tus tres tareas, de 1 página', 'La arma esta plantilla']],
      palabras: [['Automatizar', 'que una herramienta haga la tarea sola.'], ['Matriz', 'una tabla que muestra cuánto ganas y cuánto arriesgas con cada tarea.']]
    },
    'm5-2': {
      n: 6, corto: 'Arma una tarea que se haga sola en 3 a 5 pasos, con ayuda de la IA.', entrega: '1 documento con 2 capturas',
      frase: 'Vas a armar una tarea de tu trabajo que se haga sola, en 3 a 5 pasos y con ayuda de la IA.',
      aclara: 'No hay que programar. Se prueba con datos inventados.',
      ejemplo: 'Rosa arma esto: cada tarde, Make lee las horas de mañana, la IA escribe un recordatorio y un correo lo envía.',
      pasos: [['', 'Elige una tarea y escribe sus pasos: qué recibe y qué entrega cada uno.'],
        ['En Make (o Gemini, en el celular)', 'Arma esos pasos, hazlos funcionar y toma dos capturas.'],
        ['En la misma herramienta', 'Prueba un caso difícil para que falle, y corrígelo.'],
        ['', 'Cuenta qué falló y cómo lo arreglaste. Descarga en Word y pega las capturas.']],
      sube: [['WORD', 'El documento con tus 2 capturas (también sirve en PDF)', 'Lo arma esta plantilla; tú pegas las capturas']],
      palabras: [['Flujo', 'pasos que se hacen solos, uno después del otro.'], ['Captura', 'una foto de tu pantalla.']]
    },
    'm5-3': {
      n: 7, corto: 'Decide dónde una persona revisa tu flujo y qué hacer si falla.', entrega: '1 documento (PDF o Word)',
      frase: 'Vas a decidir en qué momentos una persona revisa tu flujo, y qué hacer si algo falla.',
      aclara: 'Usa el flujo de la actividad 6. Si no te funcionó, usa el de Rosa. Todo se hace en esta plantilla.',
      ejemplo: 'En el flujo de Rosa, la IA podría inventar una hora. Por eso la secretaria aprueba los mensajes antes de enviarlos.',
      pasos: [['', 'Escribe qué puede salir mal en cada paso del flujo.'],
        ['', 'Donde el riesgo sea alto, anota dónde se revisa y quién es responsable.'],
        ['', 'Responde seis preguntas sobre qué harías si falla.'],
        ['', 'Cierra con dos líneas: qué errores evitan esas revisiones y si vale la pena el tiempo.']],
      sube: [['PDF', 'La tabla, el plan y las dos líneas, en 1 página', 'Lo arma esta plantilla']],
      palabras: [['Punto de control', 'el momento en que una persona revisa antes de seguir.'], ['Plan de contingencia', 'lo que haces si algo falla.']]
    }
  };

  var id = document.body.getAttribute('data-entrega');
  var d = E[id];
  var P = window.PLANTILLAS;
  var entrega = P && P.entregas.filter(function (e) { return e.id === id; })[0];
  var cab = document.querySelector('.encabezado');
  if (!d || !entrega || !cab || !window.HTMLDialogElement) return;

  function nodo(html) { var t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstChild; }
  var VISTO = 'enunciado-visto-' + id;

  /* ---------- 1 · La pantalla completa ---------- */
  var pasos = d.pasos.map(function (p, k) {   // el lugar se dice solo cuando cambia
    var igual = k && d.pasos[k - 1][0] === p[0];
    return '<li>' + (igual ? '' : '<span class="en-donde' + (p[0] ? ' otro' : '') + '">' + (p[0] || 'En esta plantilla') + '</span>') + p[1] + '</li>';
  }).join('');
  var sube = d.sube.map(function (s) {
    return '<li><span class="en-archivo">' + s[0] + '</span><span><b>' + s[1] + '</b>' + s[2] + '</span></li>';
  }).join('');
  var dlg = nodo('<dialog class="en" aria-labelledby="en-t"><div class="en-caja">' +
    '<header class="en-cab"><p class="en-k">Actividad ' + d.n + ' de 7 · ' + entrega.titulo + '</p>' +
      '<h2 id="en-t" tabindex="-1">' + d.frase + '</h2><p class="en-aclara">' + d.aclara + '</p></header>' +
    '<p class="en-ejemplo"><img src="../img/empo-1.webp" alt="" width="56" height="56"><span><b>Por ejemplo</b>' + d.ejemplo + '</span></p>' +
    '<div class="en-tres">' +
      '<section class="en-haces"><h3><i>1</i>Qué haces</h3><ol>' + pasos + '</ol></section>' +
      '<section><h3><i>2</i>Qué entregas</h3><ul class="en-sube">' + sube + '</ul>' +
        '<p class="en-ojo">Usa datos inventados: con nombres, RUT o montos reales, la nota es 0.</p></section>' +
      '<section><h3><i>3</i>Dónde lo subes</h3><ol class="en-ruta"><li>Entra al aula</li><li>Módulo ' + entrega.modulo + ', tema ' + entrega.tema + '</li>' +
        '<li>«Entrega y revisión docente»</li><li>«Agregar entrega»' + (d.sube.length > 1 ? ': los dos archivos juntos' : '') + '</li><li>«Guardar cambios»</li></ol></section>' +
    '</div>' +
    '<div class="en-video" hidden><video src="../video/tutorial-' + id + '.mp4" poster="../video/tutorial-' + id + '.jpg" controls preload="none" playsinline></video></div>' +
    '<div class="en-fin"><dl class="en-palabras">' + d.palabras.map(function (p) { return '<div><dt>' + p[0] + ':</dt><dd>' + p[1] + '</dd></div>'; }).join('') + '</dl>' +
    '<footer class="en-pie"><button type="button" class="en-ver">Prefiero verlo en video</button>' +
      '<button type="button" class="en-ok">Entendido, empezar</button></footer>' +
    '</div></div></dialog>');
  document.body.appendChild(dlg);
  var caja = dlg.querySelector('.en-video'), video = caja.querySelector('video'), ver = dlg.querySelector('.en-ver');

  function enVideo(si) {
    dlg.classList.toggle('con-video', si);
    caja.hidden = !si;
    ver.textContent = si ? 'Volver a la explicación' : 'Prefiero verlo en video';
    if (si) { var p = video.play(); if (p && p.catch) p.catch(function () { /* parte con el botón del video */ }); } else video.pause();
  }
  function abrir() {
    enVideo(false);
    if (!dlg.open) dlg.showModal();
    dlg.scrollTop = 0;
    dlg.querySelector('#en-t').focus({ preventScroll: true });
  }
  ver.addEventListener('click', function () { enVideo(caja.hidden); });
  dlg.querySelector('.en-ok').addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('close', function () {
    video.pause();
    try { sessionStorage.setItem(VISTO, '1'); } catch (e) { /* sin almacenamiento */ }
    franja.classList.add('llega');
  });

  /* ---------- 2 · La franja que queda a la vista ---------- */
  var franja = nodo('<aside class="en-franja" aria-label="Tu tarea en simple"><p><b>Tu tarea</b>' + d.corto + '</p>' +
    '<p class="en-f-sube"><b>Entregas</b>' + d.entrega + '</p>' +
    '<div><button type="button" class="en-f-ver">Ver explicación</button>' +
    '<button type="button" class="en-f-videos" aria-expanded="false">Videos</button></div></aside>');
  cab.parentNode.insertBefore(franja, cab.nextSibling);
  franja.querySelector('.en-f-ver').addEventListener('click', abrir);

  // Los videos de EMPO siguen arriba, pero se abren con su botón: antes empujaban el trabajo fuera de la pantalla
  var panel = null, bv = franja.querySelector('.en-f-videos');
  function videos(si) {
    if (!panel) return;
    panel.hidden = !si;
    bv.setAttribute('aria-expanded', si);
    bv.textContent = si ? 'Cerrar videos' : 'Videos';
    window.dispatchEvent(new Event('resize'));   // guia.js ajusta el alto del espacio de trabajo
    if (!si) Array.prototype.forEach.call(panel.querySelectorAll('video'), function (v) { v.pause(); });
  }
  function tomarPanel() {
    panel = document.querySelector('.empo-top');
    if (panel) videos(false); else bv.remove();
  }
  bv.addEventListener('click', function () { videos(panel.hidden); });
  setTimeout(tomarPanel, 0);   // empo.js lo arma justo antes, también en la vuelta siguiente
  window.ENUNCIADO = { abrir: abrir, videos: videos };

  var visto = null;
  try { visto = sessionStorage.getItem(VISTO); } catch (e) { /* sin almacenamiento */ }
  if (!visto) abrir();
})();
