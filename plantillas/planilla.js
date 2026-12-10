/* =====================================================================
   Planilla Excel (.xlsx) hecha en el navegador, sin bibliotecas externas,
   para la entrega que se sube como planilla (formato: 'planilla').
   Como el .docx, un .xlsx es un .zip con archivos XML: se arma aquí y se
   empaqueta sin comprimir con el zip de word.js (con su CRC-32).

   Una sola hoja, «Entrega», con lo que pide el aula en la misma hoja:
   la pregunta, la tabla de prueba en blanco (la persona la llena ahí,
   porque ahí se aplica la fórmula), la comprobación a mano, la fórmula
   que propuso la IA (guardada como texto) con la celda donde se aplica,
   y el error que se encontró o corrigió. hacer_plantillas.py arma la
   misma hoja en blanco (entrega-m2-4.xlsx): si cambias el diseño aquí,
   cámbialo también allá.
   ===================================================================== */
(function () {
  'use strict';

  var W = window.WordEntrega, D = window.DocumentoEntrega;
  var COLS = ['A', 'B', 'C', 'D', 'E', 'F'];
  var NS = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main';
  var NS_R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships';
  var REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/';
  var DECL = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n';

  /* Índices de los estilos de celda (cellXfs de ESTILOS) */
  var S = { normal: 0, cabecera: 1, titulo: 2, bajada: 3, etiqueta: 4, nota: 5, respuesta: 6, texto: 7,
    encabezado: 8, celda: 9, rotulo: 10, resultado: 11, aviso: 12, campo: 13 };

  /* Excel no agranda solo las filas con celdas combinadas: el alto se calcula por el largo del texto
     (caracteres que caben en una línea del ancho combinado, con esa letra). */
  function altoTexto(texto, porLinea, altoLinea, minimo) {
    var lineas = 0;
    String(texto || '').split('\n').forEach(function (l) { lineas += Math.max(1, Math.ceil(l.length / porLinea)); });
    return Math.max(minimo, Math.round(lineas * altoLinea + 4));
  }
  function minimo(cm) { return Math.max(20, Math.round(cm * 34)); }
  function frase(t) {
    t = String(t || '');
    return t.charAt(0).toUpperCase() + t.slice(1) + (/[.!?]$/.test(t) ? '' : '.');
  }

  /* Diseño de la hoja: filas (alto en puntos y celdas con su estilo y texto) y celdas combinadas. */
  function disenar(entrega, valores) {
    valores = valores || {};
    var v = function (clave) { return D.limpio(valores[clave]); };
    var filas = {}, combinadas = [], info = {};
    var r;

    function fila(n) { return filas[n] || (filas[n] = { alto: 0, celdas: {} }); }
    function celda(n, col, s, texto) { fila(n).celdas[col] = { s: s, texto: texto || '' }; }
    function alto(n, pt) { fila(n).alto = pt; }
    function franja(n, desde, hasta, s, texto) {
      var i0 = COLS.indexOf(desde), i1 = COLS.indexOf(hasta);
      for (var i = i0; i <= i1; i++) celda(n, COLS[i], s, i === i0 ? texto : '');
      if (i1 > i0) combinadas.push(desde + n + ':' + hasta + n);
    }

    franja(1, 'A', 'F', S.cabecera, entrega.cabecera); alto(1, 15);
    franja(2, 'A', 'F', S.titulo, entrega.titulo); alto(2, 24);
    franja(3, 'A', 'F', S.bajada, entrega.bajada); alto(3, altoTexto(entrega.bajada, 110, 12.5, 26));
    celda(4, 'A', S.campo, 'Nombre'); franja(4, 'B', 'C', S.respuesta, v('nombre').replace(/\s+/g, ' '));
    celda(4, 'D', S.campo, 'Cargo'); franja(4, 'E', 'F', S.respuesta, v('cargo').replace(/\s+/g, ' '));
    alto(4, 20);
    r = 6;

    entrega.partes.forEach(function (parte) {
      if (parte.soloEnLinea || parte.tipo === 'seccion') return;
      franja(r, 'A', 'F', S.etiqueta, parte.titulo); alto(r, 18); r++;

      if (parte.tipo === 'planilla') {
        var enc = r + 1;
        var nota = frase(parte.nota) + ' Tus columnas van en la fila ' + enc + ' y tus datos, de la fila ' +
          (enc + 1) + ' a la ' + (enc + parte.filas) + '.';
        franja(r, 'A', 'F', S.nota, nota); alto(r, altoTexto(nota, 118, 12, 14)); r++;
        // En blanco, salvo la planilla de práctica: encabezados en «id.h.columna» y datos en «id.fila.columna»
        COLS.forEach(function (c, j) { celda(r, c, S.encabezado, v(parte.id + '.h.' + j)); }); alto(r, 20); r++;
        for (var k = 0; k < parte.filas; k++) {
          COLS.forEach(function (c, j) { celda(r, c, S.celda, v(parte.id + '.' + k + '.' + j)); }); alto(r, 18); r++;
        }
        info.tabla = { encabezado: enc, desde: enc + 1, hasta: enc + parte.filas };
        r++;
        return;
      }

      if (parte.nota) {
        var n = frase(parte.nota);
        franja(r, 'A', 'F', S.nota, n); alto(r, altoTexto(n, 118, 12, 14)); r++;
      }

      if (parte.tipo === 'caja') {
        var texto = v(parte.id);
        franja(r, 'A', 'F', parte.comoTexto ? S.texto : S.respuesta, texto);
        alto(r, altoTexto(texto, 100, 13.5, minimo(parte.alto)));
        if (!info.primera) info.primera = 'A' + r;
        r++;
        if (parte.resultado) {
          celda(r, 'A', S.rotulo, 'Resultado de la fórmula');
          celda(r, 'B', S.resultado, '');
          franja(r, 'C', 'F', S.nota, 'Aplica aquí la fórmula (celda B' + r + ') o en la celda que le indicaste a la IA, ' +
            'y compara el resultado con tu comprobación a mano.');
          alto(r, 30);
          info.resultado = 'B' + r;
          r++;
        }
        r++;
        return;
      }

      /* Tabla de rótulo y respuesta: el rótulo en A y la respuesta en B:F */
      var j = parte.columnas.map(function (c) { return !c.rotulo; }).indexOf(true);
      parte.filas.forEach(function (f, i) {
        var t = v(parte.id + '.' + i + '.' + j);
        celda(r, 'A', S.rotulo, f.rotulo);
        franja(r, 'B', 'F', S.respuesta, t);
        alto(r, altoTexto(t, 80, 13.5, minimo(f.alto || parte.alto)));
        r++;
      });
      r++;
    });

    var aviso = 'Antes de subir: ' + entrega.aviso;
    franja(r, 'A', 'F', S.aviso, aviso); alto(r, altoTexto(aviso, 118, 12, 26));
    info.ultima = r;
    return { filas: filas, combinadas: combinadas, info: info };
  }

  /* ---------- XML de Excel ---------- */
  var esc = W.esc;
  var NUMERO = /^-?\d+(\.\d+)?$/;   // en la tabla de prueba, un monto queda como número para que la fórmula lo sume

  function fuente(o) {
    return '<font>' + (o.b ? '<b/>' : '') + (o.i ? '<i/>' : '') + '<sz val="' + o.sz + '"/>' +
      (o.color ? '<color rgb="FF' + o.color + '"/>' : '') + '<name val="Arial"/><family val="2"/></font>';
  }
  function relleno(color) {
    return '<fill><patternFill patternType="solid"><fgColor rgb="FF' + color + '"/><bgColor indexed="64"/></patternFill></fill>';
  }
  function xf(o) {
    var al = o.wrap || o.v || o.h;
    return '<xf numFmtId="' + (o.num || 0) + '" fontId="' + (o.font || 0) + '" fillId="' + (o.fill || 0) + '" borderId="' +
      (o.borde || 0) + '" xfId="0"' + (o.num ? ' applyNumberFormat="1"' : '') + (o.font ? ' applyFont="1"' : '') +
      (o.fill ? ' applyFill="1"' : '') + (o.borde ? ' applyBorder="1"' : '') + (al ? ' applyAlignment="1">' +
      '<alignment' + (o.h ? ' horizontal="' + o.h + '"' : '') + (o.v ? ' vertical="' + o.v + '"' : '') +
      (o.wrap ? ' wrapText="1"' : '') + '/></xf>' : '/>');
  }
  var C = D.COLOR;
  var FUENTES = [
    { sz: 10 },                                          // 0 normal
    { sz: 9, b: true, color: C.frambuesa },              // 1 cabecera
    { sz: 15, b: true, color: C.noche },                 // 2 título
    { sz: 9.5, color: C.gris },                          // 3 bajada
    { sz: 10.5, b: true, color: C.noche },               // 4 título de cada parte
    { sz: 9, color: C.gris },                            // 5 nota
    { sz: 10, b: true, color: C.noche },                 // 6 encabezado, rótulo y campo
    { sz: 11, b: true, color: C.noche },                 // 7 resultado
    { sz: 9, i: true, color: C.frambuesa }               // 8 aviso
  ];
  var CELDAS = [
    {},                                                                   // 0 normal
    { font: 1, v: 'center' },                                             // 1 cabecera
    { font: 2, v: 'center' },                                             // 2 título
    { font: 3, v: 'top', wrap: true },                                    // 3 bajada
    { font: 4, v: 'bottom' },                                             // 4 título de cada parte
    { font: 5, v: 'top', wrap: true },                                    // 5 nota
    { borde: 1, v: 'top', wrap: true },                                   // 6 respuesta
    { num: 49, borde: 1, v: 'top', wrap: true },                          // 7 respuesta que queda como texto (@)
    { font: 6, fill: 2, borde: 1, v: 'center', wrap: true },              // 8 encabezado de la tabla de prueba
    { borde: 1, v: 'top' },                                               // 9 celda de la tabla de prueba
    { font: 6, fill: 2, borde: 1, v: 'top', wrap: true },                 // 10 rótulo
    { font: 7, fill: 3, borde: 1, v: 'center', h: 'center' },             // 11 celda del resultado
    { font: 8, v: 'top', wrap: true },                                    // 12 aviso
    { font: 6, v: 'center' }                                              // 13 Nombre y Cargo
  ];
  var BORDE = '<border>' + ['left', 'right', 'top', 'bottom'].map(function (b) {
    return '<' + b + ' style="thin"><color rgb="FF9AA5B4"/></' + b + '>';
  }).join('') + '<diagonal/></border>';

  var ESTILOS = DECL + '<styleSheet xmlns="' + NS + '">' +
    '<fonts count="' + FUENTES.length + '">' + FUENTES.map(fuente).join('') + '</fonts>' +
    '<fills count="4"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>' +
    relleno(C.fondo) + relleno('E3F0FB') + '</fills>' +
    '<borders count="2"><border><left/><right/><top/><bottom/><diagonal/></border>' + BORDE + '</borders>' +
    '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>' +
    '<cellXfs count="' + CELDAS.length + '">' + CELDAS.map(xf).join('') + '</cellXfs>' +
    '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>' +
    '<dxfs count="0"/><tableStyles count="0" defaultTableStyle="TableStyleMedium2" defaultPivotStyle="PivotStyleLight16"/>' +
    '</styleSheet>';

  function hojaXml(d, textos) {
    var nums = Object.keys(d.filas).map(Number).sort(function (a, b) { return a - b; });
    var x = DECL + '<worksheet xmlns="' + NS + '" xmlns:r="' + NS_R + '">' +
      '<sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>' +
      '<dimension ref="A1:F' + d.info.ultima + '"/>' +
      '<sheetViews><sheetView workbookViewId="0"><selection activeCell="' + d.info.primera + '" sqref="' + d.info.primera +
      '"/></sheetView></sheetViews>' +
      '<sheetFormatPr defaultRowHeight="15"/>' +
      '<cols><col min="1" max="1" width="24" customWidth="1"/><col min="2" max="6" width="17" customWidth="1"/></cols>' +
      '<sheetData>';
    nums.forEach(function (n) {
      var f = d.filas[n];
      x += '<row r="' + n + '"' + (f.alto ? ' ht="' + f.alto + '" customHeight="1"' : '') + '>';
      COLS.forEach(function (c) {
        var cel = f.celdas[c];
        if (!cel) return;
        if (!cel.texto) x += '<c r="' + c + n + '" s="' + cel.s + '"/>';
        else if (cel.s === S.celda && NUMERO.test(cel.texto)) x += '<c r="' + c + n + '" s="' + cel.s + '"><v>' + cel.texto + '</v></c>';
        else x += '<c r="' + c + n + '" s="' + cel.s + '" t="s"><v>' + textos.indice(cel.texto) + '</v></c>';
      });
      x += '</row>';
    });
    x += '</sheetData>';
    if (d.combinadas.length) {
      x += '<mergeCells count="' + d.combinadas.length + '">' +
        d.combinadas.map(function (m) { return '<mergeCell ref="' + m + '"/>'; }).join('') + '</mergeCells>';
    }
    return x + '<pageMargins left="0.5" right="0.5" top="0.6" bottom="0.6" header="0.3" footer="0.3"/>' +
      '<pageSetup paperSize="1" orientation="portrait" fitToWidth="1" fitToHeight="0"/></worksheet>';
  }

  /* Textos compartidos (sharedStrings): así guarda Excel los textos, y así lo abren todos los programas */
  function tablaDeTextos() {
    var lista = [], indices = {}, usos = 0;
    return {
      indice: function (t) {
        usos++;
        if (!Object.prototype.hasOwnProperty.call(indices, t)) { indices[t] = lista.length; lista.push(t); }
        return indices[t];
      },
      xml: function () {
        return DECL + '<sst xmlns="' + NS + '" count="' + usos + '" uniqueCount="' + lista.length + '">' +
          lista.map(function (t) { return '<si><t xml:space="preserve">' + esc(t) + '</t></si>'; }).join('') + '</sst>';
      }
    };
  }

  var TIPOS = DECL + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">' +
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>' +
    '<Default Extension="xml" ContentType="application/xml"/>' +
    '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>' +
    '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' +
    '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>' +
    '<Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>' +
    '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>' +
    '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>' +
    '</Types>';

  var RELS_PAQUETE = DECL + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' +
    '<Relationship Id="rId1" Type="' + REL + 'officeDocument" Target="xl/workbook.xml"/>' +
    '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>' +
    '<Relationship Id="rId3" Type="' + REL + 'extended-properties" Target="docProps/app.xml"/>' +
    '</Relationships>';

  var LIBRO = DECL + '<workbook xmlns="' + NS + '" xmlns:r="' + NS_R + '"><workbookPr/>' +
    '<bookViews><workbookView xWindow="0" yWindow="0" windowWidth="20000" windowHeight="12000"/></bookViews>' +
    '<sheets><sheet name="Entrega" sheetId="1" r:id="rId1"/></sheets></workbook>';

  var RELS_LIBRO = DECL + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' +
    '<Relationship Id="rId1" Type="' + REL + 'worksheet" Target="worksheets/sheet1.xml"/>' +
    '<Relationship Id="rId2" Type="' + REL + 'styles" Target="styles.xml"/>' +
    '<Relationship Id="rId3" Type="' + REL + 'sharedStrings" Target="sharedStrings.xml"/>' +
    '</Relationships>';

  var APP = DECL + '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">' +
    '<Application>Plantillas del Taller 3 · Empoderatech</Application></Properties>';

  function propiedades(entrega, autor, fecha) {
    var iso = fecha.toISOString().replace(/\.\d+Z$/, 'Z');
    return DECL + '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" ' +
      'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" ' +
      'xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">' +
      '<dc:title>' + esc('Módulo ' + entrega.modulo + ' · Tema ' + entrega.tema + ' · ' + entrega.titulo) + '</dc:title>' +
      '<dc:subject>' + esc(entrega.cabecera) + '</dc:subject>' +
      '<dc:creator>' + esc(autor) + '</dc:creator><cp:lastModifiedBy>' + esc(autor) + '</cp:lastModifiedBy>' +
      '<dc:language>es-CL</dc:language>' +
      '<dcterms:created xsi:type="dcterms:W3CDTF">' + iso + '</dcterms:created>' +
      '<dcterms:modified xsi:type="dcterms:W3CDTF">' + iso + '</dcterms:modified></cp:coreProperties>';
  }

  /* entrega y respuestas → Uint8Array del .xlsx */
  function crear(entrega, valores) {
    var fecha = new Date();
    var d = disenar(entrega, valores);
    var textos = tablaDeTextos();
    var hoja = hojaXml(d, textos);
    var utf8 = new TextEncoder();
    var autor = D.limpio((valores || {}).nombre).replace(/\s+/g, ' ');
    return W.zip([
      { nombre: '[Content_Types].xml', datos: utf8.encode(TIPOS) },
      { nombre: '_rels/.rels', datos: utf8.encode(RELS_PAQUETE) },
      { nombre: 'docProps/core.xml', datos: utf8.encode(propiedades(entrega, autor, fecha)) },
      { nombre: 'docProps/app.xml', datos: utf8.encode(APP) },
      { nombre: 'xl/workbook.xml', datos: utf8.encode(LIBRO) },
      { nombre: 'xl/_rels/workbook.xml.rels', datos: utf8.encode(RELS_LIBRO) },
      { nombre: 'xl/styles.xml', datos: utf8.encode(ESTILOS) },
      { nombre: 'xl/sharedStrings.xml', datos: utf8.encode(textos.xml()) },
      { nombre: 'xl/worksheets/sheet1.xml', datos: utf8.encode(hoja) }
    ], fecha);
  }

  window.PlanillaEntrega = {
    crear: crear,
    disenar: disenar,
    ubicacion: function (entrega) { return disenar(entrega, {}).info; },
    TIPO: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
  };
})();
