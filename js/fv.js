/* FLUJO VIVO (.fv) · clic en una estación = la muestra; «Ver el flujo» la recorre sola.
   data-arcos='[[desde, hasta, "rótulo"]]' dibuja lo que vuelve atrás.
   data-recorrido="0,1,2,…" es el orden del recorrido automático (puede volver atrás). */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg', Y = 66, PASO = 5200;
  function el(t, a) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); return e; }

  function iniciar(fv) {
    var pista = fv.querySelector('.fv-pista'), nodos = [].slice.call(fv.querySelectorAll('.fv-n'));
    var ps = fv.querySelectorAll('.fv-p'), vs = fv.querySelectorAll('.fv-v');
    var svg = pista.querySelector('.fv-arcos'), paq = pista.querySelector('.fv-paq');
    var btn = fv.querySelector('.fv-play'), cuenta = fv.querySelector('.fv-cuenta');
    var arcos = JSON.parse(fv.dataset.arcos || '[]');
    var orden = (fv.dataset.recorrido || nodos.map(function (_, i) { return i; }).join(',')).split(',').map(Number);
    var actual = -1, timer = null, pos = 0, riel, rielOn, x0, largo;

    function cx(i) { var n = nodos[i]; return n.offsetLeft + n.offsetWidth / 2; }
    function dibujar() {
      svg.innerHTML = '';
      var d = el('defs'), g = el('linearGradient', { id: 'fv-grad', x1: '0', x2: '1' });
      g.appendChild(el('stop', { offset: '0', 'stop-color': '#3D9BE9' })); g.appendChild(el('stop', { offset: '1', 'stop-color': '#ED1566' }));
      d.appendChild(g); svg.appendChild(d);
      x0 = cx(0); largo = cx(nodos.length - 1) - x0;
      riel = el('path', { d: 'M' + x0 + ' ' + Y + 'H' + (x0 + largo), class: 'fv-riel' });
      rielOn = el('path', { d: 'M' + x0 + ' ' + Y + 'H' + (x0 + largo), class: 'fv-riel-on', 'stroke-dasharray': largo, 'stroke-dashoffset': largo, stroke: 'url(#fv-grad)' });
      svg.appendChild(riel); svg.appendChild(rielOn);
      arcos.forEach(function (a) {
        var xa = cx(a[0]), xb = cx(a[1]), alto = 4;
        svg.appendChild(el('path', { class: 'fv-arco', d: 'M' + xa + ' 34 C' + xa + ' ' + alto + ' ' + xb + ' ' + alto + ' ' + xb + ' 34', 'marker-end': '' }));
        svg.appendChild(el('path', { d: 'M' + (xb - 5) + ' 27 L' + xb + ' 35 L' + (xb + 5) + ' 27', fill: 'none', stroke: 'rgba(245,165,36,.9)', 'stroke-width': 2 }));
        var t = el('text', { x: (xa + xb) / 2, y: 12, 'text-anchor': 'middle', class: 'fv-arco-t' }); t.textContent = a[2]; svg.appendChild(t);
      });
      if (actual >= 0) mover(actual, true);
    }
    function mover(i, sin) {
      var x = cx(i), atras = i < actual;
      paq.classList.toggle('atras', atras);
      if (!sin) { paq.classList.add('viaja'); setTimeout(function () { paq.classList.remove('viaja'); }, 900); }
      paq.style.left = x + 'px';
      rielOn.setAttribute('stroke-dashoffset', largo - (x - x0));
    }
    function ir(i) {
      if (i === actual) return;
      nodos.forEach(function (n, k) { n.classList.toggle('on', k === i); n.classList.toggle('hecho', k < i); n.setAttribute('aria-pressed', k === i); });
      [].forEach.call(ps, function (p) { p.classList.toggle('on', +p.dataset.k === i); });
      [].forEach.call(vs, function (v) { v.classList.toggle('on', +v.dataset.k === i); });
      mover(i); actual = i;
      if (cuenta) cuenta.textContent = 'Paso ' + (i + 1) + ' de ' + nodos.length;
    }
    function parar() { clearInterval(timer); timer = null; if (btn) btn.querySelector('span').textContent = 'Ver el flujo completo'; }
    function jugar() {
      if (timer) { parar(); return; }
      pos = 0; ir(orden[0]); btn.querySelector('span').textContent = 'Pausar';
      timer = setInterval(function () { pos++; if (pos >= orden.length) { parar(); return; } ir(orden[pos]); }, PASO);
    }
    nodos.forEach(function (n, k) { n.addEventListener('click', function () { parar(); ir(k); }); });
    if (btn) btn.addEventListener('click', jugar);
    fv.querySelectorAll('.fv-aprobar button').forEach(function (b) {
      b.addEventListener('click', function () {
        var c = b.closest('.fv-aprobar'), ok = c.classList.toggle('ok');
        c.querySelector('.sello').textContent = ok ? c.dataset.si : c.dataset.no;
        b.querySelector('span').textContent = ok ? 'Deshacer' : 'Aprobar';
      });
    });
    dibujar(); ir(0);
    window.addEventListener('resize', dibujar);
    if (document.fonts) document.fonts.ready.then(dibujar);
    // al volver a la lámina, se recalcula (el motor la oculta con visibility, no con display)
    new MutationObserver(function () { if (fv.classList.contains('activa')) dibujar(); else parar(); }).observe(fv, { attributes: true, attributeFilter: ['class'] });
  }
  function todo() { document.querySelectorAll('.fv').forEach(iniciar); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', todo); else todo();
})();
