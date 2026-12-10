/* Taller 3 · diagramas animados e interactivos de los hacks (09-12-2026).
   - [data-fl]: pestañas de escenario; la estación activa avanza sola mientras la lámina está en pantalla; un clic la elige.
   - Comparador de imágenes (.cmp-rango) y fichas de motores (.mo-chip).
   - Simulación de error (.sim-bot) en el hack 4.
   - Contadores de las estadísticas (.pq-n[data-cuenta]). */
(function () {
  'use strict';
  var PASO = 1900;

  function visibles(fl) { var e = fl.querySelector('.fl-esc.on'); return e ? Array.prototype.slice.call(e.querySelectorAll('.fl-n')) : []; }

  function marcar(fl, i) {
    var ns = visibles(fl); if (!ns.length) return;
    fl._i = (i + ns.length) % ns.length;
    ns.forEach(function (n, k) { n.classList.toggle('act', k === fl._i); });
    var n = ns[fl._i], det = fl.querySelector('.fl-det');
    if (det && !fl.classList.contains('simulando')) det.innerHTML = '<b>' + n.dataset.herr + ':</b> ' + n.dataset.det;
  }

  function iniciar(fl) {
    fl._i = -1;
    fl.addEventListener('click', function (e) {
      var tab = e.target.closest('.fl-tab');
      if (tab) {
        fl.querySelectorAll('.fl-tab').forEach(function (t) { t.classList.toggle('on', t === tab); });
        fl.querySelectorAll('.fl-esc').forEach(function (s, k) { s.classList.toggle('on', String(k) === tab.dataset.i); });
        fl._i = -1; fl._pausa = 0;
        var det = fl.querySelector('.fl-det');
        if (det && !visibles(fl).length) det.innerHTML = '<b>' + tab.textContent + '</b>';
        return;
      }
      var n = e.target.closest('.fl-n');
      if (n) { fl._pausa = Date.now() + 9000; marcar(fl, visibles(fl).indexOf(n)); }
    });
    fl.addEventListener('keydown', function (e) {
      var n = e.target.closest('.fl-n');
      if (n && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); n.click(); }
    });
  }

  function tic() {
    document.querySelectorAll('.slide.activa [data-fl]').forEach(function (fl) {
      if (fl.classList.contains('simulando') || (fl._pausa && Date.now() < fl._pausa)) return;
      marcar(fl, (fl._i == null ? -1 : fl._i) + 1);
    });
  }

  function simular(bot) {
    var fl = bot.closest('[data-fl]'), ns = visibles(fl), res = fl.querySelector('.hk-sim-res'), det = fl.querySelector('.fl-det');
    var donde = bot.dataset.err === '1' ? 1 : 2;
    fl.classList.add('simulando');
    ns.forEach(function (n) { n.classList.remove('act', 'atrapa', 'paso'); var s = n.querySelector('.sello'); if (s) s.remove(); });
    ns.forEach(function (n, k) {
      setTimeout(function () {
        if (k < donde) { n.classList.add('act'); setTimeout(function () { n.classList.remove('act'); }, 600); }
        if (k === donde) {
          n.classList.add('atrapa');
          var s = document.createElement('span'); s.className = 'sello'; s.textContent = 'Detenido aquí'; n.appendChild(s);
          var txt = donde === 1
            ? '<b>La auditoría lo atrapa:</b> la fecha no calza con la planilla. Vuelve a Claude con la corrección; la persona ni siquiera lo ve.'
            : '<b>La auditoría lo deja pasar:</b> el texto está «correcto». <b>La supervisora lo detiene:</b> un cambio de turno que afecta a tres personas se conversa con ellas antes del correo masivo. Eso es contexto.';
          if (det) det.innerHTML = txt;
          if (res) res.textContent = '';
        }
        if (k > donde) n.classList.add('paso');
      }, 650 * k);
    });
    clearTimeout(fl._sim);
    fl._sim = setTimeout(function () { fl.classList.remove('simulando'); ns.forEach(function (n) { n.classList.remove('atrapa', 'paso'); var s = n.querySelector('.sello'); if (s) s.remove(); }); }, 9000);
  }

  function contar(slide) {
    if (document.querySelector('.modo-export')) return;
    slide.querySelectorAll('.pq-n[data-cuenta]').forEach(function (el, k) {
      var fin = +el.dataset.cuenta, t0 = null, dur = 1600, ret = 300 + k * 150;
      el.textContent = '0';
      function paso(t) {
        if (t0 === null) t0 = t + ret;
        var u = Math.max(0, Math.min(1, (t - t0) / dur)), e = 1 - Math.pow(1 - u, 3);
        el.textContent = Math.round(fin * e);
        if (u < 1) requestAnimationFrame(paso);
      }
      requestAnimationFrame(paso);
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('[data-fl]').forEach(iniciar);
    setInterval(tic, PASO);

    document.addEventListener('input', function (e) {
      if (!e.target.classList.contains('cmp-rango')) return;
      var m = e.target.closest('.cmp-marco'); m.classList.add('tocado'); m.style.setProperty('--hkx', e.target.value + '%');
    });
    document.addEventListener('click', function (e) {
      var c = e.target.closest('.mo-chip');
      if (c) {
        var s = c.closest('.slide');
        s.querySelectorAll('.mo-chip').forEach(function (x) { x.classList.toggle('on', x === c); });
        s.querySelectorAll('.mo-ficha').forEach(function (x) { x.classList.toggle('on', x.dataset.i === c.dataset.i); });
      }
      var v = e.target.closest('.hk1-v');
      if (v) {
        e.stopPropagation();
        var d = v.closest('.hk1-der');
        d.querySelectorAll('.hk1-v').forEach(function (x) { x.classList.toggle('on', x === v); });
        d.querySelector('.cmp').hidden = v.dataset.v !== 'cmp';
        d.querySelector('.idv').hidden = v.dataset.v !== 'idv';
      }
      var b = e.target.closest('.hk-sim-bot'); if (b) simular(b);
    });

    // contadores al entrar a la lámina de estadísticas
    var vistas = new WeakSet();
    new MutationObserver(function () {
      var a = document.querySelector('.slide.activa.pq');
      if (a && !vistas.has(a)) { vistas.add(a); contar(a); }
      document.querySelectorAll('.slide.pq:not(.activa)').forEach(function (s) { vistas.delete(s); });
    }).observe(document.body, { subtree: true, attributes: true, attributeFilter: ['class'] });
  });
})();
