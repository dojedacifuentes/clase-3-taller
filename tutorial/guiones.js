/* Guiones de los videos tutoriales del taller 3 (v2, 09-12-2026). Coordenadas en píxeles de la captura (1536 × 639).
   cam: [segundo, x, y, zoom] · cursor: [segundo, x, y] · marcos: [desde, hasta, x, y, ancho, alto, etiqueta]
   pose: EMPO presentando a la izquierda (empo-1 presenta, empo-3 piensa, empo-4 aprueba); sin pose, EMPO habla en la esquina.
   El enunciado, el recorrido y lo que se sube salen de plantillas/recorridos.js. */
(function () {
  var AULA = 'formacion.empoderatech.com/course/view.php?id=2';
  var EDITAR = 'formacion.empoderatech.com/mod/assign/view.php?id=333&action=editsubmission';
  var R = window.RECORRIDOS || {}, RH = window.RECORRIDOS_HTML || {};
  var palabras = function (t) { return t.split(' ').map(function (w) { return '<span>' + w + ' </span>'; }).join(''); };
  var G = {};

  G.base = { escenas: [
    { d: 4, logo: true, pose: 'empo-1.webp', globo: 'Hola, soy <b>EMPO</b>. Te muestro cómo se sube una entrega, paso a paso.',
      html: '<p class="k">Minitutorial · Taller 3</p><h1>Cómo subir tu entrega al aula</h1><p>Cinco pasos. Sirve para las siete actividades.</p>' },
    { d: 5, img: '01-ingreso.jpg', alto: 695, url: 'formacion.empoderatech.com/login', paso: '1',
      texto: 'Entra a <b>formacion.empoderatech.com</b><small>Con tu usuario y tu contraseña del curso.</small>',
      cam: [[0, 768, 347, 1], [1.2, 1140, 440, 1.55]], marcos: [[1.4, 5, 856, 336, 571, 146, 'Tu usuario y contraseña']],
      cursor: [[0, 1000, 250], [1.6, 1000, 250], [3.2, 1140, 558]], clics: [3.4] },
    { d: 4, img: '02-curso.jpg', url: AULA, paso: '2', texto: 'Abre el curso<small>IA generativa para entornos laborales.</small>',
      cam: [[0, 768, 320, 1], [1.1, 870, 215, 1.45]], marcos: [[.9, 4, 386, 168, 976, 84, 'Tu curso']] },
    { d: 6.5, img: 'act-m4-1.jpg', url: AULA, paso: '3',
      texto: 'Baja a tu módulo y tema: <b>«Entrega y revisión docente»</b><small>Ahí dice qué subes, en qué formato y cómo se evalúa.</small>',
      cam: [[0, 768, 320, 1], [1.1, 900, 330, 1.22]], marcos: [[1.6, 3.8, 494, 278, 512, 26, 'Aquí se sube'], [3.8, 6.5, 505, 320, 845, 182, 'Lee qué subes y el formato']],
      cursor: [[0, 1150, 560], [.6, 1150, 560], [2, 700, 291]], clics: [2.2] },
    { d: 4.5, img: '04-agregar.jpg', url: 'formacion.empoderatech.com/mod/assign/view.php?id=333', paso: '4', texto: 'Pulsa <b>«Agregar entrega»</b>',
      cam: [[0, 768, 320, 1], [1.1, 620, 410, 1.6]], marcos: [[1.5, 4.5, 504, 426, 166, 46]],
      cursor: [[0, 950, 260], [.3, 950, 260], [2, 587, 449]], clics: [2.3] },
    { d: 8.5, img: '06-archivos.jpg', url: EDITAR, paso: '5',
      texto: 'Arrastra tu archivo al recuadro y pulsa <b>«Guardar cambios»</b><small>Si pesa más de 100 MB, pega su enlace de Drive en el cuadro de texto.</small>',
      cam: [[0, 768, 330, 1], [1.1, 1000, 440, 1.3]], marcos: [[1.2, 4.2, 678, 363, 697, 120, 'Suelta aquí'], [5.6, 8.5, 664, 516, 172, 46]],
      arrastres: [{ t0: 1.4, t1: 3.6, de: [520, 230], a: [1000, 420], tipo: 'PDF', nombre: 'mi-entrega.pdf', queda: [700, 385] }],
      cursor: [[0, 1010, 430], [4.4, 1010, 430], [6.2, 750, 539]], clics: [6.5] },
    { d: 4.5, ancha: true, html: '<p class="k">Listo</p><p class="ok">✔ El estado cambia a «Enviado para calificar»</p>' +
      '<p>El facilitador te devuelve la nota, la rúbrica y su comentario en hasta 3 días hábiles. Se aprueba con 60 puntos. Tienes un reenvío.</p>' },
    { d: 4.5, logo: true, pose: 'empo-4.webp', globo: 'En cada plantilla tienes el tramo de tu actividad: qué subes y qué no.',
      html: '<p class="k">Antes de subir</p><h1>Con datos inventados, siempre</h1><p>Un archivo con datos reales no se evalúa: queda en 0 puntos y lo reenvías.</p>' }
  ] };

  // id, número de actividad, y del enlace en su captura, archivos [tipo, nombre de archivo, ¿de otra herramienta?]
  var ACT = [
    ['m4-1', 1, 291, [['PDF', 'ficha-pieza.pdf', 0]]],
    ['m4-2', 2, 263, [['PNG', 'afiche-campana.png', 1], ['PDF', 'nota-afiche.pdf', 0]]],
    ['m4-3', 3, 263, [['MP3', 'aviso-audio.mp3', 1], ['PDF', 'nota-audio.pdf', 0]]],
    ['m4-4', 4, 262, [['MP4', 'clip-60s.mp4', 1], ['PDF', 'ficha-uso-etico.pdf', 0]]],
    ['m5-1', 5, 265, [['PDF', 'matriz.pdf', 0]]],
    ['m5-2', 6, 263, [['DOCX', 'flujo-probado.docx', 0]]],
    ['m5-3', 7, 263, [['PDF', 'supervision.pdf', 0]]]
  ];
  var TIT = {
    'm4-1': 'La ficha de una pieza de tu cargo', 'm4-2': 'Una pieza para una campaña de tu área', 'm4-3': 'La locución de un aviso de tu trabajo',
    'm4-4': 'Un clip de 60 segundos para tu equipo', 'm5-1': 'La matriz de tu propio cargo', 'm5-2': 'Un flujo para una tarea de tu cargo',
    'm5-3': 'Supervisión y contingencia para tu flujo'
  };
  ACT.forEach(function (a) {
    var id = a[0], n = a[1], y = a[2], arch = a[3], m = id.charAt(1), t = id.charAt(3), d = R[id] || {}, h = RH[id] || {};
    var nArch = arch.length;
    var arrastres = arch.map(function (f, k) {
      var t0 = 1.3 + k * 2.3;
      return { t0: t0, t1: t0 + 1.7, de: [480, 200 + k * 70], a: [1000, 420], tipo: f[0], nombre: f[1], fuera: !!f[2], queda: [700 + k * 290, 385] };
    });
    var dSube = 1.3 + nArch * 2.3 + 3.2, tGuardar = dSube - 2.2;
    G[id] = { escenas: [
      { d: 3.6, pose: 'empo-1.webp', globo: 'Actividad ' + n + ': qué pide, qué haces y qué subes.',
        html: '<p class="k">Actividad ' + n + ' de 7 · Módulo ' + m + ' · Tema ' + t + '</p><h1>' + TIT[id] + '</h1>' },
      { d: 7, pose: 'empo-3.webp', tipear: 4.2,
        html: '<p class="k">El enunciado del aula</p><p class="enun">' + palabras(d.enunciado || '') + '</p><p class="formato"><b>Formato</b> ' + (d.formato || '') + '</p>' },
      { d: 7.5, ancha: true, globo: d.veredicto,
        html: '<p class="k">Tu recorrido · fucsia = en la plantilla · celeste = en otra herramienta</p>' + (h.recorrido || '') },
      { d: 6.5, ancha: true, globo: 'Revisa la columna roja antes de subir.',
        html: '<p class="k">Qué subes y qué no</p>' + (h.subes || '') },
      { d: 5.5, img: 'act-' + id + '.jpg', url: AULA, paso: '1',
        texto: 'Módulo ' + m + ' → Tema ' + t + ' → <b>«Entrega y revisión docente»</b><small>Ahí está el mismo enunciado y el formato.</small>',
        cam: [[0, 768, 320, 1], [1.1, 900, y + 50, 1.22]], marcos: [[.9, 2.7, 494, y - 13, 560, 26, 'Aquí se sube'], [2.7, 5.5, 505, y + 30, 845, 182, 'El enunciado']],
        cursor: [[0, 1150, 560], [.3, 1150, 560], [1.6, 700, y]], clics: [1.8] },
      { d: 3.6, img: '04-agregar.jpg', url: 'formacion.empoderatech.com/mod/assign/view.php', paso: '2', texto: 'Pulsa <b>«Agregar entrega»</b>',
        cam: [[0, 768, 320, 1], [1, 620, 410, 1.6]], marcos: [[1.2, 3.6, 504, 426, 166, 46]],
        cursor: [[0, 950, 260], [.2, 950, 260], [1.6, 587, 449]], clics: [1.9] },
      { d: dSube, img: '06-archivos.jpg', url: EDITAR, paso: '3',
        texto: (nArch > 1 ? 'Arrastra <b>los ' + nArch + ' archivos</b> y pulsa «Guardar cambios»' : 'Arrastra <b>tu archivo</b> y pulsa «Guardar cambios»') +
          '<small>' + arch.map(function (f) { return f[0]; }).join(' + ') + (id === 'm4-4' ? ' · si el MP4 pesa mucho, pega su enlace en el cuadro de texto' : '') + '</small>',
        cam: [[0, 768, 330, 1], [1, 1000, 440, 1.3]], marcos: [[1, tGuardar - .4, 678, 363, 697, 120, 'Suelta aquí'], [tGuardar - .2, dSube, 664, 516, 172, 46]],
        arrastres: arrastres, cursor: [[0, 1010, 430], [tGuardar - 1.6, 1010, 430], [tGuardar, 750, 539]], clics: [tGuardar + .2] },
      { d: 4, pose: 'empo-4.webp', globo: '¡Listo! Queda «Enviado para calificar».',
        html: '<p class="k">Antes de pulsar «Guardar cambios»</p><h1>' + (nArch > 1 ? 'Los ' + nArch + ' archivos, juntos' : 'Un archivo, completo') + '</h1>' +
          '<p>Con datos inventados. Se aprueba con 60 puntos y tienes un reenvío.</p>' }
    ] };
  });
  window.GUIONES = G;
})();
