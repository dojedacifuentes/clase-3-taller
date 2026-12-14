/* Cambios del 14-12-2026 (datos/v7.py): copiar, pestañas, gráfico, adivinanzas y el juego «¿Dónde pones a la persona?». */
(function () {
  'use strict';
  function copiar(b) {
    var rot = b.querySelector('span'), antes = rot.textContent;
    var p = navigator.clipboard ? navigator.clipboard.writeText(b.dataset.copia) : Promise.reject();
    p.then(function () { b.classList.add('ok'); rot.textContent = 'Copiado'; },
           function () { rot.textContent = 'No se pudo copiar'; })
     .then(function () { setTimeout(function () { b.classList.remove('ok'); rot.textContent = antes; }, 1800); });
  }
  function juego(btn) {
    var s = btn.closest('.v7-dr'), res = s.querySelector('.v7-dr-res');
    var gaps = [].slice.call(s.querySelectorAll('.v7-gap'));
    gaps.forEach(function (g) { g.classList.toggle('on', g === btn); });
    var sin = btn.classList.contains('v7-sin');
    var r = sin ? 'mal' : btn.dataset.r;
    var fila = s.querySelector('.v7-dr-fila').getBoundingClientRect();
    var hasta = 92;
    if (!sin && r !== 'mal') {
      var g = btn.getBoundingClientRect();
      hasta = Math.max(24, ((g.left + g.width / 2 - fila.left) / fila.width) * 100 - 3);
    }
    s.style.setProperty('--hasta', hasta + '%');
    s.classList.remove('corre', 'atrapa'); void s.offsetWidth;
    s.classList.add('corre'); if (!sin && r !== 'mal') s.classList.add('atrapa');
    res.className = 'v7-dr-res';
    res.querySelector('.v7-dr-t').textContent = sin ? 'Sin control' : btn.dataset.t;
    res.querySelector('.v7-dr-x').textContent = sin ? 'La hora mal escrita pasa por todos los pasos: 12 pacientes reciben «mañana a las 01:30».' : btn.dataset.x;
    setTimeout(function () { res.classList.add(r); }, 900);
  }
  document.addEventListener('click', function (e) {
    var c = e.target.closest('.v7-copia'); if (c) { e.stopPropagation(); return copiar(c); }
    var t = e.target.closest('.v7-tabs .v7-tab');
    if (t) {
      e.stopPropagation();
      var d = t.closest('.v7-tabs');
      d.querySelectorAll('.v7-tab').forEach(function (x) { x.classList.toggle('on', x === t); });
      d.querySelectorAll('.v7-panel').forEach(function (p) { p.hidden = p.dataset.v !== t.dataset.v; });
      return;
    }
    var v = e.target.closest('.v7-ver');
    if (v) {
      var s = v.closest('.slide'), g = s.querySelector('.v7-graf'), f = s.querySelector('.v7-est-fila'), r = v.querySelector('span');
      var ver = g.hidden; g.hidden = !ver; f.hidden = ver;
      var alt = v.dataset.alt; v.dataset.alt = r.textContent; r.textContent = alt;
      if (ver) g.querySelectorAll('.v7-b-barra i').forEach(function (i) { i.style.animation = 'none'; void i.offsetWidth; i.style.animation = ''; });
      return;
    }
    var q = e.target.closest('.v7-q'); if (q) { q.classList.toggle('ver'); return; }
    var rb = e.target.closest('.v7-rel-b, .v7-rel-u');
    if (rb) {
      var caja = rb.closest('[data-rel]');
      caja.querySelectorAll('.v7-rel-b, .v7-rel-u').forEach(function (b) { var si = b === rb; b.classList.toggle('on', si); b.setAttribute('aria-pressed', si ? 'true' : 'false'); });
      caja.querySelectorAll('.v7-rel-p').forEach(function (p) { p.classList.toggle('on', p.dataset.i === rb.dataset.i); });
      return;
    }
    var j = e.target.closest('.v7-gap, .v7-sin'); if (j) { e.stopPropagation(); juego(j); }
  });
})();
