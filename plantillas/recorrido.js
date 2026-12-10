/* =====================================================================
   Recorridos de bienvenida (pedidos del 04-12-2026): al abrir una página,
   un mini tutorial muestra con zoom cada parte, qué representa y cómo se
   usa. Poco texto: una idea por parada.

   - En la portada de plantillas (index.html): qué son las actividades del
     aula Moodle y cómo se completan aquí, se descargan y se suben allá.
   - En cada plantilla (entrega-*.html): cómo funciona el paso a paso.

   Se abre solo la primera vez que se entra a cada página en este
   navegador; después, con «Cómo funciona». ?recorrido lo fuerza.
   ===================================================================== */
(function () {
  'use strict';

  function h(tag, props, hijos) {
    var el = document.createElement(tag);
    Object.keys(props || {}).forEach(function (k) {
      var v = props[k];
      if (v == null || v === false) return;
      if (k === 'class') el.className = v;
      else if (k === 'text') el.textContent = v;
      else if (k.indexOf('on') === 0) el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v === true ? '' : v);
    });
    (hijos || []).forEach(function (c) { if (c != null) el.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return el;
  }
  function visible(el) { return el && el.getClientRects().length > 0; }

  /* =====================================================================
     El motor: velo, foco con zoom y una tarjeta que se mueve de parada en parada.
     cfg.paradas: { centro: true, kicker, titulo, cuerpo(cont), seguir, saltar }  (tarjeta al medio, sin foco)
                  { el, t, d, preparar() }                                     (foco con zoom sobre el)
     ===================================================================== */
  function crearRecorrido(cfg) {
    var pagina = cfg.pagina;
    var paradas = cfg.paradas.filter(Boolean);
    var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var ESPERA = quieto ? 30 : 520;
    var conFoco = paradas.filter(function (p) { return !p.centro; }).length;

    var velo = h('div', { class: 'rc-velo', 'aria-hidden': 'true' });
    var foco = h('div', { class: 'rc-foco', 'aria-hidden': 'true' });
    var kicker = h('p', { class: 'rc-kicker' });
    var titulo = h('h2', { class: 'rc-titulo', id: 'rc-titulo', tabindex: '-1' });
    var cuerpo = h('div', { class: 'rc-cuerpo' });
    var puntos = h('div', { class: 'rc-puntos', 'aria-hidden': 'true' });
    var atras = h('button', { type: 'button', class: 'btn sec rc-atras', 'aria-label': 'Anterior', text: '←' });
    var seguir = h('button', { type: 'button', class: 'btn rc-seguir' });
    var saltar = h('button', { type: 'button', class: 'rc-saltar' });
    var tarjeta = h('div', { class: 'rc-tarjeta', role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'rc-titulo' }, [
      h('div', { class: 'rc-arriba' }, [kicker, saltar]), titulo, cuerpo,
      h('div', { class: 'rc-abajo' }, [puntos, h('div', { class: 'rc-botones' }, [atras, seguir])])
    ]);
    paradas.forEach(function () { puntos.appendChild(h('span')); });

    var k = 0, abierto = false, timer = 0, foco0 = null, rTimer = 0;

    /* ---------- Zoom: la página se acerca a la parte que se explica ---------- */
    function zoomActual() {
      var m = getComputedStyle(pagina).transform;
      if (!m || m === 'none') return { s: 1, x: 0, y: 0 };
      var v = m.match(/-?[\d.e]+/g).map(Number);
      return { s: v[0], x: v[4], y: v[5] };
    }
    // Lo muy alto (un recuadro que llena la pantalla) se ilumina solo arriba, para que la tarjeta quepa
    function alto() { return window.innerHeight * 0.42; }
    function medir(el) {
      var r = el.getBoundingClientRect();
      return { left: r.left, top: r.top, width: r.width, height: r.height > window.innerHeight * 0.5 ? alto() : r.height };
    }
    function enfocar(el) {
      var vw = window.innerWidth, vh = window.innerHeight;
      if (vw <= 900) {
        // En el celular no se acerca: se baja hasta la parte (arriba de la pantalla) y la tarjeta va abajo
        pagina.style.transform = '';
        var arriba = el.getBoundingClientRect().top + window.scrollY - 72;
        if (getComputedStyle(el).position !== 'fixed') window.scrollTo(0, Math.max(0, arriba));
        return medir(el);
      }
      var z = zoomActual();
      var pr = pagina.getBoundingClientRect(), r = el.getBoundingClientRect();
      // La página no debe quedar corrida por el scroll: lo que se ilumina tiene que estar a la vista
      if (r.top < 0 || r.bottom > vh) {
        window.scrollTo(0, Math.max(0, window.scrollY + (r.top - (r.bottom > vh ? vh * 0.2 : 40))));
        pr = pagina.getBoundingClientRect(); r = el.getBoundingClientRect();
      }
      // Posición natural del elemento dentro de la página (sin el zoom actual)
      var nx = (r.left - pr.left) / z.s, ny = (r.top - pr.top) / z.s, w = r.width / z.s, hh = r.height / z.s;
      if (hh > vh * 0.5) hh = alto();
      var p0x = pr.left - z.x, p0y = pr.top - z.y;
      // Cuánto acercar: lo pequeño se agranda, lo grande se queda casi igual; deja lugar para la tarjeta
      var s = Math.max(1, Math.min(1.55, (vw * 0.62) / w, (vh * 0.5) / hh));
      var lado = w * s < vw * 0.55 && hh * s > vh * 0.42;   // alto y angosto: la tarjeta va al lado
      var cx = lado ? vw * 0.36 : vw / 2;
      var cy = lado ? vh / 2 : Math.min(vh * 0.38, vh - 250 - hh * s / 2);
      cy = Math.max(cy, 24 + hh * s / 2);
      var tx = cx - p0x - s * (nx + w / 2), ty = cy - p0y - s * (ny + hh / 2);
      pagina.style.transform = 'translate(' + tx.toFixed(1) + 'px,' + ty.toFixed(1) + 'px) scale(' + s.toFixed(3) + ')';
      return { left: p0x + tx + s * nx, top: p0y + ty + s * ny, width: w * s, height: hh * s, lado: lado };
    }
    function ponerFoco(r) {
      var m = 8;
      foco.style.left = (r.left - m) + 'px'; foco.style.top = (r.top - m) + 'px';
      foco.style.width = (r.width + 2 * m) + 'px'; foco.style.height = (r.height + 2 * m) + 'px';
      foco.classList.add('on');
    }
    function ponerTarjeta(r) {
      var vw = window.innerWidth, vh = window.innerHeight;
      tarjeta.classList.remove('centro');
      var tw = Math.min(380, vw - 24), th = tarjeta.offsetHeight || 220;
      var x, y;
      if (vw <= 900) {   // celular: abajo, o arriba si lo iluminado está abajo
        tarjeta.style.width = (vw - 24) + 'px'; tarjeta.style.left = '12px';
        var arribaT = r.top + r.height / 2 > vh * 0.55;
        tarjeta.style.top = arribaT ? '12px' : 'auto';
        tarjeta.style.bottom = arribaT ? 'auto' : '12px';
        return;
      }
      if (r.lado) { x = Math.min(vw - tw - 16, r.left + r.width + 28); y = Math.max(16, Math.min(vh - th - 16, r.top + r.height / 2 - th / 2)); }
      else if (vh - (r.top + r.height) >= th + 34) { y = r.top + r.height + 22; x = r.left + r.width / 2 - tw / 2; }
      else if (r.top >= th + 34) { y = r.top - th - 22; x = r.left + r.width / 2 - tw / 2; }
      else if (vw - (r.left + r.width) >= tw + 40) { x = r.left + r.width + 24; y = Math.max(16, Math.min(vh - th - 16, r.top + 40)); }
      else if (r.left >= tw + 40) { x = r.left - tw - 24; y = Math.max(16, Math.min(vh - th - 16, r.top + 40)); }
      else { y = vh - th - 12; x = vw / 2 - tw / 2; }
      x = Math.max(12, Math.min(vw - tw - 12, x));
      tarjeta.style.left = x + 'px'; tarjeta.style.top = y + 'px'; tarjeta.style.width = tw + 'px'; tarjeta.style.bottom = 'auto';
    }

    /* ---------- Contenido de cada parada ---------- */
    function pintar() {
      var p = paradas[k];
      var nFoco = paradas.slice(0, k + 1).filter(function (q) { return !q.centro; }).length;
      kicker.textContent = p.centro ? (p.kicker || '') : 'Recorrido · ' + nFoco + ' de ' + conFoco;
      cuerpo.textContent = '';
      titulo.textContent = p.centro ? p.titulo : p.t;
      if (p.centro) p.cuerpo(cuerpo);
      else cuerpo.appendChild(h('p', { class: 'rc-d', text: p.d }));
      Array.prototype.forEach.call(puntos.children, function (s, i) { s.className = i === k ? 'on' : (i < k ? 'hecho' : ''); });
      atras.hidden = k === 0;
      seguir.textContent = p.seguir || (k === paradas.length - 1 ? 'Empezar' : 'Siguiente →');
      saltar.textContent = p.saltar || 'Saltar';
    }

    function mostrar(n) {
      var ida = n >= k;
      k = Math.max(0, Math.min(paradas.length - 1, n));
      var p = paradas[k];
      clearTimeout(timer);
      if (p.preparar) p.preparar();
      pintar();
      if (p.centro) {
        pagina.style.transform = '';
        foco.classList.remove('on');
        tarjeta.classList.add('centro');
        tarjeta.style.left = tarjeta.style.top = tarjeta.style.width = tarjeta.style.bottom = '';
        velo.classList.add('oscuro');
        titulo.focus({ preventScroll: true });
        return;
      }
      velo.classList.remove('oscuro');
      var el = typeof p.el === 'string' ? document.querySelector(p.el) : p.el;
      if (!visible(el)) {   // esa parte no está en esta página
        if ((ida && k < paradas.length - 1) || (!ida && k > 0)) mostrar(k + (ida ? 1 : -1));
        return;
      }
      tarjeta.classList.add('moviendo');
      var r = enfocar(el);
      ponerFoco(r); ponerTarjeta(r);
      timer = setTimeout(function () {
        var r2 = medir(el); r2.lado = r.lado;
        ponerFoco(r2); ponerTarjeta(r2);
        tarjeta.classList.remove('moviendo');
        titulo.focus({ preventScroll: true });
      }, window.innerWidth <= 900 ? 80 : ESPERA);
    }

    function abrir() {
      if (abierto) return;
      abierto = true;
      foco0 = document.activeElement;
      if (cfg.alAbrir) cfg.alAbrir();
      document.body.appendChild(velo); document.body.appendChild(foco); document.body.appendChild(tarjeta);
      document.documentElement.classList.add('rc-abierto');
      mostrar(0);
    }
    function cerrar(terminado) {
      if (!abierto) return;
      abierto = false;
      clearTimeout(timer);
      try { sessionStorage.setItem(cfg.clave, 'visto'); } catch (e) { /* sin almacenamiento */ }
      pagina.style.transform = '';
      foco.classList.remove('on');
      [velo, foco, tarjeta].forEach(function (x) { x.remove(); });
      document.documentElement.classList.remove('rc-abierto');
      if (foco0 && foco0.focus) foco0.focus({ preventScroll: true });
      if (cfg.alCerrar) cfg.alCerrar(terminado === true);
      window.dispatchEvent(new Event('resize'));
    }

    seguir.addEventListener('click', function () {
      var p = paradas[k];
      if (p.alSeguir && p.alSeguir() === false) return;
      if (k === paradas.length - 1) cerrar(true); else mostrar(k + 1);
    });
    atras.addEventListener('click', function () { mostrar(k - 1); });
    saltar.addEventListener('click', function () { cerrar(false); });
    velo.addEventListener('click', function () { if (k > 0 && k < paradas.length - 1) mostrar(k + 1); });
    document.addEventListener('keydown', function (e) {
      if (!abierto) return;
      if (e.key === 'Escape') { e.preventDefault(); cerrar(false); }
      else if (e.key === 'ArrowRight' || (e.key === 'Enter' && e.target.tagName !== 'BUTTON' && e.target.tagName !== 'A')) {
        e.preventDefault(); e.stopImmediatePropagation(); seguir.click();
      }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); e.stopImmediatePropagation(); if (k > 0) mostrar(k - 1); }
      else if (e.key === 'Tab') {   // el foco del teclado se queda en la tarjeta
        var bts = Array.prototype.filter.call(tarjeta.querySelectorAll('button, a[href]'), function (b) { return !b.hidden; });
        var i = bts.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); bts[bts.length - 1].focus(); }
        else if (!e.shiftKey && i === bts.length - 1) { e.preventDefault(); bts[0].focus(); }
      }
    }, true);
    window.addEventListener('resize', function () {
      if (!abierto || paradas[k].centro) return;
      clearTimeout(rTimer); rTimer = setTimeout(function () { mostrar(k); }, 150);
    });

    var api = { abrir: abrir, cerrar: cerrar };
    // Se abre por defecto cada vez que se entra (pedido del 04-12); solo no se repite al recargar en la misma pestaña
    var visto = null;
    try { visto = sessionStorage.getItem(cfg.clave); } catch (e) { /* sin almacenamiento */ }
    // En las plantillas no se abre solo (10-12): primero se ve el video «¿Qué hago y cómo lo subo?».
    if ((!visto && !cfg.manual) || /[?&]recorrido\b/.test(location.search)) setTimeout(abrir, 350);
    return api;
  }

  /* Una ruta en pasos numerados, para las tarjetas del medio */
  function rutaVisual(items, clase) {
    return h('ol', { class: 'rc-ruta' + (clase ? ' ' + clase : '') }, items.map(function (it) {
      return h('li', { class: it.c || '' }, [h('span', { class: 'rc-n', text: it.n }), h('span', {}, [h('b', { text: it.t }), it.d ? h('small', { text: it.d }) : null])]);
    }));
  }

  /* =====================================================================
     Portada: las plantillas de las actividades del aula
     ===================================================================== */
  function recorridoPortada() {
    var main = document.querySelector('main.indice');
    if (!main) return;
    // Dos paradas (pedido del 04-12: más sencillo y sin empujar a la primera actividad): qué es esto y dónde están las 8
    var R = crearRecorrido({
      clave: 'plantillas-recorrido-portada',
      pagina: main,
      paradas: [
        { centro: true, kicker: 'Cómo funciona esta página', titulo: 'Tus actividades del aula, listas para entregar',
          seguir: 'Siguiente →', saltar: 'Ya la conozco',
          cuerpo: function (c) {
            c.appendChild(h('p', { class: 'rc-d' }, ['Cada tema del aula Moodle tiene una ', h('b', { text: 'práctica evaluada' }),
              '. Aquí la desarrollas paso a paso y la descargas para subirla allá.']));
            c.appendChild(rutaVisual([
              { n: '1', t: 'Abre la de tu tema' }, { n: '2', t: 'Complétala aquí' },
              { n: '3', t: 'Descárgala' }, { n: '4', t: 'Súbela al aula Moodle', c: 'rc-fin' }
            ], 'rc-compacta'));
          } },
        { el: '#actividades', t: 'Elige la de tu tema', seguir: 'Ver las actividades',
          d: 'Son las 7 prácticas del aula: 4 del módulo 4 y 3 del módulo 5. Toca la que te toca.' }
      ]
    });
  }

  /* =====================================================================
     Cada plantilla: el paso a paso (usa window.GUIA de guia.js)
     ===================================================================== */
  function recorridoPlantilla() {
    var G = window.GUIA;
    if (!G || window.RECORRIDO) return;
    var pasosRuta = G.pasos.filter(function (p) { return !p.inicio && !p.final; });
    var pasoAntes = 0;
    function en(n) { return function () { if (G.actual() !== n) G.ir(n); }; }

    window.RECORRIDO = crearRecorrido({
      clave: 'plantillas-recorrido-' + G.id, manual: true,
      pagina: document.querySelector('.pagina'),
      alAbrir: function () { pasoAntes = G.actual(); },
      alCerrar: function (terminado) { G.ir(terminado ? 0 : pasoAntes); },
      paradas: [
        // Cuatro paradas (pedido del 04-12: más sencillo y expedito)
        { centro: true, kicker: 'Cómo funciona esta plantilla', titulo: G.entrega.titulo, seguir: 'Siguiente →', saltar: 'Ya la conozco',
          cuerpo: function (c) {
            c.appendChild(rutaVisual(pasosRuta.map(function (s, i) { return { n: String(i + 1), t: s.t }; })
              .concat([{ n: '↓', t: 'Descargas y subes al aula', c: 'rc-fin' }]), 'rc-compacta'));
            c.appendChild(h('p', { class: 'rc-nota', text: 'Unos ' + G.minutos + ' minutos. Se guarda solo en este navegador.' }));
          } },
        { preparar: en(1), el: '.g-panel', t: 'Qué haces', d: 'Cada paso dice qué hacer, cuándo está listo y, si usas IA, trae el prompt para copiar.' },
        { preparar: en(1), el: '.g-escenario .parte.g-activo', t: 'Aquí escribes', d: 'En gris ves un ejemplo ficticio. Lo que escribes se guarda solo.' },
        { preparar: en(1), el: '.g-nav', t: 'Avanza o pide ayuda', seguir: 'Empezar',
          d: '«Siguiente» pasa al paso que sigue. ¿Dudas? «?» explica qué hacer en el paso que estás viendo, con un ejemplo.' }
      ]
    });
  }

  function arrancar() {
    if (document.querySelector('main.indice')) recorridoPortada();
    else if (window.GUIA) recorridoPlantilla();
    else document.addEventListener('guia-lista', recorridoPlantilla);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arrancar);
  else arrancar();
})();
