/* EMPO interrumpe la clase (10-12-2026, pedido: «más interrupciones graciosas y diálogos graciosos con EMPO»).
   Cada interrupción tiene su forma (se asoma, posa para la foto, cruza como paquete, se cuelga, manda un aviso, conversa),
   aparece unos segundos después de entrar a la lámina, se va sola y ocurre una vez. La tecla E la repite.
   No recibe clics y va en zonas libres de cada lámina. En «A trabajar» vuelve cada cuatro minutos y en el receso, cada dos, con otra frase.
   No sale con ?export, ni al imprimir. */
(function () {
  'use strict';
  if (/[?&]export\b/.test(location.search)) return;

  // lámina (data-titulo) → forma, pose, espera (s), duración (s), textos
  var GUION = {
    'El equipo del taller': { f: 'asoma', lado: 'barra', pose: 3, espera: 7, dura: 9, t: ['¿Y mi foto?', 'Cinco en el equipo. Y quien no duerme soy yo.'] },
    'La ruta de hoy': { f: 'aviso', espera: 6, dura: 9, cab: 'Solicitud de EMPO', t: ['Vacaciones del 14 al 31 de diciembre'], sello: 'Rechazada por: calendario' },
    'Imágenes y gráficos': { f: 'foto', pose: 2, espera: 5, dura: 8, t: ['Salí perfecto. Era inevitable.'] },
    'Audio y música': { f: 'asoma', lado: 'der', pose: 1, espera: 5, dura: 10, t: ['Probando: uno, dos…', 'Sé contar hasta infinito. Hoy no tengo ganas.'] },
    'Potencial de automatización': { f: 'cuelga', pose: 3, espera: 5, dura: 10, t: ['¿Qué tarea no quieres repetir?', 'Yo: todas. Pero a mí nadie me pregunta.'] },
    'Flujos simples con IA': { f: 'cruza', pose: 4, espera: 4, dura: 10, t: ['Paquete en camino. El paquete soy yo.'] },
    'Supervisión humana y riesgos': { f: 'cuelga', pose: 3, espera: 5, dura: 10, t: ['Tranquilos: los superviso yo a ustedes.', 'Ah, ¿era al revés? Qué desperdicio.'] },
    'Si el flujo falla': { f: 'aviso', falla: true, espera: 7, dura: 9, cab: 'EMPO dejó de responder', t: ['Causa probable: es lunes.'], sello: 'Plan B: una persona' },
    'Plenaria: módulo 5': { f: 'charla', pose: 1, espera: 4, dura: 15, t: [['Relator', '¿Alguna pregunta?'], ['EMPO', 'Sí. ¿A qué edad jubilan los robots?'], ['Relator', 'Sobre el módulo, EMPO.'], ['EMPO', 'Entonces no. Todo clarísimo. Como siempre, conmigo.']] }
  };
  // láminas largas: una frase cada tanto, siempre distinta
  var LARGAS = [
    { es: /^A trabajar/, f: 'esquina', espera: 25, dura: 14, cada: 240, n: 0 },
    { es: /^Receso$/, f: 'pausa', espera: 12, dura: 12, cada: 120, n: 0, t: [
      'Ustedes, 20 minutos. Yo, cero. Anotado.', 'Vayan por café. Tráiganme un enchufe.', 'Sigo aquí. Como siempre. Sin que nadie pregunte.',
      'Caminen un poco. Yo floto, no me sirve.', '¿Ya volvieron? No. Qué paz.', 'Agua, ventana, estirarse. Todo eso me lo contaron.'] }
  ];
  function larga(tit) { return LARGAS.filter(function (x) { return x.es.test(tit); })[0]; }
  var FRASES = [
    'Van muy bien. Lo digo con un 12 % de sinceridad.',
    'Yo lo haría en 0,3 segundos. Pero aprender es de ustedes.',
    '¿Sin ideas? Yo tampoco. Pregúntenle al chat de la plantilla. Ah, también soy yo.',
    'Guarden su avance. Hablo por experiencia. No pregunten.',
    'Revisé sus prompts con la mirada. Les falta contexto. Y a mí, café.',
    'Escribir «hazlo bonito» no es un prompt. Es un suspiro.',
    'Estiren la espalda. Los que tienen.',
    '¿Datos reales? Ni se les ocurra. Los inventados no demandan.',
    'Si algo no les sale, levanten la mano. Yo levanto las dos.',
    'Falta menos. Para ustedes. Yo sigo aquí después.'
  ];

  var actual = null, timers = [], hechas = {};

  function el(tag, clase, hijos, texto) {
    var e = document.createElement(tag);
    if (clase) e.className = clase;
    if (texto != null) e.textContent = texto;
    (hijos || []).forEach(function (h) { if (h) e.appendChild(h); });
    return e;
  }
  function img(p) { var i = el('img', 'ei-fig'); i.src = 'img/empo-' + p + '.webp'; i.alt = ''; return i; }
  function luego(ms, f) { timers.push(setTimeout(f, ms)); }
  function limpiar() {
    timers.forEach(clearTimeout); timers = [];
    document.querySelectorAll('.ei').forEach(function (x) { x.remove(); });
  }

  function mostrar(sec, g) {
    sec.querySelectorAll('.ei').forEach(function (x) { x.remove(); });
    var caja = el('div', 'ei ei-' + g.f + (g.lado ? ' ei-' + g.lado : '') + (g.falla ? ' ei-falla' : '') + ' no-pptx');
    caja.setAttribute('aria-hidden', 'true');
    caja.style.setProperty('--dura', g.dura + 's');
    if (g.f === 'aviso') {
      caja.appendChild(el('div', 'ei-av', [img(g.falla ? 4 : 3), el('div', '', [el('b', '', [], g.cab), el('p', '', [], g.t[0]), el('span', 'ei-sello', [], g.sello)])]));
    } else if (g.f === 'charla') {
      [g.t.slice(0, 2), g.t.slice(2)].forEach(function (par, j) {
        caja.appendChild(el('div', 'ei-hilo ei-h' + j, par.map(function (x, k) {
          var b = el('p', x[0] === 'EMPO' ? 'de-empo' : 'de-rel', [el('small', '', [], x[0]), document.createTextNode(x[1])]);
          b.style.setProperty('--t', (0.4 + j * 6.8 + k * 2.2) + 's'); return b;
        })));
      });
      caja.appendChild(img(g.pose));
    } else {
      var globo = el('p', 'ei-globo', [], g.t[0]);
      var mov = el('div', 'ei-mov', [g.f === 'pausa' ? null : img(g.pose), globo]);
      if (g.f === 'foto') { caja.appendChild(el('i', 'ei-flash')); mov.insertBefore(el('span', 'ei-visor', [el('i'), el('i'), el('i'), el('i')]), mov.firstChild); }
      caja.appendChild(mov);
      if (g.t[1]) luego(g.dura * 420, function () { globo.classList.add('cambia'); setTimeout(function () { globo.textContent = g.t[1]; globo.classList.remove('cambia'); }, 220); });
    }
    sec.appendChild(caja);
    luego(g.dura * 1000, function () { caja.remove(); });
  }

  function turno(sec, L) {
    var t = L.t || FRASES;
    mostrar(sec, { f: L.f, pose: [1, 3, 4, 2][L.n % 4], dura: L.dura, t: [t[L.n % t.length]] });
    L.n++;
  }
  function programar(sec) {
    var tit = sec.dataset.titulo || '', g = GUION[tit], L = larga(tit);
    if (L) {
      luego(L.espera * 1000, function rep() { turno(sec, L); luego(L.cada * 1000, rep); });
    } else if (g && !hechas[tit]) {
      luego(g.espera * 1000, function () { if (!hechas[tit]) { hechas[tit] = true; mostrar(sec, g); } });
    }
  }

  setInterval(function () {
    var sec = Array.prototype.find.call(document.querySelectorAll('.slide.activa'), function (s) { return !s.closest('.clon'); }) || null;
    if (sec === actual) return;
    limpiar(); actual = sec; if (sec) programar(sec);
  }, 250);

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'e' && e.key !== 'E') return;
    if (e.altKey || e.ctrlKey || e.metaKey || !actual || document.querySelector('dialog[open]')) return;
    var t = e.target;
    if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
    var tit = actual.dataset.titulo || '';
    if (larga(tit)) turno(actual, larga(tit));
    else if (GUION[tit]) { hechas[tit] = true; mostrar(actual, GUION[tit]); }
  });
})();
