/* Monitores de los diagramas de flujo (datos/flujos.py · 10-12-2026).
   Cada canvas .fl-mon dibuja lo que «se ve» en el paso activo del esquema (data-s del .esq).
   Corre solo en la lámina activa; con ?export queda un cuadro quieto. */
(function () {
  'use strict';
  var exportar = /[?&]export\b/.test(location.search);
  var quieto = exportar || window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FU = [255, 60, 140], CE = [90, 175, 255];
  function rgba(c, a) { return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')'; }
  var foto = new Image(); foto.src = 'img/tema-imagenes.jpg';

  function ajustar(c) {
    var r = c.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1);
    var s = c.closest('.escenario'); var esc = s ? (r.width / (c.offsetWidth || r.width)) : 1;
    var w = Math.max(60, Math.round((c.offsetWidth || r.width / esc) * dpr)), h = Math.max(60, Math.round((c.offsetHeight || r.height / esc) * dpr));
    if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
    return dpr;
  }
  function estado(c) { var e = c.closest('.esq'); return e ? Number(e.dataset.s || 0) : 0; }
  function texto(x, t, px, py, tam, col, alin) {
    x.font = '700 ' + tam + 'px Montserrat, system-ui, sans-serif'; x.fillStyle = col || '#fff'; x.textAlign = alin || 'center'; x.fillText(t, px, py);
  }

  /* ---------- imagen: de la estática a la foto ---------- */
  var ruido = document.createElement('canvas'); ruido.width = 96; ruido.height = 96;
  function pintarRuido() {
    var r = ruido.getContext('2d'), d = r.createImageData(96, 96);
    for (var i = 0; i < d.data.length; i += 4) { var v = Math.random() * 255; d.data[i] = v; d.data[i + 1] = v * .85; d.data[i + 2] = v; d.data[i + 3] = 255; }
    r.putImageData(d, 0, 0);
  }
  function dif(x, w, h, t, s, dpr, st) {
    // progreso continuo dentro del paso 2 (el bucle de 50)
    if (st.s !== s) { st.s = s; st.t0 = t; }
    var dt = t - st.t0, paso = s === 0 ? 0 : s === 1 ? 1 : s === 2 ? Math.min(50, 1 + Math.floor(dt * 9) % 50) : 50;
    var lim = paso / 50;
    var lado = Math.min(w, h * .78), px = (w - lado) / 2, py = 8 * dpr;
    x.save(); x.beginPath(); x.roundRect(px, py, lado, lado, 12 * dpr); x.clip();
    if (foto.complete && foto.naturalWidth) {
      var fw = foto.naturalWidth, fh = foto.naturalHeight, ss = Math.min(fw, fh);
      x.filter = 'blur(' + ((1 - lim) * 18 * dpr).toFixed(1) + 'px) saturate(' + (0.3 + lim * .9).toFixed(2) + ')';
      x.drawImage(foto, (fw - ss) / 2, (fh - ss) / 2, ss, ss, px, py, lado, lado); x.filter = 'none';
    }
    if (!quieto && (Math.floor(t * 10) !== st.r)) { st.r = Math.floor(t * 10); pintarRuido(); }
    x.globalAlpha = Math.pow(1 - lim, 1.3); x.imageSmoothingEnabled = false; x.drawImage(ruido, px, py, lado, lado); x.globalAlpha = 1;
    x.restore();
    var y = py + lado + 26 * dpr;
    texto(x, s === 0 ? 'Solo estática' : s === 1 ? 'El prompt guía' : s === 2 ? 'Paso ' + paso + ' de 50' : 'Imagen lista', w / 2, y, 17 * dpr);
    // barra de pasos
    var bw = lado, bx = px, by = y + 14 * dpr;
    x.fillStyle = 'rgba(255,255,255,.12)'; x.fillRect(bx, by, bw, 6 * dpr);
    x.fillStyle = rgba(FU, 1); x.fillRect(bx, by, bw * lim, 6 * dpr);
  }

  /* ---------- voz: texto → espectrograma → onda ---------- */
  function voz(x, w, h, t, s, dpr) {
    var m = 10 * dpr;
    if (s <= 1) {
      var lin = s === 0 ? ['«a las 16:00»', '↓', '«a las dieciséis', 'horas»'] : ['re · u · NIÓN', 'die · ci · SÉIS', 'HO · ras  ‖'];
      lin.forEach(function (l, i) { texto(x, l, w / 2, h * .28 + i * 34 * dpr, (l === '↓' ? 22 : 18) * dpr, i === 1 && s === 0 ? rgba(FU, 1) : '#fff'); });
      if (s === 1) { // curva de entonación
        x.strokeStyle = rgba(CE, .9); x.lineWidth = 3 * dpr; x.beginPath();
        for (var k = 0; k <= 40; k++) { var px = m + (w - 2 * m) * k / 40, py = h * .82 - Math.sin(k / 40 * Math.PI * 2.2 + 0.4) * 26 * dpr * (1 - k / 60); k ? x.lineTo(px, py) : x.moveTo(px, py); }
        x.stroke();
      }
      return;
    }
    if (s === 2) { // espectrograma que se va dibujando
      var cols = 30, fil = 22, cw = (w - 2 * m) / cols, ch = (h * .8) / fil, hasta = quieto ? cols : Math.floor((t * 12) % (cols + 8));
      for (var c = 0; c < Math.min(cols, hasta); c++) for (var f = 0; f < fil; f++) {
        var v = Math.max(0, Math.sin(c * .7 + f * .5) * .5 + .5 - Math.abs(f - 6 - Math.sin(c * .4) * 3) / 14);
        x.fillStyle = 'rgba(' + Math.round(60 + v * 195) + ',' + Math.round(70 + v * 20) + ',' + Math.round(150 + v * 40) + ',' + (.15 + v * .85) + ')';
        x.fillRect(m + c * cw, h * .85 - (f + 1) * ch, cw - 1, ch - 1);
      }
      texto(x, 'tiempo →', w - m, h * .95, 13 * dpr, '#b8c6da', 'right');
      return;
    }
    // onda
    x.strokeStyle = rgba(FU, 1); x.lineWidth = 2 * dpr; x.beginPath();
    for (var i = 0; i < 160; i++) {
      var px2 = m + (w - 2 * m) * i / 160, a = Math.sin(i * .9 + t * 8) * Math.sin(i * .07 + t) * (0.4 + 0.6 * Math.abs(Math.sin(i * .045)));
      var py2 = h * .45 + a * h * .3; i ? x.lineTo(px2, py2) : x.moveTo(px2, py2);
    }
    x.stroke();
    texto(x, '24 000 muestras por segundo', w / 2, h * .9, 14 * dpr, '#e6eef9');
  }

  /* ---------- video: cuadros, coherencia, clips y montaje ---------- */
  function vid(x, w, h, t, s, dpr) {
    var m = 10 * dpr;
    if (s <= 1) {
      var n = 6, fw = (w - 2 * m - (n - 1) * 6 * dpr) / n, fh = fw * 1.4, fy = (h - fh) / 2 - 24 * dpr;
      for (var k = 0; k < n; k++) {
        var fx = m + k * (fw + 6 * dpr), mal = s === 1 && k === 4, act = Math.floor(t * 6) % n === k;
        x.fillStyle = act ? '#1b2c4e' : '#0e1a30'; x.strokeStyle = mal ? rgba(FU, 1) : rgba(CE, .6); x.lineWidth = 2 * dpr;
        x.beginPath(); x.roundRect(fx, fy, fw, fh, 5 * dpr); x.fill(); x.stroke();
        // persona: cabeza y cuerpo; en el cuadro malo la ropa cambia de color
        x.fillStyle = '#e6eef9'; x.beginPath(); x.arc(fx + fw / 2, fy + fh * .32, fw * .17, 0, 6.28); x.fill();
        x.fillStyle = mal ? '#f2b705' : rgba(CE, 1); x.beginPath(); x.roundRect(fx + fw * .25, fy + fh * .5, fw * .5, fh * .4, 4 * dpr); x.fill();
      }
      texto(x, s === 0 ? '24 cuadros por segundo' : 'El 5.º cambió de ropa: «parpadea»', w / 2, fy + fh + 34 * dpr, 15 * dpr, s === 1 ? rgba(FU, 1) : '#fff');
      return;
    }
    var bx = m, bw = w - 2 * m, by = h * .4, bh = 30 * dpr;
    x.fillStyle = 'rgba(255,255,255,.08)'; x.fillRect(bx, by, bw, bh);
    var clips = s === 2 ? Math.min(7, 1 + Math.floor((quieto ? 99 : t) * 1.2) % 8) : 7, cw = bw / 7.5;
    var col = [CE, FU, CE, FU, CE, FU, CE];
    for (var c = 0; c < clips; c++) { x.fillStyle = rgba(col[c], s === 3 ? .9 : .65); x.fillRect(bx + c * cw + 2, by + 2, cw - 4, bh - 4); }
    texto(x, '0 s', bx, by + bh + 22 * dpr, 13 * dpr, '#b8c6da', 'left');
    texto(x, '60 s', bx + bw, by + bh + 22 * dpr, 13 * dpr, '#b8c6da', 'right');
    texto(x, s === 2 ? 'Clip ' + clips + ' de 7 · ~8 s cada uno' : '7 clips cortos = 1 video', w / 2, h * .75, 16 * dpr);
    if (s === 3) { var ph = bx + ((t * .25) % 1) * bw * (7 / 7.5); x.fillStyle = '#fff'; x.fillRect(ph, by - 8 * dpr, 2 * dpr, bh + 16 * dpr); }
  }

  /* ---------- clonación: la onda manda, la boca sigue ---------- */
  function clon(x, w, h, t, s, dpr) {
    var cx = h * .55, cy = h * .5, r = h * .38;
    x.fillStyle = '#13213d'; x.beginPath(); x.arc(cx, cy, r, 0, 6.28); x.fill();
    x.strokeStyle = rgba(CE, .7); x.lineWidth = 2 * dpr; x.stroke();
    var a = Math.abs(Math.sin(t * 9) * Math.sin(t * 2.3));
    x.fillStyle = '#e6eef9';
    x.beginPath(); x.arc(cx - r * .35, cy - r * .2, r * .08, 0, 6.28); x.arc(cx + r * .35, cy - r * .2, r * .08, 0, 6.28); x.fill();
    x.fillStyle = rgba(FU, 1); x.beginPath(); x.ellipse(cx, cy + r * .35, r * .32, r * (.04 + a * .2), 0, 0, 6.28); x.fill();
    var ox = cx + r + 20 * dpr, ow = w - ox - 10 * dpr, n = 40;
    for (var i = 0; i < n; i++) {
      var v = Math.abs(Math.sin(i * .5 + t * 9) * Math.sin(i * .13 + t * 2.3));
      var bh = 6 * dpr + v * h * .55, bx = ox + i * ow / n;
      x.fillStyle = i === Math.floor(n / 2) ? rgba(FU, 1) : rgba(CE, .75);
      x.fillRect(bx, cy - bh / 2, ow / n - 2, bh);
    }
  }

  var DIB = { dif: dif, voz: voz, vid: vid, clon: clon };
  var mons = [].slice.call(document.querySelectorAll('.fl-mon'));
  if (!mons.length) return;
  pintarRuido();
  var st = mons.map(function () { return {}; });
  function cuadro(ms) {
    var t = ms / 1000;
    mons.forEach(function (c, i) {
      var sl = c.closest('.slide'); if (!exportar && !(sl && sl.classList.contains('activa'))) return;
      var dpr = ajustar(c), x = c.getContext('2d');
      x.clearRect(0, 0, c.width, c.height);
      DIB[c.dataset.mon](x, c.width, c.height, quieto ? 3 : t, estado(c), dpr, st[i]);
    });
    if (!quieto) requestAnimationFrame(cuadro);
  }
  if (quieto) { window.addEventListener('load', function () { setTimeout(function () { cuadro(3000); }, 300); }); document.addEventListener('click', function () { setTimeout(function () { cuadro(3000); }, 50); }); }
  else requestAnimationFrame(cuadro);
})();
