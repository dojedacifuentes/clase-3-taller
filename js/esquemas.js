/* Taller 3 · los esquemas «Por dentro» avanzan solos (10-12-2026).
   Cada 4,2 s pasa al paso siguiente en la lámina activa; un clic de la persona lo fija 15 s. Con ?export, quietos. */
(function () {
  'use strict';
  if (/[?&]export\b/.test(location.search)) return;
  var DUR = 4200, ultima = null;
  document.querySelectorAll('.slide.tec2').forEach(function (sec) {
    sec.style.setProperty('--dur', DUR + 'ms');
    sec.querySelectorAll('.tec-paso').forEach(function (b) {
      b.addEventListener('click', function (e) {
        if (!e.isTrusted) return;
        sec.classList.add('pausado'); sec._hasta = Date.now() + 15000;
      });
    });
  });
  function paso(sec, k) { var b = sec.querySelector('.tec-paso[data-k="' + k + '"]'); if (b) b.click(); }
  function tic() {
    var sec = Array.prototype.find.call(document.querySelectorAll('.slide.activa.tec2'), function (s) { return !s.closest('.clon'); }) || null;
    if (sec !== ultima) { ultima = sec; if (sec) { sec.classList.remove('pausado'); sec._t = Date.now(); paso(sec, 0); } return; }
    if (!sec) return;
    if (sec.classList.contains('pausado')) {
      if (Date.now() > sec._hasta) { sec.classList.remove('pausado'); sec._t = Date.now(); }
      return;
    }
    var act = sec.querySelector('.tec-paso.activo'), k = act ? Number(act.dataset.k) : 0;
    // en las demostraciones (js/demos.js) el paso 3 dura más: el bucle de 50 pasos, los clips
    var dur = sec.querySelector('.esq-demo') ? [4200, 4200, 7500, 6000][k] : DUR;
    if (Date.now() - sec._t >= dur) {
      sec._t = Date.now(); paso(sec, (k + 1) % 4);
    }
  }
  setInterval(tic, 200);
})();
