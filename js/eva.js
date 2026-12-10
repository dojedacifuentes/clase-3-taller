/* Hack 4 · la rueda del proceso de EVA: avanza sola en la lámina activa; un clic fija la estación 20 s. Con ?export, quieta. */
(function () {
  'use strict';
  var quieto = /[?&]export\b/.test(location.search), DUR = [5000, 6000, 6000, 6500, 7000, 7500];
  function poner(sec, k) {
    sec._k = k; sec._t = Date.now();
    sec.querySelectorAll('.ev-m,.ev-f,.ev-n,.ev-rayo').forEach(function (e) {
      var n = Number(e.dataset.k);
      e.classList.toggle('act', n === k);
      if (e.classList.contains('ev-n')) { e.classList.toggle('hecha', n < k); e.setAttribute('aria-pressed', n === k ? 'true' : 'false'); }
    });
    var arco = sec.querySelector('.ev-avance');
    if (arco) arco.style.strokeDasharray = k + ' 6';
    var v = sec.querySelector('.evh video');
    if (v && !quieto && !sec.closest('.clon')) {
      if (k === 4) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause();
    }
  }
  document.querySelectorAll('.slide.ev').forEach(function (sec) {
    poner(sec, quieto ? 3 : 0);
    sec.addEventListener('click', function (e) {
      var b = e.target.closest('.ev-n'); if (!b) return;
      poner(sec, Number(b.dataset.k)); sec._hasta = Date.now() + 20000;
    });
  });
  if (quieto) return;
  var activa = null;
  setInterval(function () {
    var sec = Array.prototype.find.call(document.querySelectorAll('.slide.activa.ev'), function (s) { return !s.closest('.clon'); }) || null;
    if (sec !== activa) {
      if (activa) { var v = activa.querySelector('.evh video'); if (v) v.pause(); }
      activa = sec;
      if (sec) { sec._hasta = 0; poner(sec, 0); }
      return;
    }
    if (!sec || Date.now() < (sec._hasta || 0)) return;
    if (Date.now() - sec._t >= DUR[sec._k]) poner(sec, (sec._k + 1) % 6);
  }, 200);
})();
