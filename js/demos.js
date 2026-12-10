/* Demostraciones «Por dentro» en pixel art con EMPO (10-12-2026).
   Pedido: «más detalladas las partes animadas: con difusión, píxeles que se convierten en algo reconocible… EMPO»;
   «los esquemas no me gustaron todos iguales»; «hay mucha info compitiendo».
   Cada lámina tiene una sola escena grande que cambia con el paso activo (data-s del .esq):
   - dif: el ruido se vuelve EMPO en 50 pasos, de lo grueso a lo fino (como la difusión real).
   - voz: el texto se normaliza, se marcan sílabas, se dibuja el espectrograma y sale la onda; EMPO mueve la boca.
   - vid: EMPO salta cuadro a cuadro, un cuadro sale de otro color (parpadeo), clips cortos y montaje. */
(function () {
  'use strict';
  var exportar = /[?&]export\b/.test(location.search);
  var quieto = exportar || window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var cvs = [].slice.call(document.querySelectorAll('.demo-cv'));
  if (!cvs.length) return;

  /* ---------- EMPO en pixel art (32 × 32), generado ---------- */
  var N = 32;
  function hex(h) { return [parseInt(h.substr(1, 2), 16), parseInt(h.substr(3, 2), 16), parseInt(h.substr(5, 2), 16)]; }
  var FONDO = hex('#16336b'), BLANCO = hex('#f3f5fa'), SOMBRA = hex('#b9c1d2'), LINEA = hex('#232838'), VISOR = hex('#0a0c13'),
      MAG = hex('#ff3c8c'), OJO = hex('#ffffff'), VERDE = hex('#7cff4a');
  function sprite(boca) {
    var c = (N - 1) / 2, r = N * 0.45, px = [];
    for (var y = 0; y < N; y++) for (var x = 0; x < N; x++) {
      var d = Math.hypot(x - c, y - c), col = null;
      if (d <= r) {
        col = ((x - c) + (y - c) > r * 0.55) ? SOMBRA : BLANCO;
        if (d > r - 1) col = LINEA;
        if (Math.abs(x - c) < r * 0.32 && (y === Math.round(c - r * 0.8) || y === Math.round(c + r * 0.82))) col = MAG;
        var vx = Math.abs(x - c), vy = Math.abs(y - c + 0.5);
        if (vy <= r * 0.36 && vx <= r * 0.78 && !(vx > r * 0.66 && vy > r * 0.26)) {
          col = VISOR;
          [-1, 1].forEach(function (lado) {
            var ex = c + lado * r * 0.36, ey = c - 0.5, rr = r * 0.24, de = Math.hypot(x - ex, y - ey);
            if (Math.abs(de - rr) < 0.75 && !(x > ex + rr * 0.2 && Math.abs(y - ey) < rr * 0.55)) col = OJO;
          });
          if (y >= Math.round(c - 1.5) && y <= Math.round(c - 0.5) && x >= Math.round(c + r * 0.6) && x <= Math.round(c + r * 0.74)) col = MAG;
          if (boca && y === Math.round(c + r * 0.25) && Math.abs(x - c) <= boca) col = MAG;
        }
      }
      px.push(col || FONDO);
    }
    return px;
  }
  var EMPO = sprite(0);

  function grilla(x, px, ox, oy, lado, n, sinFondo) {
    var k = lado / n;
    for (var i = 0; i < n * n; i++) {
      var c = px[i]; if (sinFondo && c === FONDO) continue; x.fillStyle = 'rgb(' + (c[0] | 0) + ',' + (c[1] | 0) + ',' + (c[2] | 0) + ')';
      x.fillRect(ox + (i % n) * k, oy + Math.floor(i / n) * k, Math.ceil(k), Math.ceil(k));
    }
  }
  function txt(x, t, X, Y, tam, col, al, peso) {
    x.font = (peso || 700) + ' ' + tam + 'px Montserrat, system-ui, sans-serif'; x.fillStyle = col || '#fff'; x.textAlign = al || 'center'; x.fillText(t, X, Y);
  }
  function caja(x, X, Y, W, H, r, fondo, borde) {
    x.beginPath(); x.roundRect(X, Y, W, H, r); if (fondo) { x.fillStyle = fondo; x.fill(); } if (borde) { x.strokeStyle = borde; x.lineWidth = 2; x.stroke(); }
  }

  /* ---------- 1 · Difusión: del ruido a EMPO ---------- */
  var semilla = [];
  for (var i = 0; i < N * N; i++) semilla.push([Math.random() * 255, Math.random() * 255, Math.random() * 255]);
  function difundido(paso, t) {
    // de lo grueso a lo fino: primero bloques grandes con el color promedio, después el detalle; el ruido baja con los pasos
    var lim = paso / 50, B = Math.max(1, Math.round(8 * Math.pow(1 - lim, 1.6))), amp = Math.pow(1 - lim, 1.2), out = [];
    for (var y = 0; y < N; y++) for (var x = 0; x < N; x++) {
      var bx = Math.floor(x / B) * B, by = Math.floor(y / B) * B, s = [0, 0, 0], n = 0;
      for (var yy = by; yy < Math.min(N, by + B); yy++) for (var xx = bx; xx < Math.min(N, bx + B); xx++) { var c = EMPO[yy * N + xx]; s[0] += c[0]; s[1] += c[1]; s[2] += c[2]; n++; }
      var z = semilla[(y * N + x + Math.floor(t * 12) * 7) % (N * N)];
      out.push([0, 1, 2].map(function (k) { return s[k] / n * (1 - amp) + z[k] * amp; }));
    }
    return out;
  }
  function dif(x, w, h, t, s, st) {
    if (st.s !== s) { st.s = s; st.t0 = t; }
    var dt = t - st.t0, paso = s === 0 ? 0 : s === 1 ? 1 : s === 2 ? Math.min(50, Math.floor((dt % 7) * 9)) : 50;
    var lado = Math.min(h * 0.78, w * 0.62), ox = (w - lado) / 2, oy = h * 0.1;
    var px = s === 3 ? EMPO : difundido(paso, quieto ? 0 : t);
    x.save(); x.shadowColor = 'rgba(255,60,140,.35)'; x.shadowBlur = 40; x.fillStyle = '#000'; x.fillRect(ox, oy, lado, lado); x.restore();
    grilla(x, px, ox, oy, lado, N);
    // rótulo del paso, grande
    var et = s === 0 ? 'Paso 0 · solo ruido' : s === 1 ? 'El prompt guía' : s === 2 ? 'Paso ' + paso + ' de 50' : '¡EMPO!';
    txt(x, et, w / 2, oy + lado + h * 0.075, h * 0.045, s === 3 ? '#ff7ab0' : '#fff');
    if (s === 1) { // el prompt entra escribiéndose sobre el ruido
      var p = '«EMPO en pixel art, fondo azul»', n = quieto ? p.length : Math.min(p.length, Math.floor(dt * 18));
      caja(x, w / 2 - lado * 0.48, oy + lado * 0.42, lado * 0.96, h * 0.09, 14, 'rgba(5,11,23,.86)', 'rgba(255,60,140,.8)');
      txt(x, p.slice(0, n), w / 2, oy + lado * 0.42 + h * 0.06, h * 0.036, '#fff', 'center', 600);
    }
    // miniaturas: 4 momentos del mismo proceso
    if (s >= 2) {
      var ms = [5, 15, 30, 50], tl = h * 0.12, gap = 10, tot = ms.length * tl + (ms.length - 1) * gap, mx = w - tot - 12;
      ms.forEach(function (m, k) {
        var mxk = ox + lado + 24, myk = oy + k * (tl + gap);
        if (mxk + tl > w) return;
        grilla(x, m === 50 ? EMPO : difundido(m, 0), mxk, myk, tl, N);
        x.globalAlpha = paso >= m ? 1 : 0.25; x.strokeStyle = '#ff3c8c'; x.lineWidth = paso >= m && s === 2 ? 2 : 0; if (x.lineWidth) x.strokeRect(mxk, myk, tl, tl); x.globalAlpha = 1;
        txt(x, m + '', mxk + tl + 8, myk + tl * 0.6, h * 0.03, '#c9d5e6', 'left', 600);
      });
    }
    // barra de progreso
    var by = oy + lado + h * 0.1;
    x.fillStyle = 'rgba(255,255,255,.12)'; x.fillRect(ox, by, lado, 6);
    x.fillStyle = '#ff3c8c'; x.fillRect(ox, by, lado * paso / 50, 6);
  }

  /* ---------- 2 · Voz: del texto a la onda ---------- */
  function voz(x, w, h, t, s, st) {
    if (st.s !== s) { st.s = s; st.t0 = t; }
    var dt = quieto ? 9 : t - st.t0, cx = w / 2;
    // EMPO a la izquierda, con boca que se mueve en el paso 4
    var lado = h * 0.3, ex = w * 0.05, ey = h * 0.06;
    var boca = s === 3 ? Math.round(Math.abs(Math.sin(t * 10)) * 3) : 0;
    grilla(x, sprite(boca), ex, ey, lado, N, true);
    var zx = ex + lado + w * 0.04, zw = w - zx - w * 0.04;
    if (s === 0) {
      caja(x, zx, ey + lado * 0.1, zw, lado * 0.8, 20, 'rgba(255,255,255,.06)', 'rgba(90,175,255,.5)');
      txt(x, 'Reunión a las 16:00 con el Dpto.', zx + zw / 2, ey + lado * 0.58, h * 0.042, '#fff');
      var a = Math.min(1, dt / 1.2);
      txt(x, '↓', cx + w * 0.1, h * 0.5, h * 0.07, 'rgba(255,60,140,' + a + ')');
      caja(x, zx, h * 0.58, zw, lado * 0.8, 20, 'rgba(255,60,140,' + (0.12 * a) + ')', 'rgba(255,60,140,' + a + ')');
      x.globalAlpha = a; txt(x, 'Reunión a las dieciséis horas', zx + zw / 2, h * 0.58 + lado * 0.36, h * 0.04, '#fff');
      txt(x, 'con el departamento', zx + zw / 2, h * 0.58 + lado * 0.66, h * 0.04, '#fff'); x.globalAlpha = 1;
      return;
    }
    if (s === 1) {
      var sil = ['re', 'u', 'NIÓN', 'a', 'las', 'die', 'ci', 'SÉIS', 'HO', 'ras', '‖'], k = Math.floor(dt * 3) % (sil.length + 2);
      // se miden las sílabas y se reparten con aire entre ellas
      var tam = h * 0.05, sep = tam * 0.55, anchos;
      do {
        x.font = '800 ' + tam + 'px Montserrat, system-ui, sans-serif';
        anchos = sil.map(function (sl) { return x.measureText(sl).width; });
        var total = anchos.reduce(function (a, b) { return a + b; }, 0) + sep * (sil.length - 1);
        if (total > zw) { tam *= 0.92; sep = tam * 0.55; }
      } while (total > zw && tam > 8);
      var px0 = zx + (zw - total) / 2;
      sil.forEach(function (sl, i) {
        var on = i === k, ac = sl === sl.toUpperCase() && sl !== '‖';
        txt(x, sl, px0 + anchos[i] / 2, ey + lado * 0.6, tam, on ? '#ff7ab0' : ac ? '#fff' : '#9fb0c8', 'center', ac ? 800 : 600);
        if (on) { x.fillStyle = '#ff3c8c'; x.fillRect(px0, ey + lado * 0.6 + tam * 0.3, anchos[i], 4); }
        px0 += anchos[i] + sep;
      });
      x.strokeStyle = 'rgba(90,175,255,.9)'; x.lineWidth = 4; x.beginPath();
      for (var j = 0; j <= 60; j++) {
        var px = zx + zw * j / 60, ac2 = [2, 7, 8].map(function (q) { return Math.exp(-Math.pow((j / 60 * sil.length - q - 0.5) * 1.4, 2)); });
        var py = h * 0.78 - (ac2[0] + ac2[1] + ac2[2]) * h * 0.18 + (j / 60) * h * 0.06;
        j ? x.lineTo(px, py) : x.moveTo(px, py);
      }
      x.stroke();
      txt(x, 'la entonación sube en el acento y baja al final', cx, h * 0.95, h * 0.032, '#c9d5e6', 'center', 500);
      return;
    }
    if (s === 2) {
      var cols = 44, fil = 26, gx = w * 0.06, gw = w * 0.88, gy = h * 0.42, gh = h * 0.46, cw = gw / cols, ch = gh / fil;
      var hasta = Math.min(cols, Math.floor(dt * 14));
      for (var c = 0; c < hasta; c++) for (var f = 0; f < fil; f++) {
        var v = Math.max(0, 0.55 + 0.45 * Math.sin(c * 0.55) * Math.cos(f * 0.35) - Math.abs(f - 5 - 3 * Math.sin(c * 0.3)) / 11);
        v *= (c % 11 === 10 ? 0.1 : 1);
        x.fillStyle = 'rgba(' + Math.round(40 + v * 215) + ',' + Math.round(50 + v * 40) + ',' + Math.round(120 + v * 60) + ',' + (0.2 + v * 0.8) + ')';
        x.fillRect(gx + c * cw, gy + gh - (f + 1) * ch, cw - 1, ch - 1);
      }
      x.fillStyle = '#fff'; x.fillRect(gx + hasta * cw, gy, 2, gh);
      txt(x, 'tiempo →', gx + gw, gy + gh + h * 0.05, h * 0.03, '#c9d5e6', 'right', 600);
      txt(x, 'El modelo dibuja el sonido como un mapa', zx + zw / 2, ey + lado * 0.55, h * 0.04, '#fff');
      return;
    }
    // 4 · la onda
    x.strokeStyle = '#ff3c8c'; x.lineWidth = 3; x.beginPath();
    var ox2 = w * 0.06, ow = w * 0.88, oy2 = h * 0.66;
    for (var q = 0; q <= 240; q++) {
      var amp = Math.sin(q * 0.8 + t * 14) * (0.35 + 0.65 * Math.abs(Math.sin(q * 0.035 + t * 1.3)));
      var yy = oy2 + amp * h * 0.2; q ? x.lineTo(ox2 + ow * q / 240, yy) : x.moveTo(ox2 + ow * q / 240, yy);
    }
    x.stroke();
    txt(x, '«Reunión a las dieciséis horas…»', zx + zw / 2, ey + lado * 0.45, h * 0.042, '#fff');
    txt(x, '24 000 muestras por segundo', zx + zw / 2, ey + lado * 0.75, h * 0.032, '#c9d5e6', 'center', 500);
  }

  /* ---------- 3 · Video: EMPO cuadro a cuadro ---------- */
  var ESCENAS = ['#16336b', '#4a1942', '#0f4c3a', '#5a3a10', '#16336b', '#3a1f6b', '#0f3f5c'];
  function conFondo(px, col) { var f = hex(col); return px.map(function (c) { return c === FONDO ? f : c; }); }
  function malo(px) { return px.map(function (c) { return c === MAG ? VERDE : c; }); }
  function vid(x, w, h, t, s, st) {
    if (st.s !== s) { st.s = s; st.t0 = t; }
    var dt = quieto ? 2 : t - st.t0, fps = 8, fr = Math.floor(dt * fps) % 12;
    var lado = h * 0.5, ox = w / 2 - lado / 2, oy = h * 0.06;
    var salto = Math.abs(Math.sin(fr / 12 * Math.PI * 2)) * lado * 0.18;
    var escena = s === 3 ? Math.floor(dt / 1.4) % ESCENAS.length : 0;
    var px = conFondo(s === 1 && fr === 7 ? malo(EMPO) : EMPO, ESCENAS[escena]);
    // cuadro grande: fondo + EMPO que salta (dibujado en una grilla más chica dentro del cuadro)
    x.fillStyle = ESCENAS[escena]; x.fillRect(ox, oy, lado, lado);
    grilla(x, px, ox + lado * 0.15, oy + lado * 0.2 - salto, lado * 0.7, N);
    x.strokeStyle = s === 1 && fr === 7 ? '#7cff4a' : 'rgba(255,255,255,.25)'; x.lineWidth = 3; x.strokeRect(ox, oy, lado, lado);
    txt(x, s === 3 ? 'Escena ' + (escena + 1) + ' de 7' : 'Cuadro ' + (fr + 1) + ' de 24', ox + lado + 16, oy + 28, h * 0.035, '#fff', 'left');
    if (s === 1 && fr === 7) txt(x, '¡Parpadeo!', ox + lado + 16, oy + 70, h * 0.045, '#7cff4a', 'left', 800);
    // tira de cuadros o línea de tiempo
    var ty = oy + lado + h * 0.07, tw = w * 0.9, tx = w * 0.05;
    if (s <= 1) {
      var n = 12, fw = tw / n;
      for (var k = 0; k < n; k++) {
        var mal = s === 1 && k === 7, sk = Math.abs(Math.sin(k / 12 * Math.PI * 2)) * fw * 0.18;
        x.fillStyle = '#0d1a33'; x.fillRect(tx + k * fw + 3, ty, fw - 6, fw - 6);
        grilla(x, mal ? malo(EMPO) : EMPO, tx + k * fw + 3 + fw * 0.12, ty + fw * 0.14 - sk, fw * 0.62, N);
        x.strokeStyle = k === fr ? '#ff3c8c' : mal ? '#7cff4a' : 'rgba(255,255,255,.18)'; x.lineWidth = k === fr || mal ? 3 : 1;
        x.strokeRect(tx + k * fw + 3, ty, fw - 6, fw - 6);
      }
      txt(x, s === 0 ? 'Cada segundo son 24 imágenes como estas' : 'Un cuadro distinto basta para que el video «parpadee»', w / 2, ty + fw + h * 0.05, h * 0.034, '#dfe8f5', 'center', 600);
      return;
    }
    var bh = h * 0.08;
    x.fillStyle = 'rgba(255,255,255,.08)'; x.fillRect(tx, ty, tw, bh);
    var nclips = s === 2 ? Math.min(7, 1 + Math.floor(dt / 0.9) % 8) : 7, cw = tw / 7;
    for (var c = 0; c < nclips; c++) {
      x.fillStyle = ESCENAS[c]; x.fillRect(tx + c * cw + 3, ty + 3, cw - 6, bh - 6);
      txt(x, '8 s', tx + c * cw + cw / 2, ty + bh * 0.65, h * 0.028, '#fff', 'center', 700);
    }
    if (s === 3) { var ph = tx + ((dt / 9.8) % 1) * tw; x.fillStyle = '#ff3c8c'; x.fillRect(ph - 1, ty - 10, 3, bh + 20); }
    txt(x, '0 s', tx, ty + bh + h * 0.045, h * 0.028, '#c9d5e6', 'left', 600);
    txt(x, '60 s', tx + tw, ty + bh + h * 0.045, h * 0.028, '#c9d5e6', 'right', 600);
    txt(x, s === 2 ? 'Cada clip se genera aparte: unos 8 segundos' : 'Siete clips cortos, montados, son un video de un minuto', w / 2, ty + bh + h * 0.11, h * 0.034, '#dfe8f5', 'center', 600);
  }

  var DIB = { dif: dif, voz: voz, vid: vid }, ST = cvs.map(function () { return {}; });
  function ajustar(c) {
    var dpr = Math.min(2, window.devicePixelRatio || 1), w = Math.round(c.clientWidth * dpr), h = Math.round(c.clientHeight * dpr);
    if (w && h && (c.width !== w || c.height !== h)) { c.width = w; c.height = h; }
  }
  function cuadro(ms) {
    var t = ms / 1000;
    cvs.forEach(function (c, i) {
      var sl = c.closest('.slide'); if (!exportar && !(sl && sl.classList.contains('activa'))) return;
      ajustar(c); if (!c.width) return;
      var x = c.getContext('2d'), e = c.closest('.esq'); x.clearRect(0, 0, c.width, c.height); x.imageSmoothingEnabled = false;
      DIB[c.dataset.demo](x, c.width, c.height, quieto ? 2 : t, e ? Number(e.dataset.s || 0) : 0, ST[i]);
    });
    if (!quieto) requestAnimationFrame(cuadro);
  }
  if (quieto) {
    window.addEventListener('load', function () { setTimeout(function () { cuadro(2000); }, 300); });
    document.addEventListener('click', function () { setTimeout(function () { cuadro(2000); }, 60); });
  } else requestAnimationFrame(cuadro);
})();
