/* =====================================================================
   EXPERIENCIA · Portadillas vivas del taller 3 (10-12-2026)
   Pedido: «animar más las portadas de secciones como en la clase 1, pero más breve y más creativa».
   Unos 6 segundos. Oscuridad y una chispa que sigue al cursor. Con un clic (o Enter; si nadie toca
   nada, sola a los 1,6 s) la chispa estalla en miles de partículas que forman la estructura del tema
   en 3D y, en un segundo movimiento, se ordenan y arman la imagen de la portadilla: la imagen queda
   viva (relieve, ondas suaves y paralaje con el mouse). Emergen el número, el título y la pregunta.

   Una estructura por tema (data-modo):
     red       · Ecosistema: un núcleo y cuatro anillos que giran (texto, imagen, sonido y video)
     ruido     · Imágenes: un bloque de estática que se limpia de lo grueso a lo fino
     onda      · Audio: un terreno de ondas, como un espectrograma en 3D, que se recorre
     cinta     · Clips: cuadros de la imagen en un carrusel de película que se juntan en uno
     grilla    · Automatización: una grilla de celdas que se encienden en oleadas
     paquetes  · Flujos: paquetes que viajan por un tubo entre cuatro nodos
     escaner   · Supervisión: un globo de datos, un anillo que lo revisa y errores que se descartan

   Teclas en la lámina: Enter (o clic) despierta · S salta al final · A repite.
   Three.js (js/vendor) se carga con import dinámico la primera vez. Sin WebGL queda la lámina
   de siempre (imagen fija y título).
   ===================================================================== */
(function () {
  'use strict';
  if (!window.Experiencias) return;

  const ANCHO = 1280, ALTO = 720;
  const W = 16, H = 9;               // la imagen ocupa el plano z = 0 de 16 × 9 unidades
  const CAM_Z = 16.8;                // con 30° verticales, el plano llena el escenario
  const GX = 320, GY = 180;          // una partícula por píxel de la imagen reducida
  const AUTO = 1.6;                  // despierta sola
  const FIN = 6.2;                   // todo quieto (salvo la imagen viva)
  const TITULO = 3.3;                // segundos después de despertar
  const MODOS = { red: 0, ruido: 1, onda: 2, cinta: 3, grilla: 4, paquetes: 5, escaner: 6 };

  let promesaThree = null;
  const cargarThree = () => (promesaThree = promesaThree || import('./vendor/three.module.js'));

  function colorMarca(nombre, defecto) {
    const v = getComputedStyle(document.documentElement).getPropertyValue(`--${nombre}-rgb`);
    const p = v.split(',').map((x) => Number(x.trim()) / 255);
    return p.length === 3 && p.every((x) => !isNaN(x)) ? p : defecto;
  }

  function generador(semilla) {
    let s = semilla >>> 0;
    return () => {
      s = (s + 0x6D2B79F5) >>> 0;
      let t = s;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function cargarImagen(src) {
    return new Promise((ok, mal) => {
      const im = new Image();
      im.onload = () => ok(im);
      im.onerror = mal;
      im.src = src;
    });
  }

  /* La imagen se lee a GX × GY con el mismo encuadre que la lámina (object-fit: cover, a la derecha). */
  function muestrear(im) {
    const c = document.createElement('canvas');
    c.width = GX; c.height = GY;
    const g = c.getContext('2d', { willReadFrequently: true });
    const esc = Math.max(GX / im.width, GY / im.height);
    const w = im.width * esc, h = im.height * esc;
    g.drawImage(im, GX - w, (GY - h) / 2, w, h);
    return g.getImageData(0, 0, GX, GY).data;
  }

  const VERT = /* glsl */`
    attribute vec3 aEnd;
    attribute vec3 aColor;
    attribute vec4 aP;
    uniform float uT, uTime, uSize, uModo;
    uniform vec3 uSpark, uC1, uC2;
    varying vec3 vColor;
    varying float vAlpha;

    const float PI = 3.14159265;
    float sat(float x) { return clamp(x, 0.0, 1.0); }
    float suave(float x) { x = sat(x); return x * x * (3.0 - 2.0 * x); }
    float curva(float x) { x = sat(x); return x < 0.5 ? 4.0 * x * x * x : 1.0 - pow(-2.0 * x + 2.0, 3.0) / 2.0; }
    vec3 rotY(vec3 p, float a) { float c = cos(a), s = sin(a); return vec3(c * p.x + s * p.z, p.y, -s * p.x + c * p.z); }
    vec3 rotX(vec3 p, float a) { float c = cos(a), s = sin(a); return vec3(p.x, c * p.y - s * p.z, s * p.y + c * p.z); }
    vec3 dirAzar(vec4 p) {
      float th = p.x * 6.2831853, z = p.y * 2.0 - 1.0, r = sqrt(1.0 - z * z);
      return vec3(r * cos(th), z, r * sin(th));
    }

    /* La estructura del tema. Devuelve la posición y, en w, cuánto brilla (0 a 1). */
    vec4 estructura(float t, out vec3 col) {
      vec3 C = vec3(3.0, 0.2, 0.0);
      vec3 pos; float luz = 0.5;
      col = mix(uC1, uC2, aP.w);
      int m = int(uModo + 0.5);
      if (m == 0) {                                     // red: núcleo + cuatro anillos
        float k = floor(aP.z * 4.0);
        if (aP.w < 0.1) {
          pos = C + dirAzar(aP) * (0.55 + 0.12 * sin(t * 4.0)) * pow(aP.w * 10.0, 0.33);
          col = mix(uC2, vec3(1.0), 0.35); luz = 1.0;
        } else {
          float sg = mod(k, 2.0) < 0.5 ? 1.0 : -1.0;
          float th = aP.x * 6.2831853 + sg * t * (0.45 + 0.15 * k);
          float r = 1.3 + k * 0.62 + (aP.y - 0.5) * 0.1;
          pos = vec3(cos(th) * r, (aP.y - 0.5) * 0.08, sin(th) * r);
          pos = rotY(rotX(pos, 0.5 + k * 0.62), k * 0.9 + t * 0.12) + C;
          col = k < 1.0 ? uC1 : k < 2.0 ? uC2 : k < 3.0 ? mix(uC1, uC2, 0.5) : vec3(0.85, 0.9, 1.0);
          luz = 0.55 + 0.45 * pow(0.5 + 0.5 * sin(th * 3.0 - t * 5.0), 6.0);
        }
      } else if (m == 1) {                              // ruido: bloque de estática
        pos = vec3((aP.x - 0.5) * 15.0, (aP.y - 0.5) * 8.4, (aP.z - 0.5) * 5.0);
        pos += vec3(sin(t * 23.0 + aP.w * 91.0), cos(t * 19.0 + aP.w * 47.0), sin(t * 17.0 + aP.w * 13.0)) * 0.09;
        float g = 0.25 + 0.75 * fract(aP.w * 37.0 + floor(t * 12.0) * 0.618);
        col = vec3(g); luz = g;
      } else if (m == 2) {                              // onda: terreno de ondas
        float fila = floor(aP.y * 26.0);                  // 26 líneas, como un espectrograma en 3D
        float x = (aP.x - 0.5) * 15.0, z = (fila / 25.0 - 0.5) * 8.0 - 1.5;
        float a = sin(x * 1.1 - t * 2.6 + fila * 0.45) * cos(x * 0.35 + t * 0.6) + 0.5 * sin(x * 2.7 + t * 1.7 - fila * 0.3);
        float env = 0.35 + 0.65 * exp(-pow((x - 2.5) * 0.25, 2.0));
        pos = vec3(x, a * 1.25 * env, z + (aP.z - 0.5) * 0.05);
        pos = rotX(pos, 0.78) + vec3(0.0, -0.4, 0.0);
        col = mix(uC1, uC2, sat(a * 0.6 + 0.5)); luz = 0.35 + 0.65 * sat(abs(a) * 0.9);
      } else if (m == 3) {                              // cinta: carrusel de cuadros
        float f = floor(aP.z * 7.0);
        vec3 local = vec3((aEnd.x / ${W.toFixed(1)}) * 3.0, (aEnd.y / ${H.toFixed(1)}) * 1.69, 0.0);
        float k = f - 3.0 + fract(t * 0.18) - 0.5;          // la cinta avanza
        float ang = -k * 0.2;
        vec3 centro = vec3(k * 2.35 + 1.4, sin(k * 0.9 + t) * 0.18, -abs(k) * abs(k) * 0.32);
        pos = centro + rotY(local, ang);
        float borde = (abs(local.x) > 1.44 || abs(local.y) > 0.8) ? 1.0 : 0.0;
        float perf = step(0.5, fract(local.x * 4.0)) * step(0.68, abs(local.y) / 0.8);
        col = mix(aColor * 1.25, vec3(0.95), borde * (1.0 - perf * 0.8));
        luz = mix(0.95, 0.75, borde) * (1.0 - 0.35 * smoothstep(1.5, 3.2, abs(k)));
      } else if (m == 4) {                              // grilla: celdas que se encienden
        vec3 celda = floor(vec3(aP.x * 9.0, aP.y * 5.0, aP.z * 3.0));
        vec3 dentro = vec3(fract(aP.w * 7.1), fract(aP.w * 13.3), fract(aP.w * 3.7)) - 0.5;
        pos = (celda - vec3(4.0, 2.0, 1.0)) * vec3(1.05, 1.05, 1.05) + dentro * 0.62;
        pos = rotY(rotX(pos, 0.35), -0.55 + sin(t * 0.5) * 0.18) + vec3(2.7, 0.0, -1.0);
        float ola = 0.5 + 0.5 * sin(t * 3.2 - celda.x * 0.8 - celda.y * 0.5);
        float lista = step(0.62, fract(sin(dot(celda, vec3(12.9, 78.2, 37.7))) * 43758.5));
        col = mix(vec3(0.3, 0.38, 0.5), mix(uC1, uC2, lista), ola); luz = 0.35 + 0.65 * ola;
      } else if (m == 5) {                              // paquetes: tubo entre nodos
        vec3 N0 = vec3(-5.5, -1.6, -1.0), N1 = vec3(-1.4, 1.9, 0.6), N2 = vec3(2.4, -1.4, 0.3), N3 = vec3(6.0, 1.6, -1.2);
        if (aP.w < 0.06) {
          float n = floor(aP.w / 0.015);
          vec3 Nn = n < 1.0 ? N0 : n < 2.0 ? N1 : n < 3.0 ? N2 : N3;
          pos = Nn + dirAzar(aP) * 0.36 * pow(fract(aP.z * 7.0), 0.33) * (0.9 + 0.1 * sin(t * 3.0 + n));
          col = mix(uC2, vec3(1.0), 0.25); luz = 1.0;
        } else {
          float s = fract(aP.x + t * 0.16) * 3.0;
          float seg = floor(s), u = fract(s);
          vec3 A = seg < 1.0 ? N0 : seg < 2.0 ? N1 : N2;
          vec3 B = seg < 1.0 ? N1 : seg < 2.0 ? N2 : N3;
          vec3 base = mix(A, B, u) + vec3(0.0, sin(u * PI) * (seg == 1.0 ? -0.9 : 0.9), 0.0);
          float th = aP.y * 6.2831853;
          float r = 0.16 + 0.05 * sin(aP.z * 40.0);
          pos = base + vec3(0.0, cos(th), sin(th)) * r;
          float paquete = step(0.86, fract(aP.x * 5.0 + t * 0.8));
          col = mix(uC1 * 0.75, vec3(1.0, 0.95, 0.8), paquete); luz = 0.5 + 0.5 * paquete;
        }
      } else {                                          // escaner: globo de datos revisado
        vec3 d = dirAzar(aP);
        pos = rotY(d * (2.9 + (aP.z - 0.5) * 0.22), t * 0.35) + C;
        float anillo = sin(t * 1.6) * 2.9;
        float cerca = exp(-pow((pos.y - C.y - anillo) * 3.2, 2.0));
        bool error = aP.w > 0.985;
        col = error ? vec3(1.0, 0.25, 0.3) : mix(uC1 * 0.8, vec3(0.9, 1.0, 1.0), cerca);
        luz = error ? 1.0 : 0.4 + 0.6 * cerca;
      }
      return vec4(pos, luz);
    }

    void main() {
      vec3 col;
      vec4 e = estructura(uTime, col);
      float r = aP.w;
      vec3 pos;
      float alfa, tam, mezclaColor;

      if (uT < 0.0) {                                   // antes de despertar: solo la chispa
        float viva = step(r, 0.012);
        float a = r * 900.0 + uTime * (1.5 + r * 60.0);
        pos = uSpark + vec3(cos(a), sin(a * 1.3), sin(a)) * (0.08 + r * 18.0);
        alfa = viva; tam = 1.4; col = mix(uC2, vec3(1.0), 0.5); mezclaColor = 0.0;
      } else {
        /* 1 · de la chispa a la estructura */
        float tA = curva((uT - r * 0.45) / 1.25);
        vec3 estallido = uSpark + normalize(vec3(aP.x - 0.5, aP.y - 0.5, aP.z - 0.5) + 0.001) * 2.5 * sin(tA * PI);
        pos = mix(uSpark, e.xyz, tA) + (estallido - uSpark) * (1.0 - tA) * 0.6;

        /* 2 · de la estructura a la imagen */
        float retraso;
        int m = int(uModo + 0.5);
        if (m == 1) retraso = 0.15 + fract(r * 17.0) * 0.9;           // el ruido se limpia al azar
        else if (m == 2) retraso = (aEnd.x / ${W.toFixed(1)} + 0.5) * 0.9; // se reproduce de izquierda a derecha
        else if (m == 3) retraso = floor(aP.z * 7.0) * 0.12;           // cuadro por cuadro
        else if (m == 6) retraso = (0.5 - aEnd.y / ${H.toFixed(1)}) * 0.95; // el escáner baja
        else retraso = r * 0.8;
        float tB = curva((uT - 2.0 - retraso) / 1.5);

        /* la imagen viva: relieve por luminancia, ondas suaves y un brillo que la recorre */
        float lum = dot(aColor, vec3(0.299, 0.587, 0.114));
        float ola = sin(uTime * 0.9 + aEnd.x * 0.55 + aEnd.y * 0.35) * 0.1;
        float barrido = exp(-pow((aEnd.x - mod(uTime * 2.2, 26.0) + 13.0) * 0.7, 2.0));
        vec3 fin = aEnd + vec3(0.0, 0.0, (lum - 0.45) * 1.1 + ola);

        vec3 giro = vec3(-(aEnd.y), aEnd.x, 0.0) * 0.08 * sin(tB * PI);
        pos = mix(pos, fin, tB) + giro;

        /* en el escáner, los errores no entran: salen despedidos y se apagan */
        float descarte = (m == 6 && r > 0.985) ? 1.0 : 0.0;
        pos += descarte * vec3(-6.0, 3.0, 4.0) * suave((uT - 2.4) / 1.4);

        alfa = mix(e.w * 0.7 + 0.12, 1.0, tB) * (1.0 - descarte * suave((uT - 2.6) / 1.0));
        tam = mix(0.45 + e.w * 0.55, 1.0 + barrido * 0.5, tB);
        mezclaColor = tB;
        col = mix(col * (0.6 + 0.7 * e.w), aColor * (1.0 + barrido * 0.45), tB);
      }
      vColor = col;
      vAlpha = alfa;
      vec4 mv = modelViewMatrix * vec4(pos, 1.0);
      gl_PointSize = uSize * tam * (${CAM_Z.toFixed(1)} / -mv.z);
      gl_Position = projectionMatrix * mv;
    }`;

  const FRAG = /* glsl */`
    varying vec3 vColor;
    varying float vAlpha;
    void main() {
      vec2 d = gl_PointCoord - 0.5;
      float r = length(d);
      if (r > 0.5) discard;
      float a = smoothstep(0.5, 0.18, r) * vAlpha;
      gl_FragColor = vec4(vColor, a);
    }`;

  async function crearEscena(el, ctx) {
    const T = await cargarThree();
    const canvas = el.querySelector('canvas');
    const im = await cargarImagen(el.dataset.img);
    const px = muestrear(im);
    const n = GX * GY;
    const azar = generador(3112 + (MODOS[el.dataset.modo] || 0) * 97);
    const fin = new Float32Array(n * 3), color = new Float32Array(n * 3), p = new Float32Array(n * 4);
    for (let j = 0, k = 0; j < GY; j++) {
      for (let i = 0; i < GX; i++, k++) {
        // 7 % más grande que el escenario: con el paralaje de la cámara no se ven los bordes
        fin[k * 3] = ((i + 0.5) / GX - 0.5) * W * 1.07;
        fin[k * 3 + 1] = (0.5 - (j + 0.5) / GY) * H * 1.07;
        fin[k * 3 + 2] = 0;
        const q = (j * GX + i) * 4;
        // un poco más de luz: las partículas separadas oscurecen la imagen
        color[k * 3] = Math.min(1, (px[q] / 255) * 1.18);
        color[k * 3 + 1] = Math.min(1, (px[q + 1] / 255) * 1.18);
        color[k * 3 + 2] = Math.min(1, (px[q + 2] / 255) * 1.18);
        p[k * 4] = azar(); p[k * 4 + 1] = azar(); p[k * 4 + 2] = azar(); p[k * 4 + 3] = azar();
      }
    }
    const geo = new T.BufferGeometry();
    geo.setAttribute('position', new T.BufferAttribute(fin, 3));   // three la pide; el sombreador usa aEnd
    geo.setAttribute('aEnd', new T.BufferAttribute(fin, 3));
    geo.setAttribute('aColor', new T.BufferAttribute(color, 3));
    geo.setAttribute('aP', new T.BufferAttribute(p, 4));
    const uni = {
      uT: { value: -1 }, uTime: { value: 0 }, uSize: { value: 4 }, uModo: { value: MODOS[el.dataset.modo] || 0 },
      uSpark: { value: new T.Vector3(3, 0, 0) },
      uC1: { value: new T.Vector3(...colorMarca('ce', [0.24, 0.61, 0.91])) },
      uC2: { value: new T.Vector3(...colorMarca('fu', [0.9, 0.1, 0.55])) },
    };
    const mat = new T.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: uni, transparent: true, depthWrite: false });
    const puntos = new T.Points(geo, mat);
    puntos.frustumCulled = false;
    const escena = new T.Scene();
    escena.add(puntos);
    const cam = new T.PerspectiveCamera(30, ANCHO / ALTO, 0.1, 100);
    cam.position.set(0, 0, CAM_Z);
    const rend = new T.WebGLRenderer({ canvas, antialias: false, alpha: true, powerPreference: 'high-performance' });
    rend.setClearColor(0x000000, 0);
    const medir = () => {
      const r = canvas.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      rend.setPixelRatio(dpr);
      rend.setSize(Math.max(1, Math.round(r.width)), Math.max(1, Math.round(r.height)), false);
      // tamaño de un punto: lo que mide un píxel de la imagen reducida, un poco más grande para cerrar huecos
      uni.uSize.value = (r.height * dpr / GY) * 1.07 * 1.55;
    };
    medir();
    return { T, rend, escena, cam, uni, medir, geo, mat };
  }

  Experiencias.registrar('p3d', {
    montar(el, ctx) {
      const est = el._p3d = { t0: 0, despierta: null, raton: [0.72, 0.5], suave: [0.72, 0.5], listo: false, raf: 0, ok: false };
      const slide = ctx.slide;
      slide.classList.add('p3d-on');
      est.promesa = crearEscena(el, ctx).then((s) => {
        est.s = s; est.ok = true;
        window.addEventListener('resize', s.medir);
        if (est.activa) iniciarBucle(el, ctx);
      }).catch((err) => {
        console.warn('Portadilla sin 3D: queda la lámina fija', err);
        slide.classList.remove('p3d-on');
      });
      slide.addEventListener('pointermove', (e) => {
        const r = slide.getBoundingClientRect();
        est.raton = [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height];
      });
      slide.addEventListener('click', (e) => {
        if (e.target.closest('button, a, .popup')) return;
        despertar(el, ctx);
      });
    },
    entrar(el, ctx) {
      const est = el._p3d;
      est.activa = true;
      reiniciar(el, ctx);
      if (ctx.reducido()) saltar(el, ctx);
      if (est.ok) iniciarBucle(el, ctx);
    },
    salir(el) {
      const est = el._p3d;
      est.activa = false;
      cancelAnimationFrame(est.raf);
      est.raf = 0;
    },
    tecla(e, el, ctx) {
      if (e.key === 'Enter') { despertar(el, ctx); return true; }
      if (e.key === 's' || e.key === 'S') { saltar(el, ctx); return true; }
      if (e.key === 'a' || e.key === 'A') { reiniciar(el, ctx); return true; }
      return false;
    },
  });

  function reiniciar(el, ctx) {
    const est = el._p3d;
    est.t0 = performance.now();
    est.despierta = null;
    est.listo = false;
    ctx.slide.classList.remove('p3d-listo');
  }
  function despertar(el) {
    const est = el._p3d;
    if (est.despierta === null) est.despierta = performance.now();
  }
  function saltar(el, ctx) {
    const est = el._p3d;
    est.despierta = performance.now() - FIN * 1000;
    est.listo = true;
    ctx.slide.classList.add('p3d-listo');
  }

  function iniciarBucle(el, ctx) {
    const est = el._p3d;
    if (est.raf || !est.s) return;
    const { rend, escena, cam, uni } = est.s;
    const paso = (ahora) => {
      if (!est.activa) { est.raf = 0; return; }
      est.raf = requestAnimationFrame(paso);
      const tVista = (ahora - est.t0) / 1000;
      if (est.despierta === null && tVista > AUTO) despertar(el, ctx);
      const t = est.despierta === null ? -1 : (ahora - est.despierta) / 1000;
      if (!est.listo && t > TITULO) { est.listo = true; ctx.slide.classList.add('p3d-listo'); }
      // el ratón, suavizado: la chispa lo sigue antes de despertar y la cámara, después
      est.suave[0] += (est.raton[0] - est.suave[0]) * 0.08;
      est.suave[1] += (est.raton[1] - est.suave[1]) * 0.08;
      if (est.despierta === null) uni.uSpark.value.set((est.suave[0] - 0.5) * W, (0.5 - est.suave[1]) * H, 0);
      uni.uT.value = t;
      uni.uTime.value = tVista;
      const fuerza = t < 0 ? 0 : Math.min(1, t / 3);
      cam.position.x = (est.suave[0] - 0.5) * 2.2 * fuerza;
      cam.position.y = -(est.suave[1] - 0.5) * 1.3 * fuerza;
      cam.lookAt(0, 0, 0);
      rend.render(escena, cam);
    };
    est.raf = requestAnimationFrame(paso);
  }
})();
