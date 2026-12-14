/* Letra mínima (10-12-2026, «algunas letras se ven demasiado pequeñas»).
   Sobre el escenario de 1280 × 720, ningún texto de contenido queda bajo 15 px; las fuentes, el pie y las referencias
   no bajan de 13 px. Corre una vez al cargar, antes de que el motor arme el índice. No toca las ventanas (template). */
(function () {
  'use strict';
  function aplicar() {
    var CHICO = '.pie, .fuente, .refs, .pt-fte, .notas, .alternar-vista';
    document.querySelectorAll('.escenario > .slide').forEach(function (s) {
      s.querySelectorAll('*').forEach(function (el) {
        if (el.closest('svg, .notas, .clon, .fv-doc, .fv-barra, .fv-tl, .fv-ig-tel, .fv-gal')) return;
        var tieneTexto = false;
        for (var n = el.firstChild; n; n = n.nextSibling) { if (n.nodeType === 3 && n.textContent.trim().length > 1) { tieneTexto = true; break; } }
        if (!tieneTexto) return;
        var fs = parseFloat(getComputedStyle(el).fontSize);
        var min = el.closest(CHICO) ? 13 : 15;
        if (fs < min - 0.2) el.style.fontSize = min + 'px';
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', aplicar); else aplicar();
})();
