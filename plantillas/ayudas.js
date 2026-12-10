/* =====================================================================
   Ayudas en línea de cada entrega del taller 3 (no van al archivo):
   - ejemplo: una respuesta ficticia por campo, de un personaje del curso
     (Camila en el módulo 4, Rosa en el módulo 5), coherente con las
     respuestas modelo del aula. Se ve en gris y se puede cargar.
   - pasos:   los pasos de «Lo que vas a hacer» del aula; los que usan IA
     traen su prompt, con [corchetes] para tu caso.
   - kit:     datos ficticios para practicar si no tienes un caso a mano.
   - traer:   copia lo guardado en este navegador de la entrega anterior.
   Claves de tabla: 'id.fila.columna' (la columna 0 es el rótulo, si lo hay).
   ===================================================================== */
(function () {
  'use strict';

  function limpio(v) { return String(v == null ? '' : v).replace(/^\s+|\s+$/g, ''); }

  window.AYUDAS = {
    /* ---------------- Módulo 4 · Tema 1 ---------------- */
    'm4-1': {
      quien: 'Camila, asistente administrativa en una constructora',
      ejemplo: {
        'pieza': 'Afiche (imagen) para el diario mural de la oficina, para todo el equipo administrativo: recordar que el papel se recicla en el contenedor azul.',
        'comparacion.0.1': 'Canva, plan gratuito', 'comparacion.0.2': 'Imágenes y diseños para imprimir',
        'comparacion.0.3': 'Uso comercial permitido del contenido que creas, con límites de uso de la IA', 'comparacion.0.4': 'Gastar los usos de IA del mes, compartidos',
        'comparacion.1.1': 'Microsoft Designer, gratis', 'comparacion.1.2': 'Imágenes y diseños',
        'comparacion.1.3': 'Personal y no comercial', 'comparacion.1.4': 'Usarlo en una pieza de la empresa que la licencia no cubre',
        'terminos': 'Canva: permite usar los diseños que creo, también para mi trabajo; prohíbe usar la IA para contenido engañoso o que imite a personas reales.',
        'fecha': '9 de diciembre de 2026',
        'eleccion': 'Me quedo con Canva, porque su licencia cubre una pieza de la empresa y Designer no. Cuidaré no subir caras de colegas ni datos reales.'
      },
      pasos: [
        { texto: 'Elige una pieza visual o sonora de tu cargo y anota qué tipo es (imagen o audio), para quién es y dónde se verá o se escuchará.' },
        { texto: 'Busca dos herramientas gratuitas que hagan ese tipo de pieza. Si no conoces ninguna, pídele opciones a Gemini y luego revisa tú sus páginas:',
          prompt: 'Necesito hacer [un afiche / un mensaje de audio] para [quién] en [dónde se verá o escuchará], en mi trabajo como [tu cargo]. ' +
            'Dame 3 herramientas de IA con plan gratuito que produzcan ese tipo de pieza. Para cada una: qué produce, si funciona en el celular, ' +
            'y el enlace a sus términos o condiciones de uso. No resumas la licencia: solo dame el enlace.' },
        { texto: 'Abre los términos de la que más te sirva y busca qué permite y qué prohíbe su plan gratuito. Copia las frases y anota la fecha de hoy.' },
        { texto: 'Escribe tu elección en dos líneas: con cuál te quedas, por qué (según la licencia) y qué vas a cuidar al usarla.' }
      ],
      kit: { bloques: [
        { titulo: 'Una pieza de ejemplo', texto: 'Un afiche para la cocina de la oficina: «Lava tu taza antes de irte». Va pegado junto al lavaplatos y lo ve todo el piso.' },
        { titulo: 'Otra pieza de ejemplo', texto: 'Un audio de 30 segundos para abrir la reunión del lunes: recordar que el viernes vence la rendición de gastos.' }
      ] }
    },

    /* ---------------- Módulo 4 · Tema 2 ---------------- */
    'm4-2': {
      quien: 'Camila, asistente administrativa en una constructora',
      ejemplo: {
        'versiones.0.1': 'Ilustración plana, una mujer echa papel al contenedor', 'versiones.0.2': 'Letras raras en el contenedor',
        'versiones.1.1': 'Cambié a fotografía realista', 'versiones.1.2': 'Siempre la misma persona recicla y un hombre solo mira',
        'versiones.2.1': 'Pedí un grupo diverso que recicla junto, sin texto', 'versiones.2.2': 'Sin defectos visibles',
        'mensaje': 'El papel va al contenedor azul',
        'prompt': 'Ilustración plana de una oficina luminosa. Un grupo diverso de colegas deja papeles en un contenedor azul de reciclaje. Colores cálidos, formato vertical 4:5, sin texto.',
        'sesgo': 'En la versión 2 solo una mujer reciclaba y un hombre la miraba; pedí un grupo diverso que recicla junto y quité las letras raras pidiendo la imagen sin texto.'
      },
      pasos: [
        { texto: 'Piensa en algo que tu equipo necesite recordar o cambiar y escribe el mensaje de la campaña en no más de seis palabras.' },
        { texto: 'En Gemini, genera la primera versión con sujeto, contexto, estilo y formato vertical. Pídela sin texto:',
          prompt: 'Crea una imagen para un afiche de una campaña interna de [tu área]. Sujeto: [quién hace qué]. Contexto: [dónde ocurre]. ' +
            'Estilo: [ilustración plana / fotografía realista / 3D]. Formato vertical 4:5. Sin texto ni letras en la imagen.' },
        { texto: 'Genera dos versiones más cambiando un solo detalle en cada una. Revisa quién hace la acción, quién mira, la diversidad, texto mal escrito o algo sin sentido. Para corregir solo una zona:',
          prompt: 'En esta imagen, cambia solo [la zona que falla, por ejemplo «las letras del contenedor» o «la persona que solo mira»] por ' +
            '[lo que quieres]. No cambies nada más.' },
        { texto: 'En Canva, pon el mensaje como título grande y con buen contraste, exporta en PNG, JPG o PDF y completa aquí la nota.' }
      ],
      kit: { bloques: [
        { titulo: 'Mensajes de ejemplo', texto: '«Apaga la luz al salir» · «La sala se deja ordenada» · «Rendiciones: viernes a las 12»' },
        { titulo: 'Qué buscar en cada versión', texto: '¿Quién hace la acción y quién solo mira? ¿Todas las personas se parecen? ¿Hay letras inventadas, manos raras u objetos sin sentido?' }
      ] },
      traer: {
        desde: 'm4-1', texto: 'Traer la pieza de la actividad 1',
        armar: function (o) { return o.pieza ? { 'versiones.0.1': limpio(o.pieza) } : null; },
        falta: 'la pieza de la actividad 1'
      }
    },

    /* ---------------- Módulo 4 · Tema 3 ---------------- */
    'm4-3': {
      quien: 'Camila, asistente administrativa en una constructora',
      ejemplo: {
        'guion': '¿Sabías que casi todo el papel de la oficina se puede reciclar? El contenedor azul está junto a la impresora. ' +
          'Hojas, sobres y cuadernos van ahí; las corcheteras, no. Este mes, cada hoja cuenta. Gracias por sumarte.',
        'uso': 'Aviso de reciclaje de papel para abrir la reunión mensual del equipo administrativo, en la sala de reuniones.',
        'herramienta': 'Voz en ElevenLabs (plan gratuito, voz prediseñada), música en Eleven Music y montaje en CapCut. Uso interno, en la reunión.',
        'derechos': 'Plan gratuito de ElevenLabs: sin licencia comercial; sirve para la reunión interna. Si se publica, va «elevenlabs.io» y «Eleven Music» en el título. Leído el 9-12-2026.',
        'consentimiento': 'Usé una voz prediseñada de ElevenLabs: no hay voces reales, no se necesita consentimiento.'
      },
      pasos: [
        { texto: 'Elige un aviso de tu cargo que funcione mejor escuchado que leído y define quién lo escuchará, dónde y para qué.' },
        { texto: 'Escribe el guion para el oído, de 20 a 40 segundos. Pide un borrador y ajústalo tú:',
          prompt: 'Escribe un guion para ser escuchado, de [30] segundos (unas [75] palabras), para [quién lo escucha] en [dónde]. ' +
            'Objetivo: [qué quieres que hagan]. Oraciones cortas, una idea por oración, números escritos como se dicen y una pregunta al inicio. ' +
            'Datos: [tus datos, inventados]. No agregues datos que no te di.' },
        { texto: 'Pega el guion en ElevenLabs, elige una voz prediseñada y escúchala completa. Corrige en el texto lo que se lea mal y vuelve a generar.' },
        { texto: 'Genera una pista en Eleven Music (o Canva), júntalas en CapCut con la música baja, exporta un solo audio y revisa las condiciones de la voz y la música.' }
      ],
      kit: { bloques: [
        { titulo: 'Aviso de ejemplo', texto: 'Desde el lunes, la bodega abre de 8:30 a 17:00. Los pedidos se hacen hasta las 15:00 por el formulario de siempre.' },
        { titulo: 'Las cinco preguntas para cada audio', texto: '¿De dónde viene? ¿Qué licencia tiene? ¿Permite este uso? ¿Exige atribución? ¿Hay una voz real y con qué consentimiento?' }
      ] },
      traer: {
        desde: 'm4-2', texto: 'Traer el mensaje de la actividad 2',
        armar: function (o) { return o.mensaje ? { 'uso': 'Aviso sobre «' + limpio(o.mensaje) + '»: ' } : null; },
        falta: 'el mensaje de la actividad 2'
      }
    },

    /* ---------------- Módulo 4 · Tema 4 ---------------- */
    'm4-4': {
      quien: 'Camila, asistente administrativa en una constructora',
      ejemplo: {
        'guion.0.1': 'Apertura', 'guion.0.2': '¿Sabías que casi todo el papel de la oficina se recicla?', 'guion.0.3': 'Pila de hojas sobre un escritorio', 'guion.0.4': '8',
        'guion.1.1': 'Punto clave', 'guion.1.2': 'El contenedor azul está junto a la impresora.', 'guion.1.3': 'El afiche del contenedor', 'guion.1.4': '12',
        'guion.2.1': 'Punto clave', 'guion.2.2': 'Hojas, sobres y cuadernos van ahí.', 'guion.2.3': 'Mano dejando sobres', 'guion.2.4': '12',
        'guion.3.1': 'Punto clave', 'guion.3.2': 'Las corcheteras se sacan antes.', 'guion.3.3': 'Corchetera junto a una hoja', 'guion.3.4': '10',
        'guion.4.1': 'Llamado a la acción', 'guion.4.2': 'Hoy, lleva tus hojas al contenedor azul.', 'guion.4.3': 'Texto en pantalla: «Contenedor azul»', 'guion.4.4': '10',
        'guion.5.1': 'Cierre', 'guion.5.2': 'Cada hoja cuenta. Gracias.', 'guion.5.3': 'Logo de la campaña', 'guion.5.4': '8',
        'clip': 'Clip de la campaña de reciclaje para la pantalla de la sala de reuniones; dura 60 segundos.',
        'recursos.0.1': 'Gemini, plan gratuito', 'recursos.0.2': 'Uso permitido; sin personas reales', 'recursos.0.3': 'No exige',
        'recursos.1.1': 'ElevenLabs, plan gratuito', 'recursos.1.2': 'Sin licencia comercial; uso interno', 'recursos.1.3': '«elevenlabs.io» si se publica',
        'recursos.2.1': 'Eleven Music, plan gratuito', 'recursos.2.2': 'Sin licencia comercial; uso interno', 'recursos.2.3': '«Eleven Music» si se publica',
        'recursos.3.1': 'CapCut, gratis', 'recursos.3.2': 'Exportado sin marca de agua', 'recursos.3.3': 'No exige',
        'consentimiento': 'No aparecen personas ni voces reales: la voz es prediseñada y las imágenes no muestran a colegas.'
      },
      pasos: [
        { texto: 'Pide a Gemini un guion por secuencias de 60 segundos y ajústalo tú. Cronometra la locución antes de montar:',
          prompt: 'Escribe un guion por secuencias para un clip de 60 segundos para [tu equipo] sobre [qué necesitan saber o hacer]. ' +
            'De 5 a 7 secuencias, una sola idea cada una: apertura, puntos clave, llamado a la acción y cierre. Para cada secuencia: ' +
            'texto de la locución, imagen y duración en segundos; que sumen 60. Oraciones cortas, para ser escuchadas. Datos: [inventados].' },
        { texto: 'Genera las imágenes en Gemini (o reutiliza tu afiche), la voz en ElevenLabs y la música en Eleven Music.' },
        { texto: 'Monta el clip en CapCut o Canva: voz, música baja e imágenes. Ajusta a 60 segundos sin acelerar la voz y exporta en MP4.' },
        { texto: 'Completa la ficha de uso ético con cada recurso, su herramienta, su plan, su licencia y el consentimiento.' }
      ],
      kit: { bloques: [
        { titulo: 'Tema de ejemplo', texto: 'Cómo pedir materiales a la bodega: formulario de siempre, hasta las 15:00, y se retiran al día siguiente desde las 9:00.' },
        { titulo: 'Reparto de 60 segundos', texto: 'Apertura 8 · tres puntos clave de 10 a 12 · llamado a la acción 10 · cierre 8' }
      ] }
    },

    /* ---------------- Módulo 5 · Tema 1 ---------------- */
    'm5-1': {
      quien: 'Rosa, secretaria de un centro médico',
      ejemplo: {
        'preguntas.0.1': 'Se repite cada día; me quita tiempo; mejora algo para los pacientes (3 sí)', 'preguntas.0.2': 'Usa datos personales (1 sí)',
        'preguntas.1.1': 'Se repite cada semana; me quita tiempo (2 sí)', 'preguntas.1.2': 'Ninguno (0 sí)',
        'preguntas.2.1': 'Se repite cada día; mejora algo para los pacientes (2 sí)', 'preguntas.2.2': 'Datos de salud; afecta a una persona; difícil notar el error (3 sí)',
        'matriz.0.0': 'Enviar recordatorios de hora', 'matriz.0.1': 'Alto', 'matriz.0.2': 'Bajo', 'matriz.0.3': 'Empieza aquí',
        'matriz.1.0': 'Ordenar el inventario de insumos', 'matriz.1.1': 'Alto', 'matriz.1.2': 'Bajo', 'matriz.1.3': 'Empieza aquí',
        'matriz.2.0': 'Responder consultas sobre exámenes', 'matriz.2.1': 'Alto', 'matriz.2.2': 'Alto', 'matriz.2.3': 'Con supervisión',
        'primero': 'Va primero enviar recordatorios de hora («Empieza aquí»): se repite cada día y evita horas perdidas, y su riesgo es bajo porque el mensaje solo repite la hora de la planilla.'
      },
      pasos: [
        { texto: 'Elige 3 tareas de tu cargo que se repiten, siguen reglas y trabajan con información. Si te cuesta, pídele ideas a Gemini y elige tú:',
          prompt: 'Trabajo como [tu cargo] en [tipo de empresa]. Dame 8 tareas típicas de este cargo que se repiten, siguen reglas y ' +
            'trabajan con información. Escribe cada una con un verbo y un objeto, como «registrar facturas». No inventes datos de mi empresa.' },
        { texto: 'Para cada tarea, responde sí o no a las tres preguntas de impacto y a las tres de riesgo. Dos o tres «sí» = alto.' },
        { texto: 'Arma la matriz: una fila por tarea con su impacto, su riesgo y su cuadrante.' },
        { texto: 'Escribe 2 líneas: qué tarea va primero, su cuadrante, una razón de impacto y otra de riesgo.' }
      ],
      kit: { bloques: [
        { titulo: 'Tareas de ejemplo (otros cargos)', texto: 'Registrar facturas · agendar reuniones · responder la misma consulta por correo · actualizar la planilla de pedidos · enviar el resumen semanal' },
        { titulo: 'Los cuatro cuadrantes', texto: 'Empieza aquí (alto impacto, bajo riesgo) · Con supervisión (alto y alto) · Si sobra tiempo (bajo y bajo) · No automatices (bajo impacto, alto riesgo)' }
      ] }
    },

    /* ---------------- Módulo 5 · Tema 2 ---------------- */
    'm5-2': {
      quien: 'Rosa, secretaria de un centro médico',
      ejemplo: {
        'tarea': 'Enviar recordatorios de hora a los pacientes del día siguiente. Lo armé en Make.',
        'pasos.0.1': 'Se inicia todos los días a las 16:00', 'pasos.0.2': 'La hora programada', 'pasos.0.3': 'La orden de partir', 'pasos.0.4': 'Make (programador)',
        'pasos.1.1': 'Lee las horas de mañana', 'pasos.1.2': 'Planilla de horas', 'pasos.1.3': 'Nombre, correo y hora de cada paciente', 'pasos.1.4': 'Hojas de cálculo',
        'pasos.2.1': 'Redacta el recordatorio', 'pasos.2.2': 'Nombre y hora', 'pasos.2.3': 'Un texto breve por paciente', 'pasos.2.4': 'IA (Gemini en Make)',
        'pasos.3.1': 'Envía el correo', 'pasos.3.2': 'Texto y correo', 'pasos.3.3': 'Recordatorio enviado', 'pasos.3.4': 'Gmail',
        'capturas': '(En el Word: captura 1, el escenario de Make con los 4 pasos; captura 2, el correo de prueba recibido.)',
        'falla.0.1': 'Una fila con el nombre pero sin hora', 'falla.1.1': 'La IA escribió «su hora de las 10:00», una hora inventada',
        'falla.2.1': 'Paso 3, la IA', 'falla.3.1': 'Agregué un filtro antes del paso 3: si la hora está vacía, no sigue; y al prompt: «usa solo la hora que te doy»',
        'falla.4.1': 'La fila sin hora se detuvo y las demás llegaron bien'
      },
      pasos: [
        { texto: 'Elige una tarea de tu cargo que se repita: puede ser la que va primero en tu matriz.' },
        { texto: 'Diseña el flujo en 3 a 5 pasos, con lo que recibe y entrega cada uno. Si quieres, pide un borrador:',
          prompt: 'Quiero automatizar [tu tarea] con [Make / acciones programadas de Gemini / tareas programadas de ChatGPT], sin programar. ' +
            'Propón un flujo de 3 a 5 pasos en una tabla con: qué hace, qué recibe, qué entrega y con qué herramienta. Al menos un paso usa ' +
            'IA y otro usa correo, planilla o calendario. Usa solo datos inventados.' },
        { texto: 'Constrúyelo y hazlo correr con datos inventados. Toma 2 capturas: el flujo armado y el resultado de una ejecución.' },
        { texto: 'Pruébalo con un caso pensado para que falle (uno casi vacío o uno que la condición debe detener). Ubica el paso, corrige, repite y anota.' }
      ],
      kit: { bloques: [
        { titulo: 'Planilla de prueba (inventada)', texto: 'Nombre · Correo · Hora\nPaciente A · paciente.a@ejemplo.cl · 9:30\nPaciente B · paciente.b@ejemplo.cl · 11:00\nPaciente C · paciente.c@ejemplo.cl · (vacío)' },
        { titulo: 'Casos para que falle', texto: 'Una fila sin hora · una fila sin correo · una hora escrita como «nueve y media» · una fila con texto muy largo' }
      ] },
      traer: {
        desde: 'm5-1', texto: 'Traer la tarea de tu matriz',
        armar: function (o) { var t = o['matriz.0.0']; return t ? { 'tarea': limpio(t) + '. Lo armé en ' } : null; },
        falta: 'tu matriz de la actividad 5'
      }
    },

    /* ---------------- Módulo 5 · Tema 3 ---------------- */
    'm5-3': {
      quien: 'Rosa, secretaria de un centro médico',
      ejemplo: {
        'flujo': 'Recordatorios de hora: a las 16:00 se inicia → lee la planilla de horas → la IA redacta → un correo lo envía.',
        'controles.0.1': 'No se inicia y nadie recibe su recordatorio', 'controles.0.2': 'Error en cadena', 'controles.0.3': 'Bajo', 'controles.0.4': 'Ninguno: el aviso del paso 4 lo muestra',
        'controles.1.1': 'Una hora mal escrita en la planilla', 'controles.1.2': 'Error en cadena', 'controles.1.3': 'Alto', 'controles.1.4': 'La secretaria de turno revisa la planilla a las 15:30',
        'controles.2.1': 'La IA inventa una hora o agrega datos de salud', 'controles.2.2': 'Privacidad', 'controles.2.3': 'Alto', 'controles.2.4': 'La secretaria aprueba los mensajes antes de enviar',
        'controles.3.1': 'Llega al correo de otra persona', 'controles.3.2': 'Privacidad', 'controles.3.3': 'Alto', 'controles.3.4': 'Revisión de correos junto con la aprobación anterior',
        'contingencia.0.1': 'Un paciente llama sin recordatorio o Make avisa error por correo',
        'contingencia.1.1': 'La secretaria apaga el escenario en Make',
        'contingencia.2.1': 'La secretaria llama a los pacientes de mañana con la planilla impresa',
        'contingencia.3.1': 'Revisa en el historial a quién no llegó y le escribe a mano',
        'contingencia.4.1': 'A la jefa de recepción',
        'contingencia.5.1': 'La jefa de recepción decide cuándo vuelve a funcionar',
        'efecto': 'Los controles detienen horas mal escritas y mensajes con datos de más antes de que salgan. Toman unos 10 minutos al día y valen la pena: un error llegaría a todos los pacientes.'
      },
      pasos: [
        { texto: 'Arma la tabla con una fila por paso: qué podría salir mal, si es un error en cadena, privacidad o sesgo, y si es bajo o alto. Para no olvidar riesgos:',
          prompt: 'Actúa como auditor de procesos. Este es mi flujo automatizado: [pasos del flujo, con datos inventados]. Para cada paso, ' +
            'dime qué podría salir mal y si es un error en cadena, un problema de privacidad o un sesgo. No propongas todavía soluciones.' },
        { texto: 'A cada riesgo alto, un punto de control: dónde revisa una persona y quién es responsable (un cargo). Lo que sale hacia otras personas se revisa antes de salir.' },
        { texto: 'Escribe el plan de contingencia: seis respuestas cortas, con acciones concretas y sin depender de la herramienta que falló.' },
        { texto: 'Escribe 2 líneas sobre el efecto: qué errores detendrían tus controles y si valen el tiempo que piden.' }
      ],
      kit: { bloques: [
        { titulo: 'El flujo de Rosa (ficticio)', texto: '1. Todos los días a las 16:00 se inicia. 2. Lee en la planilla de horas el nombre, el correo y la hora de cada paciente del día siguiente. 3. La IA redacta un recordatorio para cada uno. 4. Un correo automático lo envía. Hoy nadie revisa nada.' },
        { titulo: 'Tipos de riesgo', texto: 'Error en cadena (se repite en los pasos siguientes) · Privacidad (datos personales donde no deben estar) · Sesgo (trata distinto a un grupo de personas)' }
      ] },
      traer: {
        desde: 'm5-2', texto: 'Traer tu flujo de la actividad 6',
        armar: function (o) {
          var ps = [0, 1, 2, 3, 4].map(function (i) { return limpio(o['pasos.' + i + '.1']); }).filter(Boolean);
          return ps.length ? { 'flujo': ps.join(' → ') } : null;
        },
        falta: 'tu flujo de la actividad 6'
      }
    }
  };
})();
