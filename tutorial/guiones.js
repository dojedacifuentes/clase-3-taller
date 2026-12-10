/* Guiones de los videos tutoriales del taller 3. Coordenadas en píxeles de la captura (1536 × 639).
   cam: [segundo, x, y, zoom] · cursor: [segundo, x, y] · marcos: [desde, hasta, x, y, ancho, alto] */
(function () {
  var AULA = 'formacion.empoderatech.com/course/view.php?id=2';
  var G = {};
  G.base = { escenas: [
    { d: 3.5, logo: true, empoGrande: true, globo: 'Hola, soy <b>EMPO</b>. Te muestro cómo se sube tu entrega.',
      html: '<p class="k">Minitutorial · Taller 3</p><h1>Cómo subir tu entrega al aula</h1><p>Cinco pasos, un minuto. Sirve para las siete actividades.</p>' },
    { d: 5, img: '01-ingreso.jpg', alto: 695, url: 'formacion.empoderatech.com/login', paso: '1',
      texto: 'Entra a <b>formacion.empoderatech.com</b><small>Con tu usuario y tu contraseña del curso.</small>',
      cam: [[0, 768, 347, 1], [1.2, 1140, 440, 1.55]], marcos: [[1.4, 5, 856, 336, 571, 146]],
      cursor: [[0, 1000, 250], [1.6, 1000, 250], [3.2, 1140, 558]], clics: [3.4] },
    { d: 4, img: '02-curso.jpg', url: AULA, paso: '2', texto: 'Abre el curso<small>IA generativa para entornos laborales.</small>',
      cam: [[0, 768, 320, 1], [1, 870, 215, 1.45]], marcos: [[.8, 4, 386, 168, 976, 84]] },
    { d: 6.5, img: 'act-m4-1.jpg', url: AULA, paso: '3',
      texto: 'Baja a tu módulo y tema: <b>«Entrega y revisión docente»</b><small>Ahí dice qué subes, en qué formato y cómo se evalúa.</small>',
      cam: [[0, 768, 320, 1], [1, 900, 330, 1.22]], marcos: [[1.6, 3.8, 494, 278, 512, 26], [3.8, 6.5, 505, 320, 845, 182]],
      cursor: [[0, 1150, 560], [.6, 1150, 560], [2, 700, 291]], clics: [2.2] },
    { d: 5, img: '04-agregar.jpg', url: 'formacion.empoderatech.com/mod/assign/view.php?id=333', paso: '4', texto: 'Pulsa <b>«Agregar entrega»</b>',
      cam: [[0, 768, 320, 1], [1, 620, 410, 1.6]], marcos: [[1.6, 5, 504, 426, 166, 46]],
      cursor: [[0, 950, 260], [.3, 950, 260], [2, 587, 449]], clics: [2.3] },
    { d: 8.5, img: '06-archivos.jpg', url: 'formacion.empoderatech.com/mod/assign/view.php?id=333&action=editsubmission', paso: '5',
      texto: 'Arrastra tu archivo al recuadro y pulsa <b>«Guardar cambios»</b><small>Si pesa más de lo permitido, pega su enlace de Drive en el cuadro de texto.</small>',
      cam: [[0, 768, 330, 1], [1, 1000, 440, 1.3]], marcos: [[1.2, 4.2, 678, 363, 697, 120], [5.6, 8.5, 664, 516, 172, 46]],
      arrastre: { t0: 1.4, t1: 3.6, de: [520, 230], a: [1000, 420], tipo: 'PDF', nombre: 'mi-entrega.pdf', queda: [700, 385] },
      cursor: [[0, 1010, 430], [4.4, 1010, 430], [6.2, 750, 539]], clics: [6.5] },
    { d: 4.5, html: '<p class="k">Listo</p><p class="ok">✔ El estado cambia a «Enviado para calificar»</p>' +
      '<p>El facilitador te devuelve la nota, la rúbrica y su comentario en hasta 3 días hábiles. Se aprueba con 60 puntos.</p>' },
    { d: 4, logo: true, empoGrande: true, globo: 'Ahora mira el tramo de tu actividad: qué archivos subes en cada una.',
      html: '<p class="k">Antes de subir</p><h1>Con datos inventados, siempre</h1><p>Un archivo con datos reales no se evalúa: queda en 0 puntos y lo reenvías.</p>' }
  ] };

  var ACT = [
    ['m4-1', 4, 1, 1, 'La ficha de una pieza de tu cargo', 291, [['PDF', 'La ficha', 'de la plantilla', 1]], 'Una página, en PDF o Word.'],
    ['m4-2', 4, 2, 2, 'Una pieza para una campaña de tu área', 263, [['PNG', 'El afiche', 'de Canva', 0], ['PDF', 'La nota', 'de la plantilla', 1]], 'Los dos archivos en la misma entrega.'],
    ['m4-3', 4, 3, 3, 'La locución de un aviso de tu trabajo', 263, [['MP3', 'El audio', 'de ElevenLabs y CapCut', 0], ['PDF', 'La nota', 'de la plantilla', 1]], 'El audio en MP3 o M4A, junto con la nota.'],
    ['m4-4', 4, 4, 4, 'Un clip de 60 segundos para tu equipo', 262, [['MP4', 'El clip (o su enlace)', 'de CapCut o Canva', 0], ['PDF', 'La ficha de uso ético', 'de la plantilla', 1]], 'Si el MP4 pesa mucho: Drive o YouTube «no listado» y pegas el enlace.'],
    ['m5-1', 5, 1, 5, 'La matriz de tu propio cargo', 265, [['PDF', 'La matriz', 'de la plantilla', 1]], 'Una página, en PDF o Word.'],
    ['m5-2', 5, 2, 6, 'Un flujo para una tarea de tu cargo', 263, [['DOCX', 'El documento con 2 capturas', 'plantilla + tus capturas', 1]], 'Pega las capturas en el Word descargado; súbelo en Word o PDF.'],
    ['m5-3', 5, 3, 7, 'Supervisión y contingencia para tu flujo', 263, [['PDF', 'Controles y contingencia', 'de la plantilla', 1]], 'Una página, en PDF o Word.']
  ];
  ACT.forEach(function (a) {
    var id = a[0], m = a[1], t = a[2], n = a[3], tit = a[4], y = a[5];
    var chips = a[6].map(function (c) { return '<span class="chip' + (c[3] ? ' ce' : '') + '"><b>' + c[0] + '</b>' + c[1] + '<small style="font-weight:400;color:#B9C5D5;font-size:20px">· ' + c[2] + '</small></span>'; }).join('');
    G[id] = { escenas: [
      { d: 3, html: '<p class="k">Actividad ' + n + ' · Módulo ' + m + ' · Tema ' + t + '</p><h1>' + tit + '</h1><p>Dónde se sube y qué archivos subes.</p>',
        globo: n === 1 ? 'Este es el tramo de tu actividad.' : null },
      { d: 6, img: 'act-' + id + '.jpg', url: AULA, paso: '1',
        texto: 'Módulo ' + m + ' → Tema ' + t + ' → <b>«Entrega y revisión docente»</b><small>Lee «Qué subes» y «Formato» antes de subir.</small>',
        cam: [[0, 768, 320, 1], [1, 900, y + 50, 1.22]], marcos: [[.9, 2.7, 494, y - 13, 560, 26], [2.7, 6, 505, y + 30, 845, 182]],
        cursor: [[0, 1150, 560], [.3, 1150, 560], [1.6, 700, y]] },
      { d: 4.5, html: '<p class="k">Qué subes</p><div class="chips">' + chips + '</div><p>' + a[7] + '</p>' +
        '<p style="font-size:26px">Después: «Agregar entrega» → arrastra → «Guardar cambios».</p>' }
    ] };
  });
  window.GUIONES = G;
})();
