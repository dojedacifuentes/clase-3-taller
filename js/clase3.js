/* Taller 3 · segunda vuelta (09-12-2026): animación de las portadillas, láminas «Por dentro» y simulador del flujo.
   Todo corre solo en la lámina activa; con ?export las piezas quedan quietas. */
(function () {
  'use strict';
  var exportar = /[?&]export\b/.test(location.search);
  var quieto = exportar || window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function activa(el) { var s = el.closest('.slide'); return s && s.classList.contains('activa'); }

  /* ---------------- Láminas «Por dentro»: pasos que se abren al hacer clic ---------------- */
  function marcarPaso(sec, k) {
    sec.querySelectorAll('.tec-paso').forEach(function (b) {
      var es = Number(b.dataset.k) === k;
      b.classList.toggle('activo', es); b.setAttribute('aria-pressed', String(es));
      if (es) b.classList.add('visto');
    });
    sec.querySelectorAll('.tec-det').forEach(function (p) { p.hidden = Number(p.dataset.k) !== k; });
    var esq = sec.querySelector('.esq'); if (esq) esq.dataset.s = String(k);
    var dif = sec.querySelector('.vis-dif');
    if (dif) {
      var ruido = [1, .82, .4, 0][k], desenfoque = [24, 14, 4, 0][k];
      dif.querySelector('canvas').style.opacity = ruido;
      dif.querySelector('img').style.filter = 'blur(' + desenfoque + 'px) saturate(' + (0.4 + k * .2) + ')';
      sec.querySelector('.vis-n').textContent = ['0', '1', '25', '50'][k];
    }
  }
  document.querySelectorAll('.slide.tec').forEach(function (sec) {
    sec.querySelectorAll('.tec-paso').forEach(function (b) {
      b.addEventListener('click', function (e) { e.stopPropagation(); marcarPaso(sec, Number(b.dataset.k)); });
    });
    marcarPaso(sec, 0);
  });

  /* Diálogos de EMPO: las frases del globo rotan cada 5 s en la lámina activa */
  if (!exportar) setInterval(function () {
    document.querySelectorAll('.slide.activa .empo-dialogo').forEach(function (g) {
      var ls = g.querySelectorAll('.eg-l'), k = 0;
      ls.forEach(function (l, i) { if (l.classList.contains('on')) k = i; });
      ls[k].classList.remove('on'); ls[(k + 1) % ls.length].classList.add('on');
    });
  }, 5000);

  /* Ruido de la difusión (se dibuja una vez y se mueve un poco) */
  document.querySelectorAll('.t3-ruido').forEach(function (c) {
    var x = c.getContext('2d'); c.width = 320; c.height = 200;
    function pintar() {
      var d = x.createImageData(c.width, c.height);
      for (var i = 0; i < d.data.length; i += 4) {
        var v = Math.random() * 255;
        d.data[i] = v * (.75 + Math.random() * .25); d.data[i + 1] = v * .8; d.data[i + 2] = v; d.data[i + 3] = 255;
      }
      x.putImageData(d, 0, 0);
    }
    pintar();
    if (!quieto) setInterval(function () { if (activa(c) && c.style.opacity !== '0') pintar(); }, 110);
  });

  /* ---------------- Animación de cada portadilla (canvas sobre la imagen) ---------------- */
  var FU = '255,60,140', CE = '90,175,255';
  var efectos = {
    // puntos que orbitan el núcleo de la imagen
    red: function (x, w, h, t, st) {
      if (!st.p) st.p = Array.from({ length: 70 }, function () { return { r: .08 + Math.random() * .22, a: Math.random() * 6.28, v: (.2 + Math.random() * .5) * (Math.random() < .5 ? -1 : 1), z: Math.random() }; });
      var cx = w * .73, cy = h * .52;
      st.p.forEach(function (p) {
        var a = p.a + t * p.v * .4, px = cx + Math.cos(a) * p.r * w, py = cy + Math.sin(a) * p.r * h * .7;
        x.fillStyle = 'rgba(' + (p.z > .5 ? FU : CE) + ',' + (.35 + p.z * .5) + ')';
        x.beginPath(); x.arc(px, py, 1 + p.z * 2.2, 0, 6.28); x.fill();
      });
    },
    // partículas que se juntan en la imagen
    particulas: function (x, w, h, t, st) {
      if (!st.p) st.p = Array.from({ length: 140 }, function () { return { x: .5 + Math.random() * .5, y: Math.random(), f: Math.random() }; });
      st.p.forEach(function (p) {
        var k = (t * .12 + p.f) % 1, tx = .62 + p.f * .2, ty = .25 + (p.x - .5) * 1.1;
        var px = (p.x + (tx - p.x) * k) * w, py = (p.y + (ty - p.y) * k) * h;
        x.fillStyle = 'rgba(' + (p.f > .5 ? FU : CE) + ',' + (1 - k) * .8 + ')';
        x.fillRect(px, py, 2, 2);
      });
    },
    // onda de sonido que corre
    onda: function (x, w, h, t) {
      for (var j = 0; j < 3; j++) {
        x.beginPath();
        for (var i = 0; i <= 120; i++) {
          var u = i / 120, px = w * (.5 + u * .5), env = Math.sin(u * Math.PI);
          var py = h * .55 + Math.sin(u * 28 - t * 3 - j) * h * .06 * env * (1 + .5 * Math.sin(t + j));
          i ? x.lineTo(px, py) : x.moveTo(px, py);
        }
        x.strokeStyle = 'rgba(' + (j ? CE : FU) + ',' + (.5 - j * .13) + ')'; x.lineWidth = 2; x.stroke();
      }
    },
    // cabezal de reproducción que barre
    cabezal: function (x, w, h, t) {
      var u = (t * .18) % 1, px = w * (.58 + u * .36);
      var g = x.createLinearGradient(px - 60, 0, px + 4, 0); g.addColorStop(0, 'rgba(' + FU + ',0)'); g.addColorStop(1, 'rgba(' + FU + ',.35)');
      x.fillStyle = g; x.fillRect(px - 60, h * .12, 64, h * .76);
      x.fillStyle = 'rgba(255,180,210,.9)'; x.fillRect(px, h * .12, 2, h * .76);
    },
    // grilla que se enciende por cuadrante
    grilla: function (x, w, h, t) {
      var q = Math.floor(t * .6) % 4, cx = w * .72, cy = h * .58, s = w * .1;
      for (var k = 0; k < 4; k++) {
        var px = cx + (k % 2 ? 0 : -s), py = cy + (k < 2 ? -s * .55 : 0);
        x.strokeStyle = 'rgba(' + (k === 0 ? FU : CE) + ',' + (k === q ? .75 : .12) + ')'; x.lineWidth = 2;
        x.strokeRect(px, py, s, s * .55);
      }
    },
    // paquetes de datos por el circuito
    paquetes: function (x, w, h, t, st) {
      var ruta = [[.63, .3], [.9, .3], [.9, .72], [.63, .72], [.63, .3]];
      for (var n = 0; n < 6; n++) {
        var u = ((t * .09 + n / 6) % 1) * 4, i = Math.floor(u), f = u - i, a = ruta[i], b = ruta[i + 1];
        var px = (a[0] + (b[0] - a[0]) * f) * w, py = (a[1] + (b[1] - a[1]) * f) * h;
        var g = x.createRadialGradient(px, py, 0, px, py, 14); g.addColorStop(0, 'rgba(' + (n % 2 ? FU : CE) + ',.9)'); g.addColorStop(1, 'rgba(0,0,0,0)');
        x.fillStyle = g; x.beginPath(); x.arc(px, py, 14, 0, 6.28); x.fill();
      }
    },
    // escáner que revisa y destella
    escaner: function (x, w, h, t) {
      var u = (Math.sin(t * .9) + 1) / 2, py = h * (.2 + u * .6);
      var g = x.createLinearGradient(0, py - 30, 0, py + 2); g.addColorStop(0, 'rgba(' + CE + ',0)'); g.addColorStop(1, 'rgba(' + CE + ',.4)');
      x.fillStyle = g; x.fillRect(w * .5, py - 30, w * .5, 32);
      if (Math.sin(t * 2.2) > .85) { x.fillStyle = 'rgba(' + FU + ',.16)'; x.fillRect(w * .5, 0, w * .5, h); }
    }
  };
  var lienzos = Array.prototype.map.call(document.querySelectorAll('.t3-fx, .t3-red'), function (c) {
    return { c: c, x: c.getContext('2d'), fx: c.dataset.fx || 'red', st: {} };
  });
  function cuadro(ms) {
    var t = ms / 1000;
    lienzos.forEach(function (l) {
      if (!activa(l.c)) return;
      var r = l.c.getBoundingClientRect(), w = Math.round(r.width), h = Math.round(r.height);
      if (!w || !h) return;
      if (l.c.width !== w || l.c.height !== h) { l.c.width = w; l.c.height = h; }
      l.x.clearRect(0, 0, w, h);
      (efectos[l.fx] || efectos.red)(l.x, w, h, t, l.st);
    });
    requestAnimationFrame(cuadro);
  }
  if (!quieto) requestAnimationFrame(cuadro);

  /* ---------------- Simulador del flujo de Rosa ---------------- */
  document.querySelectorAll('.slide.sim').forEach(function (sec) {
    var nodos = Array.prototype.slice.call(sec.querySelectorAll('.sim-nodo'));
    var paquete = sec.querySelector('.sim-paquete'), log = sec.querySelector('.sim-log'), ayuda = sec.querySelector('.sim-ayuda');
    var ios = sec.querySelectorAll('.sim-io'), corriendo = false;
    nodos[2].classList.add('ia');
    function verIO(k) {
      nodos.forEach(function (n, i) { n.classList.toggle('sel', i === k); });
      ios.forEach(function (d) { d.hidden = Number(d.dataset.k) !== k; });
      ayuda.hidden = true; log.innerHTML = '';
    }
    nodos.forEach(function (n, k) { n.addEventListener('click', function (e) { e.stopPropagation(); if (!corriendo) verIO(k); }); });
    var CASOS = {
      ok: [['ok', '16:00 · se inicia el flujo'], ['ok', 'Fila 14 leída: Paciente 014 · 10:30 · p014@ejemplo.cl'],
           ['ok', 'IA: «Hola, Paciente 014: le recordamos su hora mañana a las 10:30.»'], ['ok', 'Filtro: hora y correo presentes → pasa'],
           ['ok', 'Correo enviado · queda en el historial'], ['fin', '✔ Ejecución completa: 5 operaciones']],
      falla: [['ok', '16:00 · se inicia el flujo'], ['warn', 'Fila 15 leída: Paciente 015 · (sin hora) · p015@ejemplo.cl'],
              ['warn', 'IA: «…su hora mañana a la hora acordada.» ← inventa para completar'], ['warn', 'Filtro: falta la hora → se detiene y avisa a Rosa'],
              null, ['fin', '⚠ Nadie recibió un recordatorio falso. Rosa completa la fila y repite.']]
    };
    function correr(caso) {
      if (corriendo) return; corriendo = true;
      ios.forEach(function (d) { d.hidden = true; }); ayuda.hidden = true; log.innerHTML = '';
      nodos.forEach(function (n) { n.classList.remove('ok', 'alto', 'off', 'sel'); });
      paquete.classList.remove('error'); paquete.classList.add('va');
      var pasos = CASOS[caso], k = 0;
      (function sig() {
        if (k >= nodos.length) {
          var li = document.createElement('li'); li.className = 'fin'; li.textContent = pasos[5][1]; log.appendChild(li);
          setTimeout(function () { paquete.classList.remove('va'); corriendo = false; }, 600); return;
        }
        var linea = pasos[k], n = nodos[k];
        paquete.style.left = (Number(getComputedStyle(n).getPropertyValue('--x')) * 100) + '%';
        setTimeout(function () {
          if (!linea) { n.classList.add('off'); }
          else {
            n.classList.add(linea[0] === 'warn' && k === 3 ? 'alto' : 'ok');
            if (linea[0] === 'warn') paquete.classList.add('error');
            var li = document.createElement('li'); li.className = linea[0]; li.textContent = linea[1]; log.appendChild(li);
            log.parentNode.scrollTop = 1e6;
          }
          if (caso === 'falla' && k === 3) { k = nodos.length - 1; nodos[k].classList.add('off'); }
          k++; setTimeout(sig, quieto ? 0 : 450);
        }, quieto ? 0 : 750);
      })();
    }
    sec.querySelectorAll('.sim-run').forEach(function (b) {
      b.addEventListener('click', function (e) { e.stopPropagation(); correr(b.dataset.caso); });
    });
  });
})();

/* Paralaje de las portadillas vivas (09-12): el objeto sigue levemente al mouse. */
(function () {
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var pend = false, ex = 0, ey = 0;
  document.addEventListener('pointermove', function (e) {
    ex = e.clientX / innerWidth * 2 - 1; ey = e.clientY / innerHeight * 2 - 1;
    if (pend) return; pend = true;
    requestAnimationFrame(function () {
      pend = false;
      var s = document.querySelector('.slide.activa.t3-sec');
      if (s) { s.style.setProperty('--mx', ex.toFixed(3)); s.style.setProperty('--my', ey.toFixed(3)); }
    });
  }, { passive: true });
})();
