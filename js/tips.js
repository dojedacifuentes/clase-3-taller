/* Tips para la demostración (11-12-2026): pedido débil → bueno → resultado. Ver datos/tips.py. */
(function () {
  'use strict';
  function iniciar(s) {
    var marcas = [].slice.call(s.querySelectorAll('.tp-m')), logra = s.querySelector('.tp-logra'), relojes = [];
    function parar() { relojes.forEach(clearTimeout); relojes = []; }
    function elegir(i) {
      marcas.forEach(function (m, k) { m.classList.toggle('act', k === i); m.setAttribute('aria-pressed', k === i); });
      s.querySelectorAll('[data-z]').forEach(function (z) { z.classList.toggle('act', +z.dataset.z === i); });
      s.dataset.sel = i;
      logra.textContent = i < 0 ? logra.dataset[s.dataset.tp] : marcas[i].dataset.logra;
    }
    function estado(e) {
      parar();
      s.dataset.tp = e;
      marcas.forEach(function (m) { m.classList.remove('entra'); });
      elegir(-1);
    }
    function mejorar() {
      estado('bueno');
      marcas.forEach(function (m, k) { relojes.push(setTimeout(function () { m.classList.add('entra'); }, 250 + k * 420)); });
    }
    function copiar(b) {
      var rot = b.querySelector('span'), antes = b.dataset.rotulo || (b.dataset.rotulo = rot.textContent);
      function listo(t) { rot.textContent = t; setTimeout(function () { rot.textContent = antes; }, 1800); }
      var p = navigator.clipboard ? navigator.clipboard.writeText(b.dataset.copia) : Promise.reject();
      p.then(function () { listo('Copiado'); if (b.dataset.abre) window.open(b.dataset.abre, '_blank', 'noopener'); },
             function () { listo('No se pudo copiar'); });
    }
    s.addEventListener('click', function (e) {
      var c = e.target.closest('.tp-copia'), m = e.target.closest('.tp-m');
      if (c) return copiar(c);
      if (m) {
        parar();
        marcas.forEach(function (x) { x.classList.add('entra'); });
        return elegir(m.classList.contains('act') ? -1 : marcas.indexOf(m));
      }
      if (e.target.closest('.tp-mejora')) return mejorar();
      if (e.target.closest('.tp-debil')) estado('debil');
    });
    // Las partes son texto corrido (un <button> no se corta entre líneas): se usan también con el teclado
    s.addEventListener('keydown', function (e) {
      var m = e.target.closest('.tp-m');
      if (m && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); e.stopPropagation(); m.click(); }
    });
    if (/[?&]export/.test(location.search)) { estado('bueno'); marcas.forEach(function (m) { m.classList.add('entra'); }); }
  }
  document.querySelectorAll('.slide.tp').forEach(iniciar);
})();
