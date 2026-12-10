/* =====================================================================
   Las siete entregas del taller 3 (módulos 4 y 5): textos y partes de cada
   plantilla. De aquí salen el formulario en línea y el Word y el PDF que se
   descargan. Formato de las partes: ver el comentario de clase-2/plantillas/
   entregas.js (caja, tabla, seccion; soloEnLinea = ayuda, no va al archivo).

   Pedido del 09-12-2026: que cada plantilla deje explícito, más que en el
   taller 2, lo que pide la actividad, cómo se entrega y cómo se evalúa, con
   más tips. Eso va en «pide» y lo muestra el paso «Lo que pide la actividad»
   (guia.js):
   - para:     para qué es la actividad (la instrucción general del aula).
   - haces:    los pasos de «Lo que vas a hacer» del aula, en corto.
   - entregas: qué archivo, formato, extensión y dónde se sube.
   - rubrica:  los tres criterios con su peso y lo que pide el nivel logrado.
   - tips:     consejos para que salga bien.
   - errores:  los errores que más bajan la nota.
   Los textos salen de curso-ia-generativa-laboral/actividades/M4-AE1..M5-AE3.md
   (práctica evaluada).
   ===================================================================== */
(function () {
  'use strict';

  var CURSO = 'IA generativa para entornos laborales';
  var DATOS = 'cambia nombres, RUT, montos y documentos por datos inventados.';
  var EN_EL_AULA = 'en «Entrega y revisión docente» de su tema.';
  var CUIDA = { criterio: 'Cuida los datos', peso: 10,
    logrado: 'Tu archivo no trae nombres, RUT, montos ni documentos reales.' };
  var APRUEBA = 'Se aprueba con 60 puntos. Si tu archivo trae datos reales, no se evalúa: queda en 0 puntos y lo reenvías sin esos datos. ' +
    'El facilitador lo revisa con la rúbrica, te pone la nota y te deja un comentario en hasta 3 días hábiles. Tienes un reenvío.';

  function filas(nombre, cuantas, opcionalesDesde) {
    var out = [];
    for (var i = 1; i <= cuantas; i++) {
      var f = { rotulo: nombre + ' ' + i };
      if (opcionalesDesde && i >= opcionalesDesde) f.opcional = true;
      out.push(f);
    }
    return out;
  }
  function numeradas(nombre, cuantas, opcionalesDesde) {
    return filas(nombre, cuantas, opcionalesDesde).map(function (f, i) {
      var g = { rotulo: (i + 1) + '.', nombre: f.rotulo };
      if (f.opcional) g.opcional = true;
      return g;
    });
  }

  window.PLANTILLAS = {
    taller: 'Taller 3',
    aula: 'formacion.empoderatech.com',
    sinBlanco: true,
    avisoWeb: 'Antes de subir: cambia nombres, RUT, montos y documentos por datos inventados. ' +
      'Con datos reales, la entrega queda en 0 puntos y se reenvía.',
    modulos: [
      { n: 4, nombre: 'Contenido visual, sonoro y audiovisual' },
      { n: 5, nombre: 'Automatización de tareas repetitivas' }
    ],
    entregas: [
      /* ---------------- Módulo 4 · Tema 1 ---------------- */
      {
        id: 'm4-1', modulo: 4, tema: 1, temaNombre: 'Ecosistema multimedia con IA',
        titulo: 'La ficha de una pieza de tu cargo',
        archivo: 'Ficha-de-una-pieza',
        bajada: 'Una ficha de una página que compara dos herramientas de IA para una pieza visual o sonora de tu cargo ' +
          '(tipo de pieza, licencia y riesgo), con tu elección y su uso ético en dos líneas.',
        pide: {
          para: 'Demuestra que puedes elegir herramientas de IA para una pieza visual o sonora según su tipo, su licencia ' +
            '(lo que permite y prohíbe el uso) y sus riesgos.',
          haces: [
            'Elige una pieza visual o sonora de tu propio cargo (un afiche para tu equipo, un mensaje de audio para una reunión). ' +
              'Anota qué tipo es (imagen o audio), para quién es y dónde se verá o escuchará.',
            'Elige dos herramientas gratuitas que hagan ese tipo de pieza y compáralas en una tabla con los mismos tres puntos: ' +
              'tipo de pieza que producen, licencia de lo generado y un riesgo.',
            'Lee los términos de la que más te sirva y escribe lo que permite y lo que prohíbe su plan gratuito, con la fecha en que los leíste.',
            'Escribe tu elección en dos líneas: con qué herramienta te quedas, por qué y qué vas a cuidar para usarla bien.'
          ],
          entregas: [
            ['Qué subes', 'Una ficha: la tabla que compara las dos herramientas, lo que permite y prohíbe la elegida (con fecha) y tu elección en dos líneas.'],
            ['Formato', 'PDF o Word, de 1 página. Esta plantilla lo arma.'],
            ['Dónde', 'Módulo 4 → Tema 1 → «Entrega y revisión docente» → «Agregar entrega» → «Guardar cambios».']
          ],
          rubrica: [
            { criterio: 'Compara herramientas según el tipo de pieza', peso: 45,
              logrado: 'Comparas las dos herramientas con los mismos puntos para esa pieza: tipo de pieza, licencia y riesgo.' },
            { criterio: 'Interpreta licencias y condiciones de uso', peso: 45,
              logrado: 'Citas lo que permite y lo que prohíbe la licencia de la elegida, con la fecha en que la leíste, y tu elección calza con esas condiciones.' },
            CUIDA
          ],
          tips: [
            'Busca «términos», «condiciones de uso», «licencia» o «FAQ» al pie de la página de la herramienta.',
            '«Personal y no comercial» no cubre una pieza de la empresa, aunque no se venda.',
            'Las dos herramientas tienen que producir ese tipo de pieza: no compares una de imágenes con una de audio.',
            'Copia la frase exacta de los términos entre comillas: así se ve que sale de ahí.'
          ],
          errores: ['Traer una sola herramienta o nombrarlas sin compararlas.', 'Olvidar la fecha en que leíste los términos.',
            'Decir «es gratis, se puede usar» sin citar los términos.']
        },
        partes: [
          { tipo: 'caja', id: 'pieza', alto: 1.6, titulo: 'La pieza',
            nota: 'qué tipo es (imagen o audio), para quién es y dónde se verá o se escuchará' },
          { tipo: 'tabla', id: 'comparacion', alto: 1.9, titulo: 'Dos herramientas, comparadas con los mismos puntos',
            nota: 'las dos tienen que producir ese tipo de pieza',
            columnas: [
              { encabezado: '', ancho: 2.4, rotulo: true },
              { encabezado: 'Herramienta y plan', ancho: 3.4 },
              { encabezado: 'Tipo de pieza que produce', ancho: 3.4 },
              { encabezado: 'Licencia de lo generado', ancho: 4.4 },
              { encabezado: 'Un riesgo', ancho: 3.9 }
            ],
            filas: filas('Herramienta', 2) },
          { tipo: 'caja', id: 'terminos', alto: 2.6, titulo: 'Términos de la herramienta elegida',
            nota: 'lo que permite y lo que prohíbe su plan gratuito, con sus palabras' },
          { tipo: 'caja', id: 'fecha', alto: 0.8, titulo: 'Fecha en que leíste los términos', nota: 'día, mes y año' },
          { tipo: 'caja', id: 'eleccion', alto: 1.4, titulo: 'Tu elección y su uso ético',
            nota: 'dos líneas: con cuál te quedas, por qué y qué vas a cuidar al usarla' }
        ],
        aviso: DATOS + ' Una página, en PDF o Word, ' + EN_EL_AULA
      },

      /* ---------------- Módulo 4 · Tema 2 ---------------- */
      {
        id: 'm4-2', modulo: 4, tema: 2, temaNombre: 'Imágenes y gráficos',
        titulo: 'Una pieza para una campaña de tu área',
        archivo: 'Nota-de-tu-pieza',
        subir: 'Adjunta tu imagen o afiche (PNG, JPG o PDF) y esta nota (PDF o Word) en la misma entrega.',
        bajada: 'La nota de tres líneas que acompaña a tu afiche: el mensaje, el prompt final y el sesgo o defecto que ' +
          'corregiste. El afiche lo haces en Gemini y Canva, y lo subes junto con esta nota.',
        pide: {
          para: 'Demuestra que puedes producir imágenes y gráficos con IA para una campaña interna, aplicando criterios de diseño y uso ético.',
          haces: [
            'Piensa en algo que tu equipo necesite recordar o cambiar (ordenar un espacio común, cumplir un plazo). Escribe el mensaje en no más de seis palabras.',
            'En Gemini, arma el prompt con sujeto, contexto, estilo y formato vertical, y genera tres versiones cambiando un solo detalle en cada una.',
            'Revisa cada versión buscando sesgos y defectos: quién hace la acción y quién mira, si hay diversidad, texto mal escrito o elementos sin sentido. Corrige y elige una.',
            'En Canva, compón la pieza con el mensaje como título grande y buen contraste, y escribe la nota de tres líneas.'
          ],
          entregas: [
            ['Qué subes', 'Dos archivos en la misma entrega: tu imagen o afiche y la nota de tres líneas (mensaje, prompt final y sesgo o defecto corregido).'],
            ['Formato', 'La pieza en PNG, JPG o PDF. La nota en PDF o Word: esta plantilla la arma.'],
            ['Dónde', 'Módulo 4 → Tema 2 → «Entrega y revisión docente» → «Agregar entrega» → adjunta los dos → «Guardar cambios».']
          ],
          rubrica: [
            { criterio: 'Produce una pieza coherente con el mensaje', peso: 45,
              logrado: 'Tu pieza comunica el mensaje: es lo primero que se ve, se lee bien y la imagen lo apoya.' },
            { criterio: 'Identifica y corrige sesgos o defectos visuales', peso: 45,
              logrado: 'Tu nota nombra un sesgo o defecto concreto y tu pieza final ya no lo tiene.' },
            { criterio: 'Cuida los datos', peso: 10,
              logrado: 'Sin nombres, RUT, montos ni documentos reales, ni la cara de un colega sin su permiso.' }
          ],
          tips: [
            'Pide la imagen sin texto y escribe el mensaje en Canva: la IA suele escribir mal las letras.',
            'Cambia un solo detalle por versión (estilo, encuadre o quién hace la acción): así sabes qué produjo el cambio.',
            'Mira la pieza en chico, como se verá en el celular o de lejos en el diario mural.',
            'Si una zona sale mal, pide a Gemini que corrija solo esa zona en vez de rehacer toda la imagen.'
          ],
          errores: ['Subir solo la imagen, sin la nota.', 'Escribir «revisé los sesgos» sin nombrar cuál.',
            'Un mensaje largo o con letra chica que no se lee de lejos.']
        },
        partes: [
          { tipo: 'tabla', id: 'versiones', alto: 1.2, soloEnLinea: true, titulo: 'Tus tres versiones',
            nota: 'para elegir: qué detalle cambiaste en cada una y qué sesgo o defecto viste',
            columnas: [
              { encabezado: '', ancho: 2.4, rotulo: true },
              { encabezado: 'Detalle que cambiaste', ancho: 7.5 },
              { encabezado: 'Sesgo o defecto que viste', ancho: 7.6 }
            ],
            filas: filas('Versión', 3) },
          { tipo: 'caja', id: 'mensaje', alto: 0.9, titulo: 'Línea 1 · El mensaje de la campaña',
            nota: 'no más de seis palabras, igual que en tu afiche' },
          { tipo: 'caja', id: 'prompt', alto: 2.2, titulo: 'Línea 2 · El prompt final',
            nota: 'el que produjo la imagen que elegiste: sujeto, contexto, estilo y formato vertical' },
          { tipo: 'caja', id: 'sesgo', alto: 1.3, titulo: 'Línea 3 · El sesgo o defecto que corregiste',
            nota: 'cuál era, en qué versión y cómo lo corregiste' }
        ],
        aviso: DATOS + ' No uses la cara de un colega sin su permiso. Sube el afiche y esta nota juntos, ' + EN_EL_AULA
      },

      /* ---------------- Módulo 4 · Tema 3 ---------------- */
      {
        id: 'm4-3', modulo: 4, tema: 3, temaNombre: 'Audio y música',
        titulo: 'La locución de un aviso de tu trabajo',
        archivo: 'Nota-de-tu-audio',
        subir: 'Adjunta tu audio (MP3 o M4A) y esta nota (PDF o Word) en la misma entrega.',
        bajada: 'La nota de tres líneas que acompaña a tu audio de 20 a 40 segundos: la herramienta y el uso, los derechos de ' +
          'la voz y la música, y el consentimiento. Aquí también escribes el guion para el oído.',
        pide: {
          para: 'Demuestra que puedes generar audio, voz y música con IA para una pieza de comunicación, cuidando derechos de voz y atribución.',
          haces: [
            'Elige un aviso de tu cargo que funcione mejor escuchado que leído y define su uso: quién lo escuchará, dónde y para qué.',
            'Escribe el guion para el oído, de 20 a 40 segundos, y genera la locución en ElevenLabs con una de sus voces prediseñadas. Escúchala completa y corrige en el texto lo que se lea mal.',
            'Genera una pista en Eleven Music (o en el generador de Canva). En CapCut junta la locución y la pista, baja la música para que no tape la voz y exporta un solo archivo.',
            'Revisa las condiciones de uso de la voz y de la música, y escribe la nota de tres líneas.'
          ],
          entregas: [
            ['Qué subes', 'Dos archivos en la misma entrega: un solo audio con la locución y la pista juntas, y la nota de tres líneas.'],
            ['Formato', 'El audio en MP3 o M4A, de 20 a 40 segundos. La nota en PDF o Word: esta plantilla la arma.'],
            ['Dónde', 'Módulo 4 → Tema 3 → «Entrega y revisión docente» → «Agregar entrega» → adjunta los dos → «Guardar cambios».']
          ],
          rubrica: [
            { criterio: 'Genera locución y pista adecuadas al uso', peso: 45,
              logrado: 'Se escuchan la locución y la pista, la voz se entiende completa y las dos calzan con el uso que definiste.' },
            { criterio: 'Verifica derechos y consentimiento', peso: 45,
              logrado: 'Tu nota revisa las condiciones de uso de la voz y de la música, y dice si hay una voz real y con qué consentimiento.' },
            CUIDA
          ],
          tips: [
            'Oraciones cortas, una idea por oración y los números como se dicen: «treinta de diciembre», no «30/12».',
            'Lee el guion en voz alta con cronómetro antes de generar la voz: 20 a 40 segundos son unas 50 a 100 palabras.',
            'Lo que la voz lee mal se corrige en el texto (una coma, una palabra escrita como suena), no en el audio.',
            'Voz prediseñada o la tuya. La voz de otra persona, solo con su consentimiento por escrito.',
            'Si se publica lo hecho con el plan gratuito de ElevenLabs, va «elevenlabs.io» en el título, y «Eleven Music» si es música.'
          ],
          errores: ['Subir la voz y la música en dos archivos separados.', 'Música tan alta que tapa la voz.',
            'Revisar solo las condiciones de la voz y olvidar las de la música.']
        },
        partes: [
          { tipo: 'caja', id: 'guion', alto: 4, soloEnLinea: true, titulo: 'Tu guion para el oído',
            nota: 'de 20 a 40 segundos leído en voz alta; es el texto que pegas en ElevenLabs' },
          { tipo: 'caja', id: 'uso', alto: 0.9, titulo: 'El aviso y su uso', nota: 'qué aviso es, quién lo escucha, dónde y para qué' },
          { tipo: 'caja', id: 'herramienta', alto: 0.9, titulo: 'Línea 1 · Herramientas y uso del audio',
            nota: 'con qué hiciste la voz, la música y el montaje, con su plan' },
          { tipo: 'caja', id: 'derechos', alto: 1.1, titulo: 'Línea 2 · Derechos de la voz y de la música',
            nota: 'qué permiten sus condiciones para este uso y si piden atribución, con la fecha' },
          { tipo: 'caja', id: 'consentimiento', alto: 0.9, titulo: 'Línea 3 · Consentimiento',
            nota: 'voz prediseñada, la tuya o la de otra persona con su consentimiento escrito' }
        ],
        aviso: DATOS + ' Sube el audio y esta nota juntos, ' + EN_EL_AULA
      },

      /* ---------------- Módulo 4 · Tema 4 ---------------- */
      {
        id: 'm4-4', modulo: 4, tema: 4, temaNombre: 'Clips y video breve',
        titulo: 'Un clip de 60 segundos para tu equipo',
        archivo: 'Ficha-de-uso-etico',
        subir: 'Adjunta tu clip (MP4) y esta ficha (PDF o Word). Si el clip pesa más de lo que admite el aula, súbelo a Drive o a YouTube como «no listado» y pega el enlace en el cuadro de texto.',
        bajada: 'Tu guion por secuencias (para armar el clip) y la ficha de uso ético de media página que se sube con el clip: ' +
          'herramientas con su plan, licencias de cada recurso y consentimiento.',
        pide: {
          para: 'Demuestra que puedes elaborar un clip de 60 segundos que integre guion, voz, música e imagen generados con IA.',
          haces: [
            'Elige algo que tu equipo necesite saber o hacer. Escribe con Gemini un guion por secuencias (cada tramo con su texto, imagen y duración): apertura, puntos clave, llamado a la acción y cierre. Cronometra la locución para que sumen 60 segundos.',
            'Genera las imágenes en Gemini, la voz en ElevenLabs y la música en Eleven Music. Puedes reutilizar lo de los temas 2 y 3. Basta con imágenes fijas.',
            'Monta el clip en CapCut (o Canva) con la voz, la música baja y las imágenes, y ajústalo a 60 segundos sin acelerar la voz. Flow es opcional. Exporta en MP4 y míralo completo.',
            'Completa la ficha de uso ético: todas las herramientas con su plan, las licencias de cada recurso y el consentimiento.'
          ],
          entregas: [
            ['Qué subes', 'Dos cosas: el clip de 60 segundos (se acepta de 55 a 65) y su ficha de uso ético de media página.'],
            ['Formato', 'El clip en MP4. La ficha en PDF o Word: esta plantilla la arma. Si el clip pesa mucho: enlace de Drive o YouTube «no listado».'],
            ['Dónde', 'Módulo 4 → Tema 4 → «Entrega y revisión docente» → «Agregar entrega» → adjunta (o pega el enlace) → «Guardar cambios».']
          ],
          rubrica: [
            { criterio: 'Entrega un clip de 60 s que integra guion, voz, música e imagen', peso: 45,
              logrado: 'Dura entre 55 y 65 segundos, se ve completo, tiene apertura, puntos clave, llamado a la acción y cierre, y la música no tapa la voz.' },
            { criterio: 'Completa la ficha de uso ético', peso: 45,
              logrado: 'Trae las herramientas con su plan, las licencias y el consentimiento, y aparecen todos los recursos del clip.' },
            { criterio: 'Cuida los datos', peso: 10,
              logrado: 'Sin datos reales, ni la cara o la voz de un colega sin su consentimiento.' }
          ],
          tips: [
            'La locución manda: grábala primero y ajusta las imágenes a su duración.',
            'Una sola idea por secuencia; el llamado a la acción, dicho y escrito en pantalla.',
            'Reutiliza tu afiche del tema 2 y tu audio del tema 3: no partas de cero.',
            'Mira el MP4 completo antes de subirlo: cortes, desfases o música que tapa la voz bajan la nota.',
            'Si no aparecen personas ni voces reales, anótalo en la ficha: también cuenta.'
          ],
          errores: ['Acelerar la voz para que quepa en 60 segundos.', 'Una ficha a la que le falta la música o las imágenes.',
            'Un clip de 75 segundos o más.']
        },
        partes: [
          { tipo: 'tabla', id: 'guion', alto: 1.4, soloEnLinea: true, titulo: 'Tu guion por secuencias',
            nota: 'una idea por secuencia; los segundos tienen que sumar 60',
            columnas: [
              { encabezado: '', ancho: 2.4, rotulo: true },
              { encabezado: 'Parte', ancho: 2.8, opciones: ['Apertura', 'Punto clave', 'Llamado a la acción', 'Cierre'], vacio: 'Elige' },
              { encabezado: 'Texto de la locución', ancho: 6.3 },
              { encabezado: 'Imagen', ancho: 4.2 },
              { encabezado: 'Segundos', ancho: 1.8 }
            ],
            filas: filas('Secuencia', 7, 6) },
          { tipo: 'caja', id: 'clip', alto: 0.9, titulo: 'El clip', nota: 'qué cuenta, para quién y cuánto dura (de 55 a 65 segundos)' },
          { tipo: 'tabla', id: 'recursos', alto: 1.1, titulo: 'Ficha de uso ético: cada recurso del clip',
            nota: 'todos los recursos que usaste, cada uno con su herramienta, su plan y su licencia',
            columnas: [
              { encabezado: 'Recurso', ancho: 3, rotulo: true },
              { encabezado: 'Herramienta y plan', ancho: 4 },
              { encabezado: 'Licencia o condiciones de uso', ancho: 6 },
              { encabezado: 'Atribución', ancho: 4.5 }
            ],
            filas: [{ rotulo: 'Imágenes' }, { rotulo: 'Voz' }, { rotulo: 'Música' }, { rotulo: 'Montaje' },
              { rotulo: 'Otro (opcional)', opcional: true }] },
          { tipo: 'caja', id: 'consentimiento', alto: 1, titulo: 'Consentimiento',
            nota: 'personas y voces reales con su consentimiento escrito, o «no aparecen personas ni voces reales»' }
        ],
        aviso: DATOS + ' El clip no debe mostrar la cara ni la voz de un colega sin su consentimiento escrito. Sube el clip y esta ficha juntos, ' + EN_EL_AULA
      },

      /* ---------------- Módulo 5 · Tema 1 ---------------- */
      {
        id: 'm5-1', modulo: 5, tema: 1, temaNombre: 'Potencial de automatización',
        titulo: 'La matriz de tu propio cargo',
        archivo: 'Matriz-impacto-riesgo',
        bajada: 'Una matriz con 3 tareas repetitivas de tu cargo, con su impacto, su riesgo y su cuadrante, y 2 líneas que ' +
          'justifican cuál va primero.',
        pide: {
          para: 'Demuestra que puedes identificar tareas repetitivas con potencial de automatización, priorizándolas según ' +
            'impacto (cuánto se gana) y riesgo (cuánto daño puede causar si sale mal).',
          haces: [
            'Elige 3 tareas de tu cargo que se repiten, siguen reglas y trabajan con información. Escribe cada una con un verbo y un objeto, como «registrar facturas».',
            'Para cada tarea responde sí o no a las tres preguntas de impacto y a las tres de riesgo. Dos o tres «sí» indican impacto o riesgo alto.',
            'Arma la matriz: una fila por tarea, con su impacto, su riesgo y su cuadrante.',
            'Debajo, escribe 2 líneas: qué tarea va primero y por qué, con su cuadrante, una razón de impacto y otra de riesgo.'
          ],
          entregas: [
            ['Qué subes', 'Una matriz con 3 tareas (impacto, riesgo y cuadrante) y 2 líneas que justifican cuál va primero.'],
            ['Formato', 'PDF o Word, de 1 página. Esta plantilla lo arma.'],
            ['Dónde', 'Módulo 5 → Tema 1 → «Entrega y revisión docente» → «Agregar entrega» → «Guardar cambios».']
          ],
          rubrica: [
            { criterio: 'Identifica al menos 3 tareas automatizables', peso: 45,
              logrado: 'Nombras 3 tareas de tu cargo, con verbo y objeto, y todas se repiten, siguen reglas y trabajan con información.' },
            { criterio: 'Las prioriza con la matriz y fundamenta', peso: 45,
              logrado: 'Cada tarea tiene impacto, riesgo y un cuadrante que calza, y tus 2 líneas dicen cuál va primero con una razón de impacto y otra de riesgo.' },
            CUIDA
          ],
          tips: [
            'Impacto: ¿se repite cada día o semana? ¿te quita tiempo para algo más valioso? ¿mejora algo para otras personas?',
            'Riesgo: ¿usa datos personales o confidenciales? si sale mal, ¿afecta a una persona, a dinero o a un plazo? ¿costaría notar el error a tiempo?',
            'Cuadrantes: «Empieza aquí» (impacto alto, riesgo bajo), «Con supervisión» (alto y alto), «Si sobra tiempo» (bajo y bajo), «No automatices» (bajo impacto, alto riesgo).',
            '«Registrar facturas» es una tarea; «administración» es un área.',
            'La tarea que va primero es la que automatizas en el tema 2.'
          ],
          errores: ['Tareas vagas («gestionar», «apoyar») o que no son de tu cargo.', 'Un cuadrante que no calza con el impacto y el riesgo.',
            'Las 2 líneas sin una razón de riesgo.']
        },
        partes: [
          { tipo: 'tabla', id: 'preguntas', alto: 1.4, soloEnLinea: true, titulo: 'Las seis preguntas, tarea por tarea',
            nota: 'anota a qué preguntas respondiste «sí»; dos o tres «sí» = alto',
            columnas: [
              { encabezado: '', ancho: 2.4, rotulo: true },
              { encabezado: 'Impacto: ¿a cuáles dijiste sí?', ancho: 7.5 },
              { encabezado: 'Riesgo: ¿a cuáles dijiste sí?', ancho: 7.6 }
            ],
            filas: filas('Tarea', 3) },
          { tipo: 'tabla', id: 'matriz', alto: 1.2, titulo: 'Matriz de impacto y riesgo',
            nota: 'cada tarea con un verbo y un objeto, como «registrar facturas»',
            columnas: [
              { encabezado: 'Tarea', ancho: 5.6, prefijo: true },
              { encabezado: 'Impacto', ancho: 3, opciones: ['Alto', 'Bajo'], vacio: 'Alto · bajo' },
              { encabezado: 'Riesgo', ancho: 3, opciones: ['Alto', 'Bajo'], vacio: 'Alto · bajo' },
              { encabezado: 'Cuadrante', ancho: 5.9, opciones: ['Empieza aquí', 'Con supervisión', 'Si sobra tiempo', 'No automatices'], vacio: 'Elige el cuadrante' }
            ],
            filas: numeradas('Tarea', 3) },
          { tipo: 'caja', id: 'primero', alto: 1.5, titulo: 'Cuál va primero y por qué',
            nota: 'dos líneas: la tarea, su cuadrante, una razón de impacto y otra de riesgo' }
        ],
        aviso: DATOS + ' Una página, en PDF o Word, ' + EN_EL_AULA
      },

      /* ---------------- Módulo 5 · Tema 2 ---------------- */
      {
        id: 'm5-2', modulo: 5, tema: 2, temaNombre: 'Flujos simples con IA',
        titulo: 'Un flujo para una tarea de tu cargo',
        archivo: 'Flujo-de-tu-tarea',
        paginas: 2,
        subir: 'Descarga en Word, pega tus 2 capturas en su recuadro, guárdalo en PDF o Word (de 1 a 2 páginas) y súbelo.',
        bajada: 'Una tabla con los 3 a 5 pasos de tu flujo, 2 capturas (el flujo armado y un resultado) y una falla que ' +
          'encontraste y corregiste.',
        pide: {
          para: 'Demuestra que puedes construir un flujo simple, con una herramienta que no pide programar, que conecte IA con correo, planillas o calendario.',
          haces: [
            'Elige una tarea de tu cargo que se repita: puede ser la que priorizaste en la matriz.',
            'Diseña su flujo en una tabla de 3 a 5 pasos, con lo que recibe y entrega cada uno. Al menos un paso usa IA y otro usa correo, planilla o calendario.',
            'Constrúyelo y hazlo correr, y toma 2 capturas: el flujo armado y el resultado de una ejecución. Make en un computador; en el celular, acciones programadas de Gemini; si tu plan no las trae, tareas programadas de ChatGPT.',
            'Pruébalo con un caso pensado para que falle (uno que la condición debe detener o uno casi vacío). Ubica el paso que falló, corrige la causa, repite la prueba y anota qué cambiaste.'
          ],
          entregas: [
            ['Qué subes', 'La tabla de 3 a 5 pasos, 2 capturas (el flujo armado y un resultado) y la falla corregida: qué probaste, qué falló, en qué paso, qué cambiaste y cómo salió.'],
            ['Formato', 'PDF o Word, de 1 a 2 páginas. Descarga en Word para pegar las capturas en su recuadro.'],
            ['Dónde', 'Módulo 5 → Tema 2 → «Entrega y revisión docente» → «Agregar entrega» → «Guardar cambios».']
          ],
          rubrica: [
            { criterio: 'Construye un flujo funcional de 3 a 5 pasos', peso: 45,
              logrado: 'Tu tabla tiene de 3 a 5 pasos con lo que recibe y entrega cada uno; uno usa IA y otro correo, planilla o calendario; las 2 capturas muestran el flujo armado y una ejecución.' },
            { criterio: 'Prueba el flujo y corrige fallas', peso: 45,
              logrado: 'Describes la prueba, la falla, el paso donde ocurrió, lo que cambiaste y cómo salió al repetir la prueba.' },
            { criterio: 'Cuida los datos', peso: 10, logrado: 'Tu tabla y tus capturas solo muestran datos inventados.' }
          ],
          tips: [
            'Revisa el límite del plan gratuito antes de empezar y conecta solo tu cuenta de práctica, después de leer qué permisos pide.',
            'Lo que entrega un paso es lo que recibe el siguiente: si no calzan, ahí está la falla.',
            'Un caso casi vacío es la mejor prueba: muestra si la IA inventa datos.',
            'Usa el historial de ejecuciones de tu herramienta para ver en qué paso falló.',
            'Si ninguna opción funciona en tu plan gratuito, pregunta en el foro del módulo antes de entregar. Si tu empresa ya tiene una herramienta, pregunta antes a tu jefatura.'
          ],
          errores: ['Capturas que no dejan ver todos los pasos o el resultado.', 'Decir «no falló» sin probar un caso difícil.',
            'Capturas con correos, nombres o datos reales a la vista.']
        },
        partes: [
          { tipo: 'caja', id: 'tarea', alto: 0.9, titulo: 'La tarea y la herramienta',
            nota: 'qué tarea automatizas y con qué la armaste (Make, Gemini o ChatGPT)' },
          { tipo: 'tabla', id: 'pasos', alto: 1.3, titulo: 'Los pasos de tu flujo',
            nota: 'de 3 a 5 pasos; uno con IA y otro con correo, planilla o calendario',
            columnas: [
              { encabezado: '', ancho: 1.9, rotulo: true },
              { encabezado: 'Qué hace', ancho: 4.4 },
              { encabezado: 'Recibe', ancho: 3.6 },
              { encabezado: 'Entrega', ancho: 3.6 },
              { encabezado: 'Con qué', ancho: 4 }
            ],
            filas: filas('Paso', 5, 4) },
          { tipo: 'caja', id: 'capturas', alto: 5.5, titulo: 'Tus 2 capturas',
            nota: 'en el Word descargado, pega aquí la captura del flujo armado y la del resultado de una ejecución' },
          { tipo: 'tabla', id: 'falla', alto: 1.1, sinEncabezado: true, titulo: 'Una falla que encontraste y corregiste',
            nota: 'con un caso pensado para que falle',
            columnas: [
              { encabezado: '', ancho: 4, rotulo: true },
              { encabezado: '', ancho: 13.5 }
            ],
            filas: [{ rotulo: 'Qué probaste' }, { rotulo: 'Qué falló' }, { rotulo: 'En qué paso' }, { rotulo: 'Qué cambiaste' },
              { rotulo: 'Cómo salió al repetir' }] }
        ],
        aviso: DATOS + ' Tapa en las capturas cualquier correo o dato real. De 1 a 2 páginas, en PDF o Word, ' + EN_EL_AULA
      },

      /* ---------------- Módulo 5 · Tema 3 ---------------- */
      {
        id: 'm5-3', modulo: 5, tema: 3, temaNombre: 'Supervisión humana y riesgos',
        titulo: 'Supervisión y contingencia para tu flujo',
        archivo: 'Supervision-y-contingencia',
        bajada: 'Una tabla con los puntos de control humano según el riesgo de un flujo (el tuyo o el de Rosa), un plan de ' +
          'contingencia y 2 líneas sobre el efecto de esos controles.',
        pide: {
          para: 'Demuestra que puedes incorporar puntos de supervisión humana y controles de riesgo en un flujo automatizado, ' +
            'evaluando su efecto: qué errores detendrían y si valen el tiempo que piden.',
          haces: [
            'Arma una tabla con una fila por paso del flujo: qué podría salir mal, si es un error en cadena, un problema de privacidad o un sesgo, y si el riesgo es bajo o alto.',
            'Agrega a cada riesgo alto un punto de control: dónde revisa una persona y quién es responsable. Lo que sale hacia otras personas se revisa antes de salir.',
            'Escribe el plan de contingencia con seis respuestas cortas: cómo te das cuenta de la falla, cómo detienes el flujo, cómo sigue el trabajo a mano, cómo recuperas lo que falló, a quién avisas y qué persona decide.',
            'Debajo de la tabla, escribe 2 líneas sobre el efecto de tus controles: qué errores detendrían y si valen el tiempo que piden.'
          ],
          entregas: [
            ['Qué subes', 'La tabla de puntos de control, el plan de contingencia y 2 líneas sobre el efecto de los controles.'],
            ['Formato', 'PDF o Word, de 1 página. Esta plantilla lo arma.'],
            ['Dónde', 'Módulo 5 → Tema 3 → «Entrega y revisión docente» → «Agregar entrega» → «Guardar cambios».']
          ],
          rubrica: [
            { criterio: 'Define puntos de control humano según el riesgo', peso: 45,
              logrado: 'Cubres cada paso, cada riesgo alto tiene un control con responsable y tus 2 líneas dicen qué errores detendrían y si valen el tiempo.' },
            { criterio: 'Elabora un plan de contingencia', peso: 45,
              logrado: 'Tu plan responde con acciones concretas las seis preguntas, sin depender de la herramienta que falló.' },
            { criterio: 'Cuida los datos', peso: 10, logrado: 'Solo datos inventados; los responsables van con su cargo o un nombre inventado.' }
          ],
          tips: [
            'Si no armaste tu flujo, usa el de Rosa: a las 16:00 se inicia, lee la planilla de horas, la IA redacta el recordatorio y un correo lo envía.',
            'Error en cadena: un error de un paso que se repite en todos los siguientes (una hora mal escrita llega a todos los correos).',
            'Una decisión importante sobre una persona la toma una persona, nunca el flujo.',
            'Responsable = un cargo («la secretaria de turno»), no «el equipo» ni «el sistema».',
            'Seguir a mano es sin la herramienta que falló: por ejemplo, llamar con la planilla impresa.'
          ],
          errores: ['Un riesgo alto sin control o sin responsable.', 'Respuestas vagas en el plan: «no sé», «el equipo».',
            'Olvidar las 2 líneas sobre el efecto de los controles.']
        },
        partes: [
          { tipo: 'caja', id: 'flujo', alto: 1.1, titulo: 'El flujo', nota: 'el tuyo del tema 2 o el de Rosa: sus pasos en una línea' },
          { tipo: 'tabla', id: 'controles', alto: 1.2, titulo: 'Puntos de control según el riesgo',
            nota: 'una fila por paso; cada riesgo alto con su control y su responsable',
            columnas: [
              { encabezado: '', ancho: 1.8, rotulo: true },
              { encabezado: 'Qué podría salir mal', ancho: 4.6 },
              { encabezado: 'Tipo', ancho: 2.6, opciones: ['Error en cadena', 'Privacidad', 'Sesgo'], vacio: 'Elige' },
              { encabezado: 'Nivel', ancho: 1.9, opciones: ['Bajo', 'Alto'], vacio: 'Bajo · alto' },
              { encabezado: 'Control y responsable', ancho: 6.6 }
            ],
            filas: filas('Paso', 5, 5) },
          { tipo: 'tabla', id: 'contingencia', alto: 0.9, sinEncabezado: true, titulo: 'Plan de contingencia',
            nota: 'seis respuestas cortas y concretas',
            columnas: [
              { encabezado: '', ancho: 4.6, rotulo: true },
              { encabezado: '', ancho: 12.9 }
            ],
            filas: [{ rotulo: 'Cómo te das cuenta' }, { rotulo: 'Cómo detienes el flujo' }, { rotulo: 'Cómo sigue a mano' },
              { rotulo: 'Cómo recuperas lo que falló' }, { rotulo: 'A quién avisas' }, { rotulo: 'Qué persona decide' }] },
          { tipo: 'caja', id: 'efecto', alto: 1.2, titulo: 'Efecto de tus controles',
            nota: 'dos líneas: qué errores detendrían y si valen el tiempo que piden' }
        ],
        aviso: DATOS + ' Nombra a cada responsable con su cargo o un nombre inventado. Una página, en PDF o Word, ' + EN_EL_AULA
      }
    ]
  };

  /* Qué resuelve la plantilla y qué se hace en otra herramienta (pedido del 09-12-2026) */
  var ALCANCE = {
    'm4-1': { completa: true, dentro: ['La ficha completa: tu pieza, la tabla que compara dos herramientas, lo que dicen sus términos (con la fecha) y tu elección.'],
      fuera: ['Leer los términos de cada herramienta en su sitio web (los copias aquí).'] },
    'm4-2': { completa: false, dentro: ['La nota del afiche: tu mensaje, las tres versiones, el prompt final y el sesgo o defecto que corregiste.'],
      fuera: ['Generar las tres imágenes en Gemini.', 'Componer el afiche en Canva y descargarlo en PNG, JPG o PDF.'],
      subes: 'Dos archivos juntos: el afiche + esta nota.' },
    'm4-3': { completa: false, dentro: ['El guion para el oído y la nota de tres líneas (herramientas, derechos y consentimiento).'],
      fuera: ['La locución en ElevenLabs y la música en Eleven Music o Canva.', 'Juntar voz y música en CapCut o Canva y exportar un MP3 o M4A.'],
      subes: 'Dos archivos juntos: el audio + esta nota.' },
    'm4-4': { completa: false, dentro: ['El guion por secuencias (que suma 60 s) y la ficha de uso ético de cada recurso.'],
      fuera: ['Las imágenes, la voz y la música (puedes reutilizar las de los temas 2 y 3).', 'El montaje en CapCut o Canva y el MP4 de 55 a 65 s.'],
      subes: 'El clip en MP4 (o su enlace de Drive o YouTube «no listado») + esta ficha.' },
    'm5-1': { completa: true, dentro: ['La matriz completa: tus tres tareas, su impacto y su riesgo, el cuadrante y cuál va primero.'], fuera: [] },
    'm5-2': { completa: false, dentro: ['La tarea, la tabla de pasos, qué muestra cada captura y la falla corregida.'],
      fuera: ['Armar y hacer correr el flujo en Make, Gemini o ChatGPT, con datos inventados.', 'Tomar dos capturas y pegarlas en el Word descargado.'],
      subes: 'Un archivo: el Word con tus dos capturas pegadas (o en PDF).' },
    'm5-3': { completa: true, dentro: ['Todo: el flujo, los riesgos con sus controles, el plan de contingencia y el efecto de los controles.'],
      fuera: ['Nada: puedes usar tu flujo del tema 2 o el de Rosa, aunque el tuyo no haya funcionado.'] }
  };

  /* Lo que se repite en cada entrega: la línea de arriba del archivo, dónde se sube y la regla de aprobación */
  window.PLANTILLAS.entregas.forEach(function (e) {
    e.cabecera = window.PLANTILLAS.taller + ' · Módulo ' + e.modulo + ' · Tema ' + e.tema + ' · ' + CURSO;
    if (!e.subir) {
      e.subir = 'Adjunta tu PDF o Word (' + (e.paginas === 2 ? 'de 1 a 2 páginas' : 'una página') + ').';
    }
    if (e.pide) e.pide.aprueba = APRUEBA;
    e.alcance = ALCANCE[e.id];
  });
})();
