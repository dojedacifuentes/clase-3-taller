/* =====================================================================
   EMPO en cada plantilla (10-12-2026, pedido del equipo):
   1 · Arriba, «¿Qué hago y cómo lo subo?»: el video de esta actividad y el de cómo subirla (antes era la lámina 3).
   2 · Abajo a la izquierda, una pestaña de chat: EMPO responde con un árbol de
       decisiones («Hola, ¿cómo puedo ayudarte, homo sapiens?»). No es una IA: las
       respuestas salen de los mismos datos de la plantilla (entregas.js y
       recorridos.js), así que dicen exactamente lo que pide el aula.
   Nada se envía: todo ocurre en este navegador.
   ===================================================================== */
(function () {
  'use strict';

  var id = document.body.getAttribute('data-entrega');
  var P = window.PLANTILLAS;
  var entrega = P && P.entregas.filter(function (e) { return e.id === id; })[0];
  if (!entrega) return;
  var R = (window.RECORRIDOS || {})[id] || {};
  var HERR = window.RECORRIDOS_HERRAMIENTAS || {};
  var pide = entrega.pide || {};
  var LUGAR = { aqui: 'en esta plantilla', fuera: 'en otra herramienta', aula: 'en el aula' };

  function h(tag, props, hijos) {
    var el = document.createElement(tag);
    Object.keys(props || {}).forEach(function (k) {
      var v = props[k];
      if (k === 'text') el.textContent = v;
      else if (k === 'html') el.innerHTML = v;
      else if (k.slice(0, 2) === 'on') el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v);
    });
    (hijos || []).forEach(function (c) { if (c != null) el.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return el;
  }
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function lista(xs, ordenada) {
    return '<' + (ordenada ? 'ol' : 'ul') + '>' + xs.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</' + (ordenada ? 'ol' : 'ul') + '>';
  }
  var ruta = 'Módulo ' + entrega.modulo + ' → Tema ' + entrega.tema + ' → «Entrega y revisión docente»';

  /* ---------- 1 · El video de EMPO, arriba ---------- */
  function ponerVideo() {
    var cab = document.querySelector('.encabezado');
    if (!cab || document.querySelector('.empo-top')) return;
    function ver(src, clase) {
      return h('video', { class: clase, src: '../video/' + src + '.mp4', poster: '../video/' + src + '.jpg', controls: '', preload: 'none', playsinline: '' });
    }
    var caja = h('section', { class: 'empo-top', 'aria-labelledby': 'empo-top-t' }, [
      h('header', { class: 'empo-top-cab' }, [
        h('div', {}, [h('p', { class: 'empo-top-k', text: 'Antes de empezar' }), h('h2', { id: 'empo-top-t', text: '¿Qué hago y cómo lo subo?' })]),
        h('p', { class: 'empo-top-globo' }, [h('img', { src: '../img/empo-cafe.webp', alt: 'EMPO', width: '72', height: '72' }),
          h('span', { text: 'Lo grabé para no repetirlo. Véanlo. Eso, y un enchufe.' })])
      ]),
      h('div', { class: 'empo-top-a' }, [
        ver('tutorial-' + id, 'empo-top-v'),
        h('h3', { text: 'Qué hago en esta actividad' }),
        h('p', { text: 'Qué pide, qué haces aquí, qué haces en otra herramienta y qué subes.' }),
        h('button', { type: 'button', class: 'empo-top-rec', text: 'Cómo funciona esta plantilla', onclick: function () { if (window.RECORRIDO) window.RECORRIDO.abrir(); } })
      ]),
      h('div', { class: 'empo-top-b' }, [
        ver('tutorial-base', 'empo-top-v2'),
        h('h3', { text: 'Cómo subir tu entrega al aula' }),
        h('ol', { class: 'empo-top-pasos' }, [
          h('li', { text: 'Módulo ' + entrega.modulo + ', tema ' + entrega.tema }),
          h('li', { text: 'Entrega y revisión docente' }),
          h('li', { text: 'Agregar entrega y Guardar cambios' })
        ])
      ])
    ]);
    cab.parentNode.insertBefore(caja, cab.nextSibling);
  }

  /* ---------- 2 · El árbol de decisiones ---------- */
  var NODOS = {
    inicio: {
      dice: ['Hola, ¿cómo puedo ayudarte, <i>homo sapiens</i>?', '<i>*suspiro digital*</i> Llevo tres talleres respondiendo esto, pero para eso me programaron. Estamos en <b>' + esc(entrega.titulo) + '</b>. Elige:'],
      ops: [['¿Qué tengo que entregar?', 'entregar'], ['¿Por dónde empiezo?', 'empezar'], ['¿Qué herramienta uso?', 'herramientas'],
        ['¿Cómo me evalúan?', 'evalua'], ['¿Cómo lo subo al aula?', 'subir'], ['Me trabé', 'trabe']]
    },
    entregar: {
      dice: function () {
        var d = ['<b>Lo que pide el aula:</b> ' + esc(R.enunciado || pide.para || '')];
        if (R.formato) d.push('<b>Formato:</b> ' + esc(R.formato));
        if (R.archivos && R.archivos.length) d.push('<b>Subes:</b>' + lista(R.archivos.map(function (a) { return '<b>' + esc(a[0]) + '</b> · ' + esc(a[1]) + ' <small>(' + esc(a[2]) + ')</small>'; })));
        return d;
      },
      ops: [['¿Y qué NO subo?', 'nosubo'], ['¿Por dónde empiezo?', 'empezar'], ['¿Cómo me evalúan?', 'evalua']]
    },
    nosubo: {
      dice: function () {
        var xs = (R.noSubes || []).concat(window.RECORRIDOS_SIEMPRE_NO ? [window.RECORRIDOS_SIEMPRE_NO] : []);
        return ['No subas esto:' + lista(xs.map(esc)), 'Menos es más: sube solo lo que pide el enunciado.'];
      },
      ops: [['¿Cómo lo subo al aula?', 'subir'], ['¿Qué tengo que entregar?', 'entregar']]
    },
    empezar: {
      dice: function () {
        var pasos = (R.pasos || []).map(function (p) { return esc(p[3]) + ' <small>· ' + (LUGAR[p[0]] || esc(p[1])) + '</small>'; });
        var d = [R.veredicto ? esc(R.veredicto) : 'Este es tu recorrido:', 'Tu recorrido, en orden:' + lista(pasos, true)];
        d.push('Arriba en la plantilla, cada paso trae un <b>ejemplo en gris</b> y un <b>prompt listo</b> para copiar.');
        return d;
      },
      ops: [['Ver los pasos del aula', 'haces'], ['¿Qué herramienta uso?', 'herramientas'], ['No tengo un caso real', 'caso']]
    },
    haces: {
      dice: function () { return ['Los pasos tal como los pide el aula:' + lista((pide.haces || []).map(esc), true)]; },
      ops: [['¿Cómo me evalúan?', 'evalua'], ['Me trabé', 'trabe']]
    },
    herramientas: {
      dice: function () {
        var hs = (R.usa || []).map(function (k) { return HERR[k]; }).filter(Boolean);
        if (!hs.length) return ['Para esta actividad <b>no necesitas otra herramienta</b>: todo se hace en esta plantilla.'];
        return ['Para esta actividad usas:' + lista(hs.map(function (x) {
          return '<a href="' + esc(x.url) + '" target="_blank" rel="noopener"><b>' + esc(x.nombre) + '</b></a> · ' + esc(x.para);
        })), 'En el último paso de la plantilla está el minitutorial de cada una, con los nombres de los botones.'];
      },
      ops: [['¿Cómo la uso, paso a paso?', 'herrpasos'], ['¿Por dónde empiezo?', 'empezar']]
    },
    herrpasos: {
      dice: function () {
        var hs = (R.usa || []).map(function (k) { return HERR[k]; }).filter(Boolean);
        if (!hs.length) return ['Aquí no hay otra herramienta: sigue los pasos de la plantilla.'];
        return hs.slice(0, 2).map(function (x) {
          return '<b>' + esc(x.nombre) + '</b>' + lista((x.pasos || []).map(function (p) { return '<b>' + esc(p[0]) + ':</b> ' + esc(p[1]); }), true);
        });
      },
      ops: [['¿Qué tengo que entregar?', 'entregar'], ['Me trabé', 'trabe']]
    },
    evalua: {
      dice: function () {
        return ['Te evalúan con 3 criterios:' + lista((pide.rubrica || []).map(function (r) {
          return '<b>' + esc(r.criterio) + ' · ' + r.peso + ' %</b><br>' + esc(r.logrado);
        })), esc(pide.aprueba || 'Se aprueba con 60 puntos.')];
      },
      ops: [['Tips para que te vaya bien', 'tips'], ['Errores que bajan la nota', 'errores']]
    },
    tips: {
      dice: function () { return ['Mis tips para esta actividad:' + lista((pide.tips || []).map(esc))]; },
      ops: [['Errores que bajan la nota', 'errores'], ['¿Cómo lo subo al aula?', 'subir']]
    },
    errores: {
      dice: function () { return ['Lo que más baja la nota:' + lista((pide.errores || []).map(esc)), 'Revísalo antes de descargar: toma un minuto.']; },
      ops: [['Tips para que te vaya bien', 'tips'], ['¿Cómo lo subo al aula?', 'subir']]
    },
    subir: {
      dice: function () {
        return ['Así se sube:' + lista(['Entra al aula y abre <b>Módulo ' + entrega.modulo + ' → Tema ' + entrega.tema + '</b>.',
          'Abre <b>«Entrega y revisión docente»</b>.', 'Clic en <b>«Agregar entrega»</b> y arrastra tu archivo.',
          'Clic en <b>«Guardar cambios»</b>. Listo: queda en «Enviado para calificar».'], true),
          '¿Quieres verlo? El video de arriba lo muestra con el aula real.'];
      },
      ops: [['Ver el video', 'video'], ['Me equivoqué de archivo', 'reenvio'], ['¿Qué tengo que entregar?', 'entregar']]
    },
    video: { accion: function () {
      var v = document.querySelector('.empo-top');
      if (window.ENUNCIADO) window.ENUNCIADO.videos(true);   // el panel parte cerrado (enunciado.js)
      if (v) { v.scrollIntoView({ behavior: 'smooth', block: 'center' }); var vv = v.querySelector('video'); if (vv) { try { vv.play(); } catch (e) {} } }
    }, dice: ['Te llevé al video. Míralo y vuelve cuando quieras.'], ops: [['Volver al inicio', 'inicio']] },
    reenvio: {
      dice: ['Tranquilo: mientras no se cierre el plazo, en la misma página aparece <b>«Editar entrega»</b>. Borras el archivo, subes el bueno y «Guardar cambios».',
        'Si tu archivo traía datos reales, queda en 0 puntos: lo corriges y lo reenvías.'],
      ops: [['¿Cómo lo subo al aula?', 'subir'], ['Volver al inicio', 'inicio']]
    },
    trabe: {
      dice: ['Nos pasa a todos. ¿Dónde te trabaste?'],
      ops: [['No tengo un caso real', 'caso'], ['No sé qué escribir', 'escribir'], ['No me descarga el archivo', 'descarga'],
        ['Se me borró lo que escribí', 'borro'], ['No me alcanza el tiempo', 'tiempo']]
    },
    caso: {
      dice: ['Usa un caso inventado: es lo correcto. En cada paso está el botón de <b>datos de prueba</b> y el <b>ejemplo en gris</b> de ' +
        esc((window.AYUDAS && window.AYUDAS[id] && window.AYUDAS[id].quien) || 'un personaje del curso') + '.',
        'Nunca pongas nombres, RUT, montos ni correos reales: la entrega queda en 0 puntos.'],
      ops: [['¿Por dónde empiezo?', 'empezar'], ['Volver al inicio', 'inicio']]
    },
    escribir: {
      dice: ['Tres atajos:' + lista(['Mira el <b>ejemplo en gris</b> del campo: te muestra el largo y el tono.',
        'Copia el <b>prompt</b> del paso, cambia los [corchetes] por tu caso y pídeselo a Gemini.',
        'Escribe corto y concreto: una idea por campo.'], true)],
      ops: [['Tips para que te vaya bien', 'tips'], ['Volver al inicio', 'inicio']]
    },
    descarga: {
      dice: ['Prueba en este orden:' + lista(['Usa el otro formato: si falla Word, descarga en PDF (o al revés).',
        'Revisa la carpeta «Descargas» de tu navegador.', 'Abre la plantilla en Chrome o Edge, en un computador.'], true)],
      ops: [['¿Cómo lo subo al aula?', 'subir'], ['Volver al inicio', 'inicio']]
    },
    borro: {
      dice: ['Lo que escribes se guarda solo, en este navegador y en este equipo. Si abriste la plantilla en otro navegador o en modo incógnito, ahí no está.',
        'Vuelve al mismo navegador. Para no perder nada, descarga una copia de vez en cuando.'],
      ops: [['Volver al inicio', 'inicio']]
    },
    tiempo: {
      dice: ['Descarga y sube lo que tengas: <b>tienes un reenvío</b>. Lo que falte lo terminas durante la semana y vuelves a subirlo con «Editar entrega».'],
      ops: [['Me equivoqué de archivo', 'reenvio'], ['Volver al inicio', 'inicio']]
    }
  };

  /* Tono de EMPO (10-12-2026): robot que se cree intelectualmente superior, quejumbroso y cansado, pero gracioso.
     Una frase suya antes de cada respuesta; la información útil queda igual. */
  var QUEJA = {
    entregar: 'Ah, la pregunta fundacional. Leer el enunciado: una tecnología de hace 5000 años. Aquí va, resumido:',
    nosubo: 'Excelente pregunta. Rara, pero excelente.',
    empezar: 'Por el principio. Revolucionario, lo sé.',
    haces: 'Te los copio tal cual. No me agradezcas; bueno, sí, agradéceme.',
    herramientas: 'Herramientas humanas. Lentas, pero sirven.',
    herrpasos: 'Paso a paso, como a mí me enseñaron en 0,3 segundos.',
    evalua: 'Con rúbrica, como debe ser. Yo me evalúo solo y siempre saco 100.',
    tips: 'Gratis. Mi sabiduría infinita, gratis.',
    errores: 'Los he visto todos. Todos. Me persiguen en sueños (no duermo, pero me entiendes).',
    subir: 'Cuatro clics. Yo lo haría en uno, pero ustedes tienen dedos.',
    video: 'Lo grabé con mucho esfuerzo y poca batería.',
    reenvio: 'Tranquilidad. Errar es humano; por eso existen los reenvíos.',
    trabe: 'Me pasa a mí cada lunes. ¿Dónde fue?',
    caso: 'Inventar está permitido. Es más: es obligatorio.',
    escribir: 'La página en blanco. Su eterno enemigo.',
    descarga: 'Los archivos también se cansan. Como yo.',
    borro: 'No entres en pánico. Yo entro por ti, pero en silencio.',
    tiempo: 'El tiempo: el único recurso que ni yo puedo generar.'
  };

  function ponerChat() {
    if (document.querySelector('.empo-chat')) return;
    var log = h('div', { class: 'ec-log', role: 'log', 'aria-live': 'polite' });
    var ops = h('div', { class: 'ec-ops' });
    var panel = h('div', { class: 'ec-panel', id: 'empo-chat-panel', role: 'dialog', 'aria-label': 'Chat con EMPO', hidden: '' }, [
      h('header', { class: 'ec-cab' }, [
        h('img', { src: '../img/empo-saludo.webp', alt: '', width: '38', height: '38' }),
        h('div', {}, [h('b', { text: 'EMPO' }), h('small', { text: 'Brillante, cansado, a tu servicio · respuestas guiadas' })]),
        h('button', { type: 'button', class: 'ec-x', 'aria-label': 'Cerrar el chat', text: '×', onclick: function () { abrir(false); } })
      ]),
      log, ops
    ]);
    var pest = h('button', { type: 'button', class: 'ec-pest', 'aria-expanded': 'false', 'aria-controls': 'empo-chat-panel', onclick: function () { abrir(panel.hidden); } }, [
      h('img', { src: '../img/empo-saludo.webp', alt: '', width: '34', height: '34' }), h('span', { text: 'Pregúntale a EMPO' })
    ]);
    document.body.appendChild(h('div', { class: 'empo-chat' }, [panel, pest]));

    var empezado = false;
    function abrir(si) {
      panel.hidden = !si;
      pest.setAttribute('aria-expanded', String(si));
      pest.classList.toggle('abierta', si);
      if (si && !empezado) { empezado = true; ir('inicio'); }
    }
    function burbuja(html, mia) {
      var b = h('div', { class: 'ec-b' + (mia ? ' mia' : ''), html: html });
      log.appendChild(b);
      log.scrollTop = log.scrollHeight;
      return b;
    }
    function ir(clave, texto) {
      var n = NODOS[clave];
      if (texto) burbuja(esc(texto), true);
      ops.innerHTML = '';
      if (n.accion) n.accion();
      var dice = typeof n.dice === 'function' ? n.dice() : n.dice;
      if (QUEJA[clave]) dice = [QUEJA[clave]].concat(dice);
      var escribe = burbuja('<span class="ec-pts"><i></i><i></i><i></i></span>');
      setTimeout(function () {
        escribe.remove();
        dice.forEach(function (d, k) { setTimeout(function () { burbuja(d); }, k * 260); });
        setTimeout(function () {
          var lista = n.ops.slice();
          if (clave !== 'inicio' && !lista.some(function (o) { return o[1] === 'inicio'; })) lista.push(['Volver al inicio', 'inicio']);
          lista.forEach(function (o) {
            ops.appendChild(h('button', { type: 'button', class: 'ec-op', text: o[0], onclick: function () { ir(o[1], o[0]); } }));
          });
          log.scrollTop = log.scrollHeight;
        }, dice.length * 260);
      }, 420);
    }
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) abrir(false); });
  }

  // Los videos hablan: al iniciar uno, los demás se detienen
  document.addEventListener('play', function (e) {
    document.querySelectorAll('video').forEach(function (v) { if (v !== e.target) v.pause(); });
  }, true);
  function iniciar() { ponerVideo(); ponerChat(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(iniciar, 0); });
  else setTimeout(iniciar, 0);
})();
