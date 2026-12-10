/* =====================================================================
   Formulario en línea de una entrega (entrega-m2-1.html … entrega-m3-4.html).
   Arma los campos desde entregas.js, guarda lo escrito en este navegador
   (localStorage) y descarga el Word, el PDF o la planilla hechos aquí
   mismo: nada se envía a ningún servidor.
   ===================================================================== */
(function () {
  'use strict';

  var P = window.PLANTILLAS, D = window.DocumentoEntrega, W = window.WordEntrega, F = window.PdfEntrega,
    X = window.PlanillaEntrega;
  var id = document.body.getAttribute('data-entrega');
  var entrega = P.entregas.filter(function (e) { return e.id === id; })[0];
  var main = document.getElementById('contenido');
  if (!entrega || !main) return;

  var esPlanilla = entrega.formato === 'planilla';
  var cierre = entrega.cierre || {};
  var AY = (window.AYUDAS || {})[id] || {};   // ejemplo, pasos con prompts, kit de práctica y encadenamiento (ayudas.js)
  var EJ = AY.ejemplo || {};
  var HERRAMIENTAS = {
    gemini: { nombre: 'Gemini', url: 'https://gemini.google.com/app' },
    perplexity: { nombre: 'Perplexity', url: 'https://www.perplexity.ai/' },
    notebook: { nombre: 'Gemini Notebook', url: 'https://notebooklm.google.com/' }
  };
  var CLAVE = 'plantillas-taller3-entrega-' + id;
  var CLAVE_PERSONA = 'plantillas-taller3-persona';
  var SVG = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" ' +
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">';
  var ICONO_BAJAR = SVG + '<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/></svg>';
  var ICONO_COPIAR = SVG + '<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/>' +
    '<path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>';
  /* ---------- Ayudas ---------- */
  function h(tag, props, hijos) {
    var el = document.createElement(tag);
    Object.keys(props || {}).forEach(function (k) {
      var v = props[k];
      if (v == null || v === false) return;
      if (k === 'class') el.className = v;
      else if (k === 'text') el.textContent = v;
      else if (k === 'icono') el.insertAdjacentHTML('afterbegin', v);
      else if (k.indexOf('on') === 0) el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v === true ? '' : v);
    });
    (hijos || []).forEach(function (c) {
      if (c != null) el.appendChild(typeof c === 'string' ? document.createTextNode(c) : c);
    });
    return el;
  }
  function idDe(clave) { return 'f-' + clave.replace(/\./g, '-'); }
  function filasDe(cm) { return Math.min(10, Math.max(2, Math.round(cm * 1.6))); }
  function lineasGuia(t) { return t ? t.split(/ {2,}/).join('\n') : null; }
  function leerJSON(clave) {
    try { var s = localStorage.getItem(clave); return s ? JSON.parse(s) : null; } catch (e) { return null; }
  }
  function donde(e) { return 'Módulo ' + e.modulo + ' · Tema ' + e.tema; }

  /* ---------- Encabezado ---------- */
  var blanco = 'entrega-' + id + (esPlanilla ? '.xlsx' : '.docx');
  main.appendChild(h('header', { class: 'encabezado' }, [
    h('p', { class: 'kicker', text: donde(entrega) + ' · ' + entrega.temaNombre }),
    h('h1', { text: entrega.titulo }),
    h('p', { class: 'bajada', text: entrega.bajada }),
    h('p', { class: 'privacidad', text: 'Lo que escribes queda solo en este navegador: se guarda mientras escribes y no se envía a ninguna parte.' }),
    esPlanilla && entrega.sheets ? h('div', { class: 'planilla-guiada' }, [
      h('p', {}, [h('b', { text: 'La forma más fácil: la planilla guiada.' }), ' Escribes solo en lo amarillo, trae un ejemplo ' +
        'resuelto, arma sola el pedido para la IA y un semáforo te dice si la fórmula coincide con tu cálculo a mano.']),
      h('div', { class: 'botones' }, [
        h('a', { class: 'btn', id: 'abrir-sheets', href: entrega.sheets, target: '_blank', rel: 'noopener',
          text: 'Abrir en Google Sheets' }),
        h('a', { class: 'btn sec', href: blanco, download: true, text: 'Descargar en Excel' })
      ]),
      h('p', { class: 'nota-guiada', text: 'Google te pedirá un clic en «Hacer una copia»: la copia queda en tu Drive y es solo ' +
        'tuya. Si prefieres, también puedes completarla aquí abajo y descargarla.' })
    ]) : (window.PLANTILLAS.sinBlanco ? null : h('p', { class: 'en-blanco' }, [
      h('a', { href: blanco, download: true, text: esPlanilla ? 'Planilla en blanco (Excel)' : 'Plantilla en blanco (Word)' }),
      esPlanilla ? ' para completarla en Excel o en Hojas de cálculo de Google.' : ' para completarla en Word o Google Docs.'
    ]))
  ]));

  /* ---------- Ejemplo, vaciar y traer de la entrega anterior ---------- */
  var avisoArriba = h('p', { class: 'aviso-arriba', id: 'aviso-arriba', role: 'status', 'aria-live': 'polite' });
  var botonCargar = h('button', { type: 'button', class: 'btn sec', id: 'cargar-ejemplo', text: 'Cargar ejemplo para editar' });
  var botonVaciar = h('button', { type: 'button', class: 'btn-borrar', id: 'vaciar', text: 'Vaciar los campos' });
  var botonTraer = AY.traer ? h('button', { type: 'button', class: 'btn sec', id: 'traer', text: AY.traer.texto }) : null;
  if (AY.quien) {
    main.appendChild(h('section', { class: 'ayuda-ejemplo', 'aria-label': 'Ejemplo y atajos' }, [
      h('p', {}, ['En gris ves un ejemplo de ', h('b', { text: AY.quien }), ', ficticio. Cárgalo si quieres partir de él y ' +
        'cámbialo por tu propio caso.']),
      h('div', { class: 'botones' }, [botonCargar, botonTraer, botonVaciar]),
      avisoArriba
    ]));
  }

  /* ---------- Paso a paso, con los prompts listos ---------- */
  function decir(el, texto, esError) {
    el.textContent = '';
    el.classList.toggle('alerta', !!esError);
    setTimeout(function () { el.textContent = texto; }, 60);
  }
  if (AY.pasos) {
    main.appendChild(h('section', { class: 'paso-a-paso', 'aria-labelledby': 'titulo-pasos' }, [
      h('h2', { id: 'titulo-pasos', text: 'Cómo la haces, paso a paso' }),
      h('ol', { class: 'pasos' }, AY.pasos.map(function (p, k) {
        var partes = [h('p', { text: p.texto })];
        if (p.prompt) {
          var hta = HERRAMIENTAS[p.abrir || 'gemini'];
          var aviso = h('p', { class: 'aviso-prompt', role: 'status', 'aria-live': 'polite' });
          var boton = h('button', { type: 'button', class: 'btn sec btn-copiar', id: 'prompt-' + (k + 1) },
            [h('span', { text: 'Copiar y abrir ' + hta.nombre })]);
          boton.addEventListener('click', function () {
            var hecho = alPortapapeles(p.prompt);
            window.open(hta.url, '_blank', 'noopener');
            hecho.then(function () {
              decir(aviso, 'Copiado. Pégalo en ' + hta.nombre + ' (Ctrl + V) y cambia lo que está entre [corchetes] por tu caso.');
            }, function () {
              decir(aviso, 'No se pudo copiar: selecciona el texto del recuadro y cópialo con Ctrl + C.', true);
            });
          });
          partes.push(h('div', { class: 'prompt' }, [
            h('p', { class: 'prompt-rotulo', text: 'Prompt sugerido' }),
            h('pre', { class: 'prompt-texto', tabindex: '0', text: p.prompt }),
            h('div', { class: 'botones' }, [boton]),
            aviso
          ]));
        }
        return h('li', {}, [h('div', {}, partes)]);
      }))
    ]));
  }

  /* ---------- Datos de prueba para practicar ---------- */
  if (AY.kit) {
    var kit = AY.kit, dentro = [h('p', { class: 'kit-rotulo', text: window.AYUDAS.KIT })];
    if (kit.intro) dentro.push(h('p', { text: kit.intro }));
    (kit.bloques || []).forEach(function (b) {
      dentro.push(h('div', { class: 'kit-bloque' }, [h('h3', { text: b.titulo }), h('p', { class: 'kit-texto', text: b.texto }),
        b.enlace ? h('p', {}, [h('a', { href: b.enlace, target: '_blank', rel: 'noopener', text: b.enlace })]) : null]));
    });
    if (kit.tabla) {
      dentro.push(h('div', { class: 'kit-tabla' }, [h('table', {}, [
        h('thead', {}, [h('tr', {}, kit.tabla.encabezados.map(function (t) { return h('th', { scope: 'col', text: t }); }))]),
        h('tbody', {}, kit.tabla.filas.map(function (f) {
          return h('tr', {}, f.map(function (t) { return h('td', { text: t }); }));
        }))
      ])]));
    }
    if (kit.planilla) {
      var botonPractica = h('button', { type: 'button', class: 'btn sec', id: 'bajar-practica', icono: ICONO_BAJAR },
        [h('span', { text: 'Descargar la planilla de práctica, ya llena (Excel)' })]);
      var avisoKit = h('p', { class: 'aviso-prompt', role: 'status', 'aria-live': 'polite' });
      botonPractica.addEventListener('click', function () {
        var vals = { pregunta: kit.planilla.pregunta };
        kit.tabla.encabezados.forEach(function (t, j) { vals['tabla-prueba.h.' + j] = t; });
        kit.tabla.filas.forEach(function (f, k) { f.forEach(function (t, j) { vals['tabla-prueba.' + k + '.' + j] = t; }); });
        try {
          descargar(X.crear(entrega, vals), kit.planilla.archivo, X.TIPO);
          decir(avisoKit, 'Listo: se descargó ' + kit.planilla.archivo + '. Practica ahí; para tu entrega, usa la planilla de abajo con tu propio caso.');
        } catch (e) {
          if (window.console) console.error(e);
          decir(avisoKit, 'No se pudo crear la planilla. Prueba con otro navegador.', true);
        }
      });
      dentro.push(h('div', { class: 'botones' }, [botonPractica]), avisoKit);
    }
    main.appendChild(h('details', { class: 'kit', id: 'kit' }, [
      h('summary', { text: '¿No tienes un caso a mano? Usa estos datos de prueba' }), h('div', { class: 'kit-cuerpo' }, dentro)
    ]));
  }

  /* ---------- Formulario ---------- */
  var form = h('form', { class: 'formulario', id: 'formulario', novalidate: true, autocomplete: 'off',
    onsubmit: function (e) { e.preventDefault(); } });

  function campoTexto(clave, etiqueta, autocompletar) {
    return h('div', { class: 'campo' }, [
      h('label', { for: idDe(clave), text: etiqueta }),
      h('input', { type: 'text', id: idDe(clave), 'data-clave': clave, autocomplete: autocompletar, maxlength: 120 })
    ]);
  }
  form.appendChild(h('fieldset', { class: 'persona' }, [
    h('legend', { class: 'vh', text: 'Tus datos' }),
    campoTexto('nombre', 'Nombre', 'name'),
    campoTexto('cargo', 'Cargo', 'organization-title')
  ]));

  function areaTexto(clave, filas, extra) {
    var props = { id: idDe(clave), 'data-clave': clave, rows: filas, spellcheck: 'true' };
    Object.keys(extra || {}).forEach(function (k) { props[k] = extra[k]; });
    return h('textarea', props);
  }

  var copiar = entrega.copiar || [];
  var botonesCopiar = [];
  function botonCopiar(c) {
    var b = h('button', { type: 'button', class: 'btn sec btn-copiar', id: c.id, icono: ICONO_COPIAR }, [h('span', { text: c.texto })]);
    b.addEventListener('click', function () { copiarPartes(c); });
    botonesCopiar.push(b);
    return b;
  }

  var contadores = [];   // recuadros con un largo pedido en líneas
  var nivel = 'h2';      // título de cada parte; bajo una sección pasa a h3

  entrega.partes.forEach(function (parte) {
    if (parte.tipo === 'seccion') {
      nivel = 'h3';
      form.appendChild(h('div', { class: 'seccion' }, [
        h('h2', { class: 'seccion-titulo', text: parte.titulo }),
        parte.nota ? h('p', { class: 'seccion-nota', text: parte.nota }) : null
      ]));
      return;
    }
    var bloque = h('div', { class: 'parte parte-' + parte.tipo + (parte.soloEnLinea ? ' solo-en-linea' : '') });
    var idNota = parte.nota ? 'nota-' + parte.id : null;
    var marca = parte.soloEnLinea ? h('span', { class: 'marca-linea', text: 'No va en tu archivo' }) : null;

    if (parte.tipo === 'caja') {
      bloque.appendChild(h(nivel, { class: 'parte-titulo' }, [h('label', { for: idDe(parte.id), text: parte.titulo }), marca]));
      if (parte.nota) bloque.appendChild(h('p', { class: 'nota', id: idNota, text: parte.nota }));
      bloque.appendChild(areaTexto(parte.id, filasDe(parte.alto), {
        'aria-describedby': idNota,
        placeholder: EJ[parte.id] || lineasGuia(parte.guia),   // el ejemplo en gris; nunca va al archivo
        spellcheck: parte.comoTexto ? 'false' : 'true',
        class: parte.comoTexto ? 'mono' : null
      }));
      if (parte.lineas) {
        var contador = h('p', { class: 'lineas', id: 'lineas-' + parte.id, 'aria-live': 'polite' });
        bloque.appendChild(contador);
        contadores.push({ parte: parte, el: contador });
      }
      if (parte.resultado && esPlanilla) {
        bloque.appendChild(h('p', { class: 'en-la-planilla' }, ['En la planilla, aplícala en la celda de resultado (' +
          X.ubicacion(entrega).resultado + ') y compara lo que da con tu comprobación a mano.']));
      }
    } else if (parte.tipo === 'planilla') {
      var u = X.ubicacion(entrega).tabla;
      bloque.appendChild(h(nivel, { class: 'parte-titulo', text: parte.titulo }));
      if (parte.nota) bloque.appendChild(h('p', { class: 'nota', text: parte.nota }));
      var mini = h('div', { class: 'mini-planilla', 'aria-hidden': 'true' });
      for (var k = 0; k < parte.columnas * 4; k++) mini.appendChild(h('span', { class: k < parte.columnas ? 'enc' : '' }));
      bloque.appendChild(h('div', { class: 'en-la-planilla con-dibujo' }, [mini, h('p', {}, [
        'Esta tabla la llenas en la planilla que descargas abajo, porque ahí se aplica la fórmula: tus columnas van en la fila ' +
        u.encabezado + ' y tus datos, de la fila ' + u.desde + ' a la ' + u.hasta + '.'])]));
    } else {
      var idTitulo = 'titulo-' + parte.id;
      bloque.appendChild(h(nivel, { class: 'parte-titulo', id: idTitulo }, [parte.titulo, marca]));
      if (parte.nota) bloque.appendChild(h('p', { class: 'nota', id: idNota, text: parte.nota }));
      var conRotulo = parte.columnas.some(function (c) { return c.rotulo; });
      var totalCm = parte.columnas.reduce(function (s, c) { return s + c.ancho; }, 0);
      var tabla = h('table', { class: 'tabla' + (parte.sinEncabezado ? ' sin-encabezado' : ''),
        'aria-labelledby': idTitulo, 'aria-describedby': idNota });
      tabla.appendChild(h('colgroup', {}, parte.columnas.map(function (c) {
        return h('col', { style: 'width:' + (c.ancho / totalCm * 100).toFixed(1) + '%' });
      })));
      if (!parte.sinEncabezado) {
        tabla.appendChild(h('thead', {}, [h('tr', {}, parte.columnas.map(function (c) {
          return c.rotulo ? h('td', { class: 'esquina' }) : h('th', { scope: 'col', text: c.encabezado });
        }))]));
      }
      var cuerpo = h('tbody');
      parte.filas.forEach(function (fila, i) {
        var nombreFila = fila.rotulo && conRotulo ? fila.rotulo : (fila.nombre || '');
        var tr = h('tr');
        // Título de la tarjeta en el celular (en pantalla ancha no se ve: las columnas ya lo dicen)
        if (!conRotulo && (fila.nombre || fila.titulo)) {
          tr.appendChild(h('th', { scope: 'row', class: 'fila-nombre' }, [fila.nombre || fila.titulo,
            fila.opcional ? h('span', { class: 'opcional', text: ' (si la tienes)' }) : null]));
        }
        parte.columnas.forEach(function (col, j) {
          if (col.rotulo) {
            tr.appendChild(h('th', { scope: 'row', class: 'rotulo-fila' }, [fila.rotulo,
              fila.opcional ? h('span', { class: 'opcional', text: ' (si lo tienes)' }) : null]));
            return;
          }
          var clave = parte.id + '.' + i + '.' + j;
          var etiqueta = h('label', { class: 'rotulo-celda', for: idDe(clave) });
          if (col.prefijo) {
            etiqueta.appendChild(document.createTextNode(col.encabezado));
            etiqueta.appendChild(h('span', { class: 'vh', text: ' ' + (i + 1) }));
          } else if (nombreFila) {
            etiqueta.appendChild(h('span', { class: 'vh', text: nombreFila + (col.encabezado ? ' · ' : '') }));
            etiqueta.appendChild(document.createTextNode(col.encabezado));
          } else {
            etiqueta.appendChild(document.createTextNode(col.encabezado));
            etiqueta.appendChild(h('span', { class: 'vh', text: ', fila ' + (i + 1) }));
          }
          var control;
          if (col.opciones) {
            control = h('select', { id: idDe(clave), 'data-clave': clave }, [h('option', { value: '', text: 'Elige…' })]
              .concat(col.opciones.map(function (o) { return h('option', { value: o, text: o }); })));
          } else {
            // En una fila opcional sin columna de rótulo, el primer recuadro lo dice (en el celular lo dice la tarjeta)
            var guia = EJ[clave] || (col.guia ? lineasGuia(col.guia) : (fila.opcional && !conRotulo && col.prefijo ? 'Opcional' : null));
            control = areaTexto(clave, filasDe(fila.alto || parte.alto), col.enlace ? {
              spellcheck: 'false', autocapitalize: 'off', autocorrect: 'off', placeholder: EJ[clave] || 'https://…'
            } : { placeholder: guia });
          }
          tr.appendChild(h('td', {}, [etiqueta, control]));
        });
        cuerpo.appendChild(tr);
      });
      tabla.appendChild(cuerpo);
      bloque.appendChild(h('div', { class: 'tabla-marco' }, [tabla]));
    }
    copiar.filter(function (c) { return c.junto === parte.id; }).forEach(function (c) {
      bloque.appendChild(h('div', { class: 'botones copiar-junto' }, [botonCopiar(c)]));
    });
    form.appendChild(bloque);
  });
  main.appendChild(form);

  /* ---------- Descargar, guardar y borrar ---------- */
  function botonBajar(idBoton, texto) {
    return h('button', { type: 'button', class: 'btn', id: idBoton, icono: ICONO_BAJAR }, [h('span', { text: texto })]);
  }
  var botonWord = esPlanilla ? null : botonBajar('bajar-word', 'Descargar Word');
  var botonPdf = esPlanilla ? null : botonBajar('bajar-pdf', 'Descargar PDF');
  var botonXlsx = esPlanilla ? botonBajar('bajar-xlsx', 'Descargar planilla (Excel)') : null;
  var estadoPaginas = esPlanilla ? null : h('p', { class: 'paginas', id: 'paginas' });
  var anuncio = h('p', { class: 'anuncio', id: 'anuncio', role: 'status', 'aria-live': 'polite' });
  var estadoGuardado = h('span', { id: 'guardado' });
  var botonBorrar = h('button', { type: 'button', class: 'btn-borrar', id: 'borrar', 'aria-expanded': 'false',
    'aria-controls': 'confirmar', text: 'Borrar todo' });
  var borrarSi = h('button', { type: 'button', class: 'btn peligro', id: 'borrar-si', text: 'Sí, borrar todo' });
  var borrarNo = h('button', { type: 'button', class: 'btn sec', id: 'borrar-no', text: 'Cancelar' });
  var confirmar = h('div', { class: 'confirmar', id: 'confirmar', role: 'group', 'aria-labelledby': 'confirmar-texto', hidden: true }, [
    h('p', { id: 'confirmar-texto', text: '¿Borrar todas tus respuestas de esta entrega? No se puede deshacer.' }),
    h('div', { class: 'botones' }, [borrarSi, borrarNo])
  ]);

  var enCierre = copiar.filter(function (c) { return !c.junto; }).map(botonCopiar);
  main.appendChild(h('section', { class: 'cierre', 'aria-labelledby': 'titulo-descargar' }, [
    h('h2', { class: 'cierre-titulo', id: 'titulo-descargar', text: cierre.titulo || 'Descarga tu entrega' }),
    cierre.pasos ? h('ol', { class: 'pasos pasos-cierre' }, cierre.pasos.map(function (t) { return h('li', {}, [h('span', { text: t })]); })) : null,
    enCierre.length ? h('div', { class: 'botones' }, enCierre) : null,
    cierre.descargas ? h('p', { class: 'otra-forma', text: cierre.descargas }) : null,
    h('div', { class: 'botones' }, esPlanilla ? [botonXlsx] : [botonWord, botonPdf]),
    estadoPaginas,
    anuncio,
    cierre.caminos ? h('div', { class: 'caminos' }, cierre.caminos.map(function (c) {
      return h('div', { class: 'camino' }, [h('h3', { text: c.titulo }), h('p', { text: c.texto })]);
    })) : null,
    h('div', { class: 'guardado' }, [estadoGuardado, botonBorrar]),
    confirmar
  ]));

  /* ---------- Dónde se sube ---------- */
  function paso(partes) { return h('li', {}, [h('span', {}, partes)]); }
  function negrita(t) { return h('b', { text: t }); }
  var nombreAula = 'Entrega y revisión docente: ' + entrega.titulo;
  main.appendChild(h('section', { class: 'donde', 'aria-labelledby': 'titulo-donde' }, [
    h('h2', { id: 'titulo-donde', text: 'Dónde se sube' }),
    h('p', { class: 'ruta' }, ['Aula · ', donde(entrega), ' · Entrega y revisión docente']),
    h('ol', { class: 'pasos' }, [
      paso(['Entra al aula: ', negrita(P.aula), '.']),
      paso(['Abre ', negrita('Módulo ' + entrega.modulo), '.']),
      paso(['Entra en ', negrita('Tema ' + entrega.tema + ' · ' + entrega.temaNombre), '.']),
      paso(['Abre ', negrita('«' + nombreAula + '»'), '.']),
      paso(['Pulsa ', negrita('«Agregar entrega»'), '.']),
      paso([entrega.subir]),
      paso(['Pulsa ', negrita('«Guardar cambios»'), '.'])
    ]),
    h('figure', { class: 'captura' }, [
      h('a', { class: 'captura-marco', href: '../img/aula-entrega.jpg', target: '_blank', rel: 'noopener' }, [
        h('img', { src: '../img/aula-entrega.jpg', width: 1536, height: 639,
          alt: 'Página «Entrega y revisión docente» del aula, vista de estudiante: instrucciones de entrega y, debajo, ' +
            'el botón «Agregar entrega», marcado con un recuadro.' }),
        h('span', { class: 'marca-boton', 'aria-hidden': 'true' })
      ]),
      h('figcaption', { text: 'En la imagen, la entrega del tema 1 del módulo 1: la tuya tiene su propio título y el mismo ' +
        'botón «Agregar entrega». Toca la imagen para verla en grande.' })
    ])
  ]));

  /* ---------- Entre entregas ---------- */
  var orden = P.entregas.indexOf(entrega);
  var anterior = P.entregas[orden - 1], siguiente = P.entregas[orden + 1];
  main.appendChild(h('nav', { class: 'otras', 'aria-label': 'Otras entregas' }, [
    anterior ? h('a', { href: 'entrega-' + anterior.id + '.html', rel: 'prev' }, [h('span', { text: '← ' + donde(anterior) }), h('b', { text: anterior.titulo })]) : h('span'),
    siguiente ? h('a', { href: 'entrega-' + siguiente.id + '.html', rel: 'next', class: 'sig' }, [h('span', { text: donde(siguiente) + ' →' }), h('b', { text: siguiente.titulo })]) : h('span')
  ]));

  /* ---------- Comportamiento ---------- */
  var campos = Array.prototype.slice.call(form.querySelectorAll('[data-clave]'));
  var areas = campos.filter(function (el) { return el.tagName === 'TEXTAREA'; });

  function leerCampos() {
    var c = {};
    campos.forEach(function (el) { c[el.getAttribute('data-clave')] = el.value; });
    return c;
  }
  function aplicar(valores) {
    campos.forEach(function (el) {
      var v = valores[el.getAttribute('data-clave')];
      if (typeof v !== 'string') return;
      el.value = v;
      if (el.tagName === 'SELECT' && el.value !== v) el.value = '';
    });
  }

  /* Los recuadros crecen con el texto, como en Word */
  function ajustar(t) {
    t.style.height = 'auto';
    // Vacío, el recuadro mide lo que su ejemplo en gris, para que se lea entero
    var vacio = !t.value && t.placeholder;
    if (vacio) t.value = t.placeholder;
    t.style.height = (t.scrollHeight + t.offsetHeight - t.clientHeight) + 'px';
    if (vacio) t.value = '';
  }
  function ajustarTodo() { areas.forEach(ajustar); }
  areas.forEach(function (t) { t.classList.add('crece'); });

  function hora(ms) {
    var d = new Date(ms);
    return d.getHours() + ':' + ('0' + d.getMinutes()).slice(-2);
  }
  function dia(ms) { return new Date(ms).toLocaleDateString('es-CL', { day: 'numeric', month: 'long' }); }

  function guardar() {
    clearTimeout(temporizador);
    var c = leerCampos();
    // Solo con nombre y cargo (que se llenan solos desde otra entrega) no hay nada que guardar de esta entrega
    var vacio = Object.keys(c).every(function (k) { return k === 'nombre' || k === 'cargo' || !c[k].trim(); });
    try {
      if (vacio) localStorage.removeItem(CLAVE);
      else localStorage.setItem(CLAVE, JSON.stringify({ version: 1, guardado: Date.now(), campos: c }));
      if (c.nombre.trim() || c.cargo.trim()) {
        localStorage.setItem(CLAVE_PERSONA, JSON.stringify({ nombre: c.nombre, cargo: c.cargo }));
      }
      estadoGuardado.textContent = vacio ? 'Se guarda en este navegador mientras escribes.' : 'Guardado en este navegador a las ' + hora(Date.now()) + '.';
      estadoGuardado.className = '';
    } catch (e) {
      estadoGuardado.textContent = 'Este navegador no deja guardar: descarga tu archivo antes de cerrar la página.';
      estadoGuardado.className = 'alerta';
    }
  }

  /* Cuántas páginas ocupa el archivo con lo escrito, según lo que pide el aula */
  function textoPaginas(total) {
    var llevas = 'Con lo que llevas, el archivo ocupa ';
    var porParte = { dos: 2, tres: 3 }[entrega.paginas];
    if (porParte) {
      return total <= porParte ? { t: 'Con lo que llevas, cada parte cabe en su página.' }
        : { t: llevas + total + ' páginas: acorta tus respuestas para que cada parte quepa en una página.', alerta: true };
    }
    if (entrega.paginas === 2) {
      if (total <= 2) return { t: llevas + (total === 1 ? 'una página' : '2 páginas') + ' (el aula pide de 1 a 2).' };
      return { t: llevas + total + ' páginas. El aula pide de 1 a 2: acorta tus respuestas.', alerta: true };
    }
    return total <= 1 ? { t: llevas + 'una página.' }
      : { t: llevas + total + ' páginas. El aula pide una: acorta tus respuestas.', alerta: true };
  }

  function actualizarPaginas() {
    clearTimeout(temporizadorPaginas);
    if (estadoPaginas) {
      try {
        var r = textoPaginas(F.paginas(D.construir(entrega, leerCampos())));
        estadoPaginas.textContent = r.t;
        estadoPaginas.classList.toggle('alerta', !!r.alerta);
      } catch (e) {
        estadoPaginas.textContent = '';
      }
    }
    contadores.forEach(function (c) {
      var texto = D.limpio(document.getElementById(idDe(c.parte.id)).value);
      var min = c.parte.lineas[0], max = c.parte.lineas[1];
      if (!texto) {
        c.el.textContent = 'Se piden de ' + min + ' a ' + max + ' líneas.';
        c.el.classList.remove('alerta');
        return;
      }
      var n = F.lineas(texto, D.ANCHO_TEXTO);
      c.el.textContent = 'En el archivo, ocupa ' + n + (n === 1 ? ' línea' : ' líneas') + ' (se piden de ' + min + ' a ' + max + ').';
      c.el.classList.toggle('alerta', n < min || n > max);
    });
  }

  var temporizador = 0, temporizadorPaginas = 0;
  form.addEventListener('input', function (e) {
    if (e.target.tagName === 'TEXTAREA') ajustar(e.target);
    clearTimeout(temporizador);
    temporizador = setTimeout(guardar, 400);
    clearTimeout(temporizadorPaginas);
    temporizadorPaginas = setTimeout(actualizarPaginas, 500);
  });
  form.addEventListener('change', function () { guardar(); actualizarPaginas(); });
  window.addEventListener('pagehide', guardar);
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') guardar(); });
  var temporizadorAncho = 0;
  window.addEventListener('resize', function () { clearTimeout(temporizadorAncho); temporizadorAncho = setTimeout(ajustarTodo, 150); });

  function anunciar(texto, esError) {
    anuncio.textContent = '';
    anuncio.className = 'anuncio' + (esError ? ' alerta' : '');
    setTimeout(function () { anuncio.textContent = texto; }, 60);
  }

  function descargar(bytes, nombre, tipo) {
    var url = URL.createObjectURL(new Blob([bytes], { type: tipo }));
    var a = h('a', { href: url, download: nombre, hidden: true });
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 60000);
  }

  function bajar(extension) {
    guardar();
    try {
      var c = leerCampos();
      var nombre = D.nombreArchivo(entrega, c.nombre, extension);
      if (extension === 'xlsx') descargar(X.crear(entrega, c), nombre, X.TIPO);
      else if (extension === 'docx') descargar(W.crear(D.construir(entrega, c)), nombre, W.TIPO);
      else descargar(F.crear(D.construir(entrega, c)), nombre, F.TIPO);
      var iguales = camposComoEjemplo();
      if (iguales) {
        anunciar('Se descargó ' + nombre + ', pero ' + (iguales === 1 ? 'un campo sigue' : iguales + ' campos siguen') +
          ' igual al ejemplo. Reemplaza el ejemplo por tu propio caso antes de subirlo.', true);
      } else {
        anunciar('Listo: se descargó ' + nombre + '. Búscalo en la carpeta de descargas.');
      }
    } catch (e) {
      if (window.console) console.error(e);
      anunciar('No se pudo crear el archivo. Prueba con otro navegador o usa la ' +
        (esPlanilla ? 'planilla en blanco (Excel).' : 'plantilla en blanco (Word).'), true);
    }
  }
  if (botonWord) botonWord.addEventListener('click', function () { bajar('docx'); });
  if (botonPdf) botonPdf.addEventListener('click', function () { bajar('pdf'); });
  if (botonXlsx) botonXlsx.addEventListener('click', function () { bajar('xlsx'); });

  /* ---------- Ejemplo: cargar, vaciar y avisar si quedó igual ---------- */
  function propios() { return campos.filter(function (el) { var k = el.getAttribute('data-clave'); return k !== 'nombre' && k !== 'cargo'; }); }
  function hayTexto() { return propios().some(function (el) { return el.value.trim(); }); }
  function camposComoEjemplo() {
    return propios().filter(function (el) {
      var ej = EJ[el.getAttribute('data-clave')];
      return ej && D.limpio(el.value) === D.limpio(ej);
    }).length;
  }
  function trasCambio() { ajustarTodo(); guardar(); actualizarPaginas(); }
  botonCargar.addEventListener('click', function () {
    if (hayTexto() && !window.confirm('Cargar el ejemplo reemplaza lo que ya escribiste en esta entrega. ¿Seguir?')) return;
    propios().forEach(function (el) {
      var ej = EJ[el.getAttribute('data-clave')];
      el.value = ej || '';
    });
    trasCambio();
    decir(avisoArriba, 'Cargaste el ejemplo de ' + AY.quien + '. Cámbialo por tu propio caso: si queda igual, te avisaremos al descargar.');
  });
  botonVaciar.addEventListener('click', function () {
    if (!hayTexto()) { decir(avisoArriba, 'Los campos ya están vacíos.'); return; }
    if (!window.confirm('¿Vaciar todos los campos de esta entrega? Tu nombre y tu cargo se mantienen.')) return;
    propios().forEach(function (el) { el.value = ''; });
    trasCambio();
    decir(avisoArriba, 'Vaciaste los campos de esta entrega.');
  });

  /* ---------- Traer lo guardado de la entrega anterior (mismo navegador) ---------- */
  if (botonTraer) {
    botonTraer.addEventListener('click', function () {
      var t = AY.traer, origen = P.entregas.filter(function (e) { return e.id === t.desde; })[0];
      var nombreOrigen = 'la entrega del tema ' + origen.tema + ' («' + origen.titulo + '»)';
      var guardadoOrigen = leerJSON('plantillas-taller3-entrega-' + t.desde);
      var nuevos = guardadoOrigen && guardadoOrigen.campos ? t.armar(guardadoOrigen.campos) : null;
      if (!nuevos) {
        decir(avisoArriba, 'En este navegador no hay nada guardado de ' + nombreOrigen + ' para traer (' + t.falta + '). ' +
          'Complétala primero en este mismo navegador, desde «Todas las entregas», o escribe aquí directamente.', true);
        return;
      }
      var pisa = Object.keys(nuevos).some(function (k) {
        var el = document.getElementById(idDe(k));
        return el && el.value.trim();
      });
      if (pisa && !window.confirm('Algunos campos ya tienen texto y se van a reemplazar con lo de ' + nombreOrigen + '. ¿Seguir?')) return;
      Object.keys(nuevos).forEach(function (k) {
        var el = document.getElementById(idDe(k));
        if (el) el.value = nuevos[k];
      });
      trasCambio();
      decir(avisoArriba, 'Trajiste ' + t.falta + ' de ' + nombreOrigen + '.' + (t.despues ? ' ' + t.despues : ' Revísalo y ajústalo a esta entrega.'));
    });
  }

  /* ---------- Copiar partes para pegarlas en las láminas ---------- */
  /* El pedido para la IA con el texto de las láminas, un bloque por lámina separado por --- (entrega del tema 3 del módulo 2) */
  function textoLaminas(c, valores) {
    var v = function (k) { return D.limpio(valores[k]); };
    var una = function (t) { return t.replace(/\s*\n\s*/g, ' '); };
    var bloques = [], inicio = [], hay = false;
    function cerrarInicio() { if (inicio.length) { bloques.push([c.inicio].concat(inicio).join('\n')); inicio = []; } }
    c.partes.forEach(function (idParte) {
      var parte = entrega.partes.filter(function (p) { return p.id === idParte; })[0];
      if (!parte) return;
      if (parte.tipo === 'caja') {
        var t = v(parte.id);
        if (t) { hay = true; inicio.push(parte.titulo + ': ' + una(t)); }
        return;
      }
      cerrarInicio();
      var cols = parte.columnas.map(function (col, j) { return j; }).filter(function (j) { return !parte.columnas[j].rotulo; });
      if (parte.id === c.porFila) {
        parte.filas.forEach(function (fila, i) {
          var tit = una(v(parte.id + '.' + i + '.' + cols[0]));
          var vin = v(parte.id + '.' + i + '.' + cols[1]).split('\n')
            .map(function (l) { return l.replace(/^\s*[-•*·–]\s*/, '').trim(); }).filter(Boolean);
          if (!tit && !vin.length) return;
          hay = true;
          bloques.push([tit || fila.rotulo].concat(vin.map(function (l) { return '- ' + l; })).join('\n'));
        });
        return;
      }
      var lineas = [parte.titulo];
      parte.filas.forEach(function (fila, i) {
        var vals = cols.map(function (j) { return una(v(parte.id + '.' + i + '.' + j)); });
        if (!vals.some(Boolean)) return;
        hay = true;
        lineas.push(fila.rotulo + '. ' + cols.map(function (j, k) { return parte.columnas[j].encabezado + ': ' + vals[k]; }).join(' → '));
      });
      if (lineas.length > 1) bloques.push(lineas.join('\n'));
    });
    cerrarInicio();
    return hay ? c.pedido + '\n\n' + bloques.join('\n---\n') : '';
  }
  function textoParaCopiar(c) {
    var valores = leerCampos(), lineas = [], algo = false;
    if (c.formato === 'laminas') return textoLaminas(c, valores);
    c.partes.forEach(function (idParte) {
      var parte = entrega.partes.filter(function (p) { return p.id === idParte; })[0];
      if (!parte) return;
      if (parte.tipo === 'caja') {
        var t = D.limpio(valores[parte.id]);
        if (t) algo = true;
        lineas.push(parte.titulo + ': ' + t);
        return;
      }
      if (c.conTitulo) lineas.push(parte.titulo);
      var cols = parte.columnas.map(function (col, j) { return { col: col, j: j }; }).filter(function (x) { return !x.col.rotulo; });
      parte.filas.forEach(function (fila, i) {
        var vals = cols.map(function (x) { return D.limpio(valores[parte.id + '.' + i + '.' + x.j]).replace(/\s*\n\s*/g, ' '); });
        if (!vals.some(Boolean)) return;
        algo = true;
        lineas.push(cols.length === 1 ? fila.rotulo + ': ' + vals[0]
          : fila.rotulo + '. ' + cols.map(function (x, k) { return x.col.encabezado + ': ' + vals[k]; }).join(' → '));
      });
    });
    return algo ? lineas.join('\n') : '';
  }
  function alPortapapeles(texto) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(texto);
    return new Promise(function (ok, falla) {
      var t = h('textarea', { readonly: true, class: 'fuera' });
      t.value = texto;
      document.body.appendChild(t);
      t.select();
      try { if (document.execCommand('copy')) ok(); else falla(new Error('copy')); } catch (e) { falla(e); }
      t.remove();
    });
  }
  function copiarPartes(c) {
    var texto = textoParaCopiar(c);
    if (!texto) { anunciar('Todavía no hay nada que copiar: escribe primero esa parte.', true); return; }
    alPortapapeles(texto).then(function () { anunciar(c.listo); }, function () {
      anunciar('Este navegador no dejó copiar. Selecciona el texto y cópialo con Ctrl + C.', true);
    });
  }

  function abrirConfirmacion(abrir) {
    confirmar.hidden = !abrir;
    botonBorrar.setAttribute('aria-expanded', String(abrir));
    if (abrir) borrarNo.focus();
  }
  botonBorrar.addEventListener('click', function () { abrirConfirmacion(confirmar.hidden); });
  borrarNo.addEventListener('click', function () { abrirConfirmacion(false); botonBorrar.focus(); });
  confirmar.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { abrirConfirmacion(false); botonBorrar.focus(); }
  });
  borrarSi.addEventListener('click', function () {
    clearTimeout(temporizador);
    campos.forEach(function (el) { el.value = ''; });
    try { localStorage.removeItem(CLAVE); localStorage.removeItem(CLAVE_PERSONA); } catch (e) { /* sin almacenamiento */ }
    abrirConfirmacion(false);
    ajustarTodo();
    actualizarPaginas();
    estadoGuardado.textContent = 'Se guarda en este navegador mientras escribes.';
    estadoGuardado.className = '';
    anunciar('Se borraron tus respuestas de esta entrega.');
    document.getElementById(idDe('nombre')).focus();
  });

  /* ---------- Al abrir: recuperar lo guardado ---------- */
  var guardado = leerJSON(CLAVE);
  if (guardado && guardado.campos) {
    aplicar(guardado.campos);
    estadoGuardado.textContent = 'Recuperado: lo guardaste en este navegador el ' + dia(guardado.guardado) + ' a las ' + hora(guardado.guardado) + '.';
  } else {
    var persona = leerJSON(CLAVE_PERSONA);
    if (persona) aplicar({ nombre: persona.nombre || '', cargo: persona.cargo || '' });
    estadoGuardado.textContent = 'Se guarda en este navegador mientras escribes.';
  }
  ajustarTodo();
  actualizarPaginas();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(ajustarTodo);
})();
