"""Notas del relator del taller 3, en tono objetivo (14-12-2026).

Salen del guion de la clase (docs/guion-leido.md) y de las notas anteriores de cada lámina, redactadas de forma
impersonal: qué establece la lámina, qué se pregunta, qué datos se dan y qué se hace en pantalla.

Van en el orden de las láminas. Cada entrada es (clave, tiempo, párrafos): la clave debe estar en el título de
la lámina que ocupa ese lugar; si no calza, armar.py avisa y deja la nota anterior de esa lámina.
"""
import html
import re

FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSeEKxJV16ZT8RqTTucXOQsAQfZNLAg3KT6VxO9UXkwWwq13zw/viewform'
ANIM = '<b>En pantalla:</b> la animación de apertura dura unos 6 segundos; un clic o Enter la inicia, S la salta y A la repite.'
ESQUEMA = '<b>En pantalla:</b> el esquema avanza solo por los cuatro pasos; un clic fija un paso. El detalle está en «Profundiza».'
TARJETAS = ('<b>En pantalla:</b> cada tarjeta abre qué hacer (los pasos del aula), qué entregar (formato y extensión), '
            'cómo se evalúa, consejos y dónde se sube. Se recorren todas antes de abrir las salas')
PLANTILLA = ('<b>Qué mostrar:</b> el primer paso «Lo que pide esta actividad» (requisitos, formato, rúbrica y consejos), '
             'el ejemplo en gris, los datos de prueba, el prompt con «Copiar y abrir Gemini», la cuenta regresiva y la '
             'descarga en Word o PDF. Lo escrito queda solo en el navegador de cada persona.')

NOTAS = [
    # ---------------------------------------------------------------- Apertura
    ('Bienvenida', 'antes de las 18:00', [
        '<b>Función:</b> lámina de espera mientras se conectan los participantes.',
        '<b>Consigna:</b> saludo y solicitud de escribir en el chat desde dónde se conecta cada persona.',
        '<b>Contexto:</b> el GIF de EMPO con café se hizo con ChatGPT Images 2.6 a partir del EMPO real (14-12-2026). Adelanta el Hack 1.',
    ]),
    ('Portada', '1:00', [
        '<b>Contenido:</b> bienvenida al taller 3. La sesión dura 4 horas y cubre los siete temas de los módulos 4 y 5, con sus siete entregas en el aula. Dos objetivos: crear contenido con IA y automatizar una tarea, con licencias claras y revisión de una persona.',
        '<b>Avisos:</b> la sesión se graba (indicar para qué se usa la grabación). Las demostraciones del relator usan planes de pago; las entregas de los participantes se hacen con versiones gratuitas.',
        '<b>En pantalla:</b> el logo se enciende solo al llegar. Un clic en el logo, o la tecla E, activa la bienvenida.',
    ]),
    ('Noticias de la semana', '1:30', [
        '<b>Pregunta al chat:</b> «¿Cuál de estas cinco noticias cambia algo en su trabajo?» Respuesta de una palabra. Pausa de 15 segundos; lectura de dos respuestas.',
        '<b>Contenido:</b> cinco noticias recientes de IA. La destacada es Nano Banana 3: genera imágenes en capas (fondo, objetos y texto por separado), lo que permite mover un elemento sin rehacer la imagen. Se retoma en el Hack 1.',
        '<b>En pantalla:</b> cada tarjeta abre la noticia completa con su pregunta para el chat. Duet y los minis conectan con el módulo 5 (agentes con permisos y una persona que aprueba).',
        '<b>Dato de contexto:</b> Sora (OpenAI) cerró su app y su sitio el 26-04-2026. En Google, el video lo genera Gemini Omni; Veo 3.1 Lite queda como alternativa económica.',
    ]),
    ('El equipo del taller', '1:00', [
        '<b>Contenido:</b> presentación del equipo: coordinación (Natalia y Liss), facilitación en salas (Kervy y Luis) y apoyo administrativo (Anyeli). Saludo breve de cada persona, unos 30 segundos en total.',
        '<b>Uso posterior:</b> los cargos que aparezcan en los saludos del chat sirven para los ejemplos del día.',
    ]),
    ('Ventanilla de EMPO: cómo vas', '2:00', [
        f'<b>Acción:</b> pegar en el chat el enlace del formulario: {FORM}',
        '<b>Consigna:</b> cada participante responde cuatro preguntas: cómo va con las tareas del curso, en qué se le puede ayudar, qué le ha gustado y qué se puede mejorar. Solo la primera es obligatoria. Sin datos personales ni de su empresa. Pausa de 70 segundos.',
        '<b>Qué se anuncia:</b> EMPO leerá las respuestas y la ayuda pedida se responderá más tarde en el taller. No se anuncia cómo: es la sorpresa del módulo 5.',
        '<b>Funcionamiento:</b> la tarea programada corre a las 18:40. El resultado queda en el dashboard «Ventanilla de EMPO» (carpeta consultas-empo, archivo index.html) y se comenta en la lámina «La Ventanilla de EMPO» (módulo 5, tema 2). El dashboard abre en la vista «Para proyectar»; la vista «Equipo» agrega qué gustó, qué piden mejorar y lo que debe resolver una persona. Un borrador de correo avisa al equipo.',
    ]),
    ('¿Por qué aprender esto?', '1:30', [
        '<b>Pregunta al chat:</b> «¿Cuántos ya usan IA en el trabajo sin que nadie se lo haya pedido?» Respuesta de sí o no. Pausa de 10 segundos.',
        '<b>Datos:</b> en Chile, el 76 % de las personas usa IA y el 58 % produce cosas nuevas con ella; el 59 % no se siente preparado para detectar sus errores. Chile lidera el índice latinoamericano de IA (ILIA) por cuarto año, con 71,4 puntos, pero solo el 13,5 % de las empresas la usa. El ILIA es un índice de 0 a 100, no un porcentaje.',
        '<b>Idea:</b> el uso va por delante de la capacidad de revisar. La sesión practica las dos cosas: crear y revisar.',
        '<b>En pantalla:</b> cada estudio abre sus cifras. «Ver las cifras en un gráfico» las muestra juntas en barras.',
    ]),
    ('¿Dónde estamos?', '0:45', [
        '<b>Contenido:</b> el curso tiene seis módulos y 22 aprendizajes esperados, con una entrega por cada uno. Los talleres 1 y 2 cubrieron los módulos 1 a 3. Este taller cubre los módulos 4 y 5: siete temas y siete entregas. El taller 4 corresponde al módulo 6, el proyecto final.',
        '<b>En pantalla:</b> un clic en un módulo (o las teclas 1 a 6; Enter pasa al siguiente) muestra su detalle. En los módulos 4 y 5, un clic en un tema lleva a su portadilla.',
    ]),
    ('La ruta de hoy', '0:45', [
        '<b>Contenido:</b> módulo 4 (cuatro temas y una sala de una hora), receso de 15 minutos a las 20:00, módulo 5 (tres temas y otra sala de una hora) y cierre a las 22:00.',
    ]),
    ('7 actividades', '1:30', [
        '<b>Contenido:</b> son las siete prácticas evaluadas de los módulos 4 y 5. Rúbrica de tres criterios (45, 45 y 10 %); nota y comentario en hasta 3 días hábiles; se aprueba con 60 puntos.',
        '<b>Regla:</b> solo datos inventados. Una entrega con datos reales queda en 0 y se reenvía.',
        '<b>Idea que une cada módulo:</b> en el módulo 4, una campaña en cuatro piezas: un mismo mensaje para la ficha, el afiche, el audio y el clip; el clip reutiliza el afiche y el audio. En el módulo 5, la tarea de la matriz es la que se automatiza en el flujo y la que se controla en el tema 3.',
        '<b>Detalle:</b> cada actividad se explica en la lámina «Misión», antes de su sala.',
    ]),

    # ---------------------------------------------------------------- Módulo 4 · Tema 1
    ('Ecosistema multimedia con IA', '1:15', [
        '<b>Pregunta al chat:</b> «¿Con qué herramienta harían un afiche para su oficina?» Pausa de 20 segundos; lectura de dos respuestas. La respuesta se retoma en la lámina de licencias.',
        ANIM,
        '<b>Si falta tiempo en este tema:</b> se omite «Por dentro: ¿cómo crea texto, imagen y sonido?».',
    ]),
    ('Módulo 4 · Tema 1', '1:45', [
        '<b>Idea:</b> un mismo documento puede tomar varios formatos. Cambia quién lo recibe y dónde; el contenido no cambia.',
        '<b>Ejemplo (ficticio):</b> un procedimiento de evacuación se convierte en afiche para el pasillo, aviso por altavoz, video para personal nuevo, checklist, versión en otro idioma y pódcast.',
        '<b>Pregunta al chat:</b> «¿Qué documento de su trabajo merece otro formato?» Pausa de 15 segundos.',
        '<b>En pantalla:</b> «Usos en tu trabajo» abre una tabla para elegir el formato según la necesidad. Precisión: un contrato convertido en pódcast ayuda a entenderlo, pero no reemplaza su lectura.',
    ]),
    ('Por dentro: ¿Cómo crea texto, imagen y sonido?', '1:00', [
        '<b>Idea:</b> texto, imagen y sonido se representan como números en un mismo «mapa». Por eso una misma herramienta puede generar los tres. Se explica sin fórmulas.',
        '<b>Consecuencia:</b> el modelo aprendió de millones de obras. La licencia de lo generado no la define el modelo, sino la empresa que lo ofrece.',
        ESQUEMA,
    ]),
    ('Elige por pieza, licencia y riesgo', '2:00', [
        '<b>Orden de la elección:</b> primero el tipo de pieza (imagen, audio o video), para quién y dónde se verá; después, la licencia de lo generado; al final, un riesgo.',
        '<b>Tres preguntas a los términos de cada herramienta:</b> de quién es el resultado, qué uso permite y qué prohíbe. Se anota la fecha de lectura, porque los planes gratuitos cambian.',
        '<b>Ejemplo:</b> Designer es gratuito, pero su licencia es personal y no comercial. Un afiche que la empresa pone en su oficina no es uso personal, aunque no se venda. ElevenLabs gratuito sirve para una reunión interna; si el audio se publica, lleva «elevenlabs.io» o «11.ai» en el título.',
        '<b>Relación con la evaluación:</b> esta tabla es la que pide la ficha de la actividad 1.',
    ]),
    ('¿Se puede o no se puede?', '3:00', [
        '<b>Dinámica:</b> se lee cada caso, el grupo responde «se puede» o «no se puede» en el chat (pausa de 10 segundos) y se gira la tarjeta. Son los tres casos de Camila en las prácticas del aula.',
        '<b>Respuestas:</b> 1) Afiche de la oficina hecho en Designer: no se puede; la licencia es personal. 2) Cambiar el color de un ícono con licencia CC BY-ND: no se puede; ND significa «sin obras derivadas». 3) Clonar la voz de la gerenta con audios de reuniones: no se puede sin su consentimiento por escrito.',
        '<b>Cierre:</b> gratuito no equivale a libre. Cada herramienta y cada recurso tiene condiciones que hay que leer.',
    ]),

    # ---------------------------------------------------------------- Módulo 4 · Tema 2
    ('Imágenes y gráficos', '1:00', [
        '<b>Pregunta al chat:</b> «¿Qué necesita recordar su equipo este mes?» Pausa de 15 segundos; lectura de dos respuestas. Ese recordatorio es el tema del afiche de la actividad 2.',
        ANIM,
        '<b>Plan del tema:</b> una sola demostración en vivo, en «Tip: pedir una imagen». Si falta tiempo, se omite «Por dentro: ¿cómo nace una imagen desde el ruido?».',
    ]),
    ('Módulo 4 · Tema 2', '1:15', [
        '<b>Caso principal («Peligros en obras viales»):</b> investigadores tomaron 75 relatos de accidentes graves en obras viales y generaron 750 imágenes para capacitar. Con una imagen por caso, ocho de cada diez sirvieron para enseñar. Es una investigación, no una empresa.',
        '<b>Valor:</b> permite mostrar peligros sin exponer a personas.',
        '<b>Otros casos:</b> diseño de envases (en Barbie, el equipo genera ideas de fondo y color con IA y después las pulen personas) y comercio.',
        '<b>En pantalla:</b> «Demo para hoy» propone generar una bodega con siete riesgos para que el chat los busque.',
    ]),
    ('Por dentro: ¿Cómo nace una imagen desde el ruido?', '0:45', [
        '<b>Idea:</b> la imagen se genera a partir de ruido, y el texto del pedido guía el proceso.',
        '<b>Consecuencias para la actividad 2:</b> el modelo dibuja formas, no escribe; por eso las letras salen defectuosas, la imagen se pide sin texto y el título se agrega en Canva. Además reproduce los sesgos de sus datos; por eso se revisa.',
        '<b>En pantalla:</b> un clic en cada uno de los cuatro pasos; la imagen de la derecha pasa del ruido a la imagen limpia. El detalle está en «Profundiza».',
    ]),
    ('Del prompt al afiche', '1:15', [
        '<b>Cuatro pasos:</b> mensaje (seis palabras como máximo), prompt, revisión y texto agregado después en Canva.',
        '<b>Revisión:</b> es el criterio de 45 % de la rúbrica. Se buscan sesgos (quién hace la acción y quién solo mira) y defectos (letras inventadas, manos raras, objetos sin sentido). Se corrige cambiando el prompt o editando solo esa zona, y se registra en la nota de tres líneas.',
        '<b>Ejemplo de prompt:</b> «Ilustración plana de una oficina al atardecer, una persona apaga la luz de la sala al salir, colores cálidos, formato vertical 4:5, sin texto».',
    ]),
    ('Tip: pedir una imagen', '2:30', [
        '<b>Demostración en vivo (la única del tema):</b> 1) mostrar el pedido débil, «Haz una imagen de pausas activas», y preguntar al chat qué le falta (pausa de 15 segundos); 2) pulsar «Mejorar el pedido»; 3) usar «Copiar y abrir Gemini»; 4) mientras genera (unos 40 segundos), recorrer las partes del pedido: quién aparece, qué hace, dónde, con qué luz y en qué formato.',
        '<b>Idea:</b> la diferencia de resultado depende del pedido, no de la herramienta.',
        '<b>Precisiones:</b> la foto de la lámina se generó el 09-12-2026 con ese mismo pedido (Nano Banana 3), sin retoque. En vivo saldrá otra: cada generación es distinta. Para el afiche de la actividad 2 se agrega «formato vertical 4:5».',
    ]),
    ('Hack 1', '2:15', [
        '<b>Hack:</b> el mismo pedido en dos motores, Nano Banana 3 (Gemini) y ChatGPT (Images 2.6), con la misma imagen de EMPO como referencia.',
        '<b>Dinámica:</b> se arrastra la línea para comparar y se pide votación en el chat: «¿Cuál y por qué?» Pausa de 20 segundos.',
        '<b>Criterios de comparación:</b> fidelidad a EMPO, texto bien escrito («PAUSAS ACTIVAS · 11:00») y si se dibujaron los seis dedos.',
        '<b>En pantalla:</b> pestaña «Capas», la novedad de Nano Banana 3 (fondo, objetos y texto separados; color por código hex). Pestaña «GIF», la novedad de Images 2.6. Tips: «Invisible no es inexistente» (SynthID y C2PA) y «No clones voces ajenas».',
        '<b>Idea:</b> antes de elegir un motor, conviene compararlo con el mismo pedido. <b>Opcional, si hay tiempo:</b> el prompt de cumplimiento; lo que la IA no pueda confirmar queda marcado con ⚠️ y se verifica en los términos oficiales.',
    ]),

    # ---------------------------------------------------------------- Módulo 4 · Tema 3
    ('Audio y música', '1:00', [
        '<b>Pregunta al chat:</b> «¿Qué aviso de su trabajo se entiende mejor escuchado que leído?» Pausa de 15 segundos; lectura de dos respuestas.',
        ANIM,
        '<b>Plan del tema:</b> sin demostración en vivo; basta el audio del hack de voz. Si falta tiempo, se omite «Por dentro: ¿cómo se convierte un texto en una voz?».',
    ]),
    ('Módulo 4 · Tema 3', '1:30', [
        '<b>Casos:</b> 1) Temuco: una línea telefónica con IA atiende trámites las 24 horas, junto a personas; antes se ordenó toda la información municipal. 2) Polonia: un centro cultural grabó la descripción de 18 pinturas para personas con discapacidad visual o cognitiva. 3) Cámara de los Lores: una parlamentaria que desde 2012 dependía de que otra persona leyera sus discursos habló este año con su propia voz, recreada con IA a partir de grabaciones antiguas.',
        '<b>Idea:</b> el tercer caso muestra el uso correcto de la clonación: la voz propia y con consentimiento. Conecta con «Así te clona una herramienta».',
        '<b>Precisiones:</b> los casos de Polonia y de la parlamentaria los publica ElevenLabs, que vende la herramienta. El plan gratuito de ElevenLabs es de uso personal, sin uso comercial y con atribución: audio gratuito no es audio para publicar.',
    ]),
    ('Por dentro: ¿Cómo se convierte un texto en una voz?', '0:45', [
        '<b>Idea:</b> el sistema de voz debe interpretar cómo se lee lo escrito («Ud.», «16:00»). Por eso el guion se escribe como se dice.',
        '<b>Puntuación:</b> dirige la lectura. Comas y puntos marcan las pausas de la voz.',
        ESQUEMA,
    ]),
    ('Escribe para el oído', '1:45', [
        '<b>Dinámica:</b> lectura en voz alta del pedido débil, de corrido (unos 10 segundos); «Mejorar el pedido»; lectura del pedido mejorado (unos 15 segundos). El grupo compara. El pedido débil es la apertura que Gemini le dio a Camila en el caso del aula.',
        '<b>Criterios de un guion para el oído:</b> frases cortas, una pregunta al comienzo, una sola idea y, al final, la acción que se pide.',
        '<b>Actividad 3:</b> guion de 20 a 40 segundos, locución en ElevenLabs con una voz prediseñada, pista de Eleven Music o Canva y montaje en CapCut con la música baja. La nota de tres líneas revisa los derechos de la voz y de la música, y el consentimiento.',
        '<b>Licencias:</b> voz prediseñada o la propia; la voz de otra persona, solo con su consentimiento por escrito. Si se publica lo hecho con el plan gratuito, lleva «elevenlabs.io» o «11.ai» en el título, y «Eleven Music» si es música.',
    ]),
    ('Hack: tu voz como skill', '1:30', [
        '<b>Secuencia:</b> se reproduce el audio (unos 10 segundos): habla EVA y después EMPO. Cada voz sale de su propia skill; por eso suena igual cada vez.',
        '<b>Pestañas:</b> EMPO: voz gratuita de Windows procesada por un script que la vuelve metálica; se eligió entre veinte y quedó guardada. EVA: voz de catálogo con ajustes fijos y la regla de no cambiarla.',
        '<b>Pestaña «Tu voz»:</b> diseñar una voz en vez de clonar una, ajustarla una vez y guardarla como skill. El prompt se puede copiar y mostrar en Claude.',
    ]),
    ('Así te clona una herramienta', '2:30', [
        '<b>Contenido:</b> cinco pasos de una herramienta de avatares. El paso 2 es el central: la plataforma exige un video de consentimiento de la misma persona antes de crear el avatar. Sin ese video, el avatar no se crea.',
        '<b>En pantalla:</b> el diagrama muestra el camino y esa decisión. Abajo, la sincronía entre la onda del audio y la forma de la boca en cada sílaba (los «visemas»). Es un esquema, no un avatar real. Un clic en la onda abre la otra vía: cómo se creó EVA.',
        '<b>EVA:</b> no es un clon de nadie. EVA es una IA, creada con imágenes en varias posiciones y un avatar de foto de HeyGen. Siempre se declara que es una IA.',
        '<b>Usos y riesgos:</b> mensaje de bienvenida que se actualiza sin volver a grabar, el mismo aviso en otro idioma, cápsulas de capacitación. Riesgos: suplantación, desinformación y el derecho de cada persona sobre su imagen y su voz.',
        '<b>Regla:</b> solo la voz y el rostro propios, o los de quien lo autorizó por escrito, y se informa que es un avatar.',
    ]),

    # ---------------------------------------------------------------- Módulo 4 · Tema 4
    ('Clips y video breve', '1:00', [
        '<b>Pregunta al chat:</b> «¿Qué le contarían a su equipo en un minuto?» Pausa de 15 segundos; lectura de dos respuestas.',
        ANIM,
        '<b>Plan del tema:</b> una sola demostración en vivo, en Flow, durante el Hack 2, en la pestaña «Clip de producto». Si falta tiempo, se omite «Por dentro: ¿por qué los clips con IA son tan cortos?».',
    ]),
    ('Módulo 4 · Tema 4', '1:15', [
        '<b>Caso principal:</b> LATAM capacita con más de 300 videos hechos con IA, en tres idiomas. Un video tomaba entre 30 y 60 días; ahora, cinco como máximo. Para actualizarlo se edita el guion, sin volver a grabar.',
        '<b>Precisión:</b> el caso lo publica la empresa que vende la herramienta. Muestra lo que es posible; no es una evaluación independiente.',
        '<b>En pantalla:</b> «Demo para hoy» propone convertir un manual ficticio en un video breve con Gemini Notebook.',
    ]),
    ('Por dentro: ¿Por qué los clips con IA son tan cortos?', '0:45', [
        '<b>Idea:</b> un video son 24 imágenes por segundo. Un minuto supera las 1.400 imágenes, y en todas el sujeto debe mantenerse igual. Por eso los modelos generan clips de pocos segundos y un minuto se arma por secuencias.',
        '<b>Relación con la actividad 4:</b> guion por secuencias, una idea por secuencia, y montaje.',
        '<b>En pantalla:</b> la cinta de la derecha muestra los cuadros; un clic en cada paso. El detalle está en «Profundiza».',
    ]),
    ('Un clip de 60 segundos', '1:30', [
        '<b>Estructura:</b> cuatro tramos (apertura, puntos clave, llamado a la acción y cierre) que suman 60 segundos; se acepta de 55 a 65. Los segundos de cada tramo son una guía, no una regla.',
        '<b>Recomendación:</b> cronometrar la locución antes de montar. No se acelera la voz para que quepa.',
        '<b>Reutilización:</b> el clip usa el afiche (tema 2) como imagen y el audio (tema 3) como base de la locución. Bastan imágenes fijas; el movimiento con Flow es opcional.',
        '<b>Entrega:</b> si el MP4 supera el peso que admite el aula, se sube a Drive o a YouTube como «no listado» y se pega el enlace.',
    ]),
    ('Hack 2', '3:30', [
        '<b>Hack:</b> tres atajos para pasar de una idea a un video, uno por pestaña. Cada estación se ilumina sola y se puede tocar.',
        '<b>Clip de producto:</b> primero se genera la imagen y se usa como primer cuadro del video; así el resultado no depende del azar. En Google, el video lo genera Gemini Omni; Veo 3.1 Lite queda como alternativa económica.',
        '<b>Demostración en Flow (unos 40 segundos):</b> se sube como primer cuadro la foto generada en el tip de imagen y se pide una sola acción, un movimiento de cámara y el sonido. El clip queda generando mientras se recorren las otras pestañas; conviene tener uno listo, porque puede tardar un par de minutos y consume créditos.',
        '<b>Avatar que presenta:</b> la flecha de retorno indica que, si la jefatura no aprueba, se vuelve al guion. <b>Minuta a video:</b> es la vía más rápida, pero exige verificar las cifras.',
        '<b>Pestaña «Que salga consistente»:</b> cinco consejos para mantener la cara y el estilo entre clips. Con dos imágenes, se pide que el clip parta en la primera y termine en la segunda. El ejemplo es EMPO: apagado en el primer cuadro, saludando en el último; el clip del centro muestra lo que la IA genera entre ambos.',
        '<b>Cierre:</b> se muestra en Flow el clip generado (unos 20 segundos).',
    ]),

    # ---------------------------------------------------------------- Salas 1, plenaria y receso
    ('Misión: entregas del módulo 4', '2:00', [
        '<b>Contenido:</b> cuatro actividades sobre una misma campaña. El clip reutiliza el afiche y el audio.',
        TARJETAS + ' (unos 60 segundos).',
        '<b>Alternativa:</b> si el clip no se alcanza a montar en la sesión, queda listo el guion por secuencias y se monta después.',
    ]),
    ('Abre tus plantillas: módulo 4', '1:00', [
        '<b>Acción:</b> mostrar una plantilla y pegar el enlace en el chat (unos 60 segundos).',
        PLANTILLA,
        '<b>Módulo 4:</b> la plantilla arma el documento que acompaña a la pieza (la ficha, la nota de tres líneas, la ficha de uso ético). La imagen, el audio y el clip se hacen en sus herramientas y se suben junto con el documento.',
    ]),
    ('A trabajar: módulo 4', '60 minutos', [
        '<b>Acción:</b> abrir las salas e iniciar la cuenta de 60 minutos (clic o tecla T). Recorrer las salas.',
        '<b>Ritmo:</b> aviso por difusión cada 15 minutos para pasar a la actividad siguiente.',
        '<b>Pendientes:</b> lo que no se termine se completa y se sube durante la semana. Si el clip no alcanza, queda listo el guion por secuencias.',
    ]),
    ('Plenaria: módulo 4', '7:00', [
        '<b>Dinámica:</b> tres voluntarios comparten pantalla, unos 2 minutos cada uno.',
        '<b>Preguntas:</b> «¿Qué descubrieron al leer una licencia?» y «¿Qué sesgo o defecto corrigieron?»',
        '<b>Cierre de cada intervención:</b> se resume lo dicho y se relaciona con la rúbrica.',
    ]),
    ('Receso', '15 minutos (20:00 a 20:15)', [
        '<b>Acción:</b> iniciar la cuenta (clic o tecla T), anunciar el regreso a las 20:15 y dejar la lámina a la vista.',
        '<b>Aviso:</b> para la segunda parte conviene tener un computador abierto; Make se arma mejor ahí.',
        '<b>Comprobación durante el receso:</b> que la tarea de la Ventanilla corrió a las 18:40 y que la lámina «La Ventanilla de EMPO» muestra las respuestas.',
    ]),

    # ---------------------------------------------------------------- Módulo 5 · Tema 1
    ('Potencial de automatización', '1:00', [
        '<b>Pregunta al chat:</b> «¿Qué tarea repiten tanto que preferirían no volver a hacerla?» Pausa de 20 segundos. Conviene anotar una respuesta: se usa en «¿Qué automatizo primero?».',
        ANIM,
    ]),
    ('Módulo 5 · Tema 1', '1:30', [
        '<b>Medición:</b> el gobierno británico midió el uso de IA con 20.000 funcionarios: 26 minutos menos al día. Una segunda medición, más rigurosa, dio 19 minutos. Son unos 20 minutos diarios: más de una hora y media a la semana.',
        '<b>Renca:</b> un robot de software tramita las licencias médicas del personal, sin IA y con reglas claras. Muestra que mucha automatización útil no requiere IA.',
        '<b>OIT:</b> uno de cada cuatro empleos está expuesto a la IA generativa. La cifra mide exposición, no despidos: lo más probable es que el empleo cambie, no que desaparezca. Los empleos administrativos son los más expuestos.',
    ]),
    ('Flujo, automatización, IA y agente', '3:00', [
        '<b>Definiciones:</b> flujo de trabajo: la tarea con sus pasos; existe sin tecnología. Automatización: ejecuta pasos con reglas fijas (determinista). IA: interpreta o genera (probabilística); por eso se revisa. Agente: una IA con objetivo, herramientas y permisos, que elige el paso siguiente y lo ejecuta.',
        '<b>En pantalla:</b> cuatro botones, uno por concepto, y tres flechas entre ellos. Cada botón abre su ficha (qué es, la clave, quién decide el paso siguiente y el ejemplo de Rosa); cada flecha abre la relación entre los dos conceptos que une.',
        '<b>Recorrido sugerido:</b> de izquierda a derecha, alternando concepto y flecha. La pregunta que ordena la lámina es «¿quién decide el paso siguiente?»: una persona, una regla, nadie o la IA.',
        '<b>Pregunta al chat:</b> «¿Qué tarea de su semana es un flujo que todavía hacen a mano?» Pausa de 15 segundos.',
        '<b>Idea:</b> no todo lo automático es IA, y no todo necesita IA. Cuanto más decide la IA sola, más supervisión se requiere.',
    ]),
    ('¿Qué automatizo primero?', '3:30', [
        '<b>Dinámica:</b> se toma una tarea propuesta por el grupo y se pasa por seis preguntas, con respuestas de sí o no en el chat (pausa de 40 segundos). Después se ubica en el cuadrante.',
        '<b>Impacto:</b> ¿se repite a diario o cada semana?, ¿quita tiempo a algo más valioso?, ¿mejora algo para otras personas? <b>Riesgo:</b> ¿usa datos personales?, ¿un error afecta a alguien?, ¿sería difícil notar el error a tiempo?',
        '<b>Criterio:</b> impacto alto y riesgo bajo indican por dónde empezar.',
        '<b>Actividad 5:</b> tres tareas del cargo, con su impacto, su riesgo y su cuadrante, y dos líneas sobre cuál va primero, con una razón de impacto y otra de riesgo. Esa tarea es la que se automatiza en el tema 2.',
    ]),

    # ---------------------------------------------------------------- Módulo 5 · Tema 2
    ('Flujos simples con IA', '0:45', [
        '<b>Pregunta al chat:</b> «¿Qué hacen siempre en los mismos pasos?» Pausa de 10 segundos.',
        ANIM,
        '<b>Plan del tema:</b> las láminas esenciales son el simulador del flujo de Rosa y la Ventanilla de EMPO. Si falta tiempo, se omiten «Por dentro», «El informe que se compila» y «Un video de EVA».',
    ]),
    ('Módulo 5 · Tema 2', '1:00', [
        '<b>Idea:</b> tres flujos reales con la misma forma: un disparador, una IA que clasifica o responde y la derivación a personas de lo sensible.',
        '<b>Casos:</b> Puerto Varas recibe denuncias ambientales por WhatsApp; la IA las clasifica y las deriva. Es un piloto: tiene metas, todavía no resultados. Tesorería transfiere la llamada a una persona cuando hay datos personales.',
    ]),
    ('Por dentro: Lo que viaja entre los pasos', '0:30', [
        '<b>Idea:</b> entre un paso y otro viaja un paquete de datos con nombre (por ejemplo: nombre, hora, correo). Si falta un dato, el paquete viaja incompleto.',
        '<b>En pantalla:</b> el paquete JSON de la derecha muestra cómo ve Make una fila de la planilla. El esquema avanza solo; un clic fija un paso. La lámina siguiente muestra el paquete en movimiento.',
    ]),
    ('Simulador: el flujo de Rosa', '2:00', [
        '<b>Caso:</b> Rosa, secretaria de un centro médico, recuerda cada tarde las horas del día siguiente. Datos inventados.',
        '<b>En pantalla:</b> «Ejecutar con una fila completa»: el paquete pasa por los cinco pasos y el registro muestra cada salida. «Probar con una fila sin hora»: la IA redacta igual (inventa «a la hora acordada»), el filtro lo detiene y avisa a Rosa.',
        '<b>Actividad 6:</b> esa falla corregida es la que se pide. Requisitos: de 3 a 5 pasos, con lo que recibe y entrega cada uno; al menos un paso con IA y otro con correo, planilla o calendario; dos capturas (el flujo armado y un resultado) y una falla corregida.',
        '<b>Herramientas:</b> Make en el computador, o acciones programadas de Gemini o tareas programadas de ChatGPT en el celular. Se conecta solo una cuenta de práctica y se leen los permisos que pide.',
    ]),
    ('Hack 3', '0:45', [
        '<b>Hack:</b> una tarea se repite sola cuando tres cosas quedan escritas una vez: reglas, pasos y calendario. No requiere programar.',
        '<b>Ejemplo (ficticio):</b> el equipo de RR. HH. de una empresa inventada publica una pieza semanal de bienestar. Pestaña 1, la cadena: ChatGPT ayuda a pedir, Claude redacta, Gemini audita y devuelve si falla, una persona aprueba y el programador publica. Pestaña 2, la receta. Pestaña 3, el efecto.',
        '<b>Pregunta opcional al chat:</b> «¿Qué tarea de su semana convertirían en receta?»',
    ]),
    ('Flujo: la Ventanilla de EMPO', '2:15', [
        '<b>Contenido:</b> es el flujo que se ejecutó a las 18:40 con el formulario respondido al comienzo. Contó cómo va el grupo, agrupó la ayuda pedida, la respondió buscando la sección del contenido del curso que corresponde (cada respuesta muestra de dónde salió y una frase literal), y otra IA auditó el resultado. Todo queda en un dashboard; se publica solo cuando una persona lo revisa y ejecuta «python publicar.py».',
        '<b>En pantalla:</b> «Ver el flujo completo» recorre los 9 pasos (unos 30 segundos) y retrocede una vez, cuando la auditoría devuelve.',
        '<b>Punto central:</b> ningún paso envía nada; todos dejan borradores.',
        '<b>Preguntas al chat:</b> «¿Qué de esto compartirían sin revisarlo?» (pausa de 10 segundos) y «¿Qué permiso tiene cada paso?»',
    ]),
    ('Flujo: el informe que se compila', '0:20', [
        '<b>Idea:</b> el mismo esquema sirve para una investigación: cada dato, con su fuente.',
        '<b>Contenido:</b> proceso real del repositorio: cinco documentos de investigación profunda, contraste de cada fuente, tablas unidas (la «tabla de verdad»), una skill con el método y el estilo, y un comando que publica web, PDF y Word.',
        '<b>Alcance:</b> no se muestra el código ni la tabla de posiciones.',
    ]),
    ('Hack 4', '0:40', [
        '<b>Hack:</b> el proceso con que se hace un video de EVA. Avanza solo; un clic en una estación la fija 20 segundos. El video se muestra aparte, antes o después de la lámina.',
        '<b>Estaciones:</b> al centro, Claude Code y el repositorio, que guardan las skills, los guiones y el programa de montaje. Marca: una skill con logotipo, colores y letras. Voz: otra skill con las directrices de guion y de estilo. Guion: una tabla con lo que se oye y lo que se ve, con fuentes revisadas. Flow (Gemini Omni): el retrato es fijo y se usa como primer cuadro, por lo que la cara se mantiene; también genera las tomas de apoyo.',
        '<b>Habla y montaje:</b> primero se genera el audio con una voz fija; después HeyGen sincroniza los labios con ese audio (Claude lo pide por un conector MCP). Whisper ajusta los subtítulos, un programa arma la línea de tiempo y ffmpeg exporta. Al final, una persona aprueba.',
        '<b>Precisión:</b> el borrador con errores es un ejemplo inventado para mostrar la corrección.',
    ]),
    ('Flujo: un video de EVA', '0:45', [
        '<b>Contenido:</b> versión en flujo del hack anterior: diez pasos, de la tendencia a la publicación automática en Instagram (@eva.proyecto01), con la aprobación de una persona antes de publicar.',
        '<b>Flecha de retorno:</b> si una frase cambia, se regenera desde el guion.',
        '<b>Idea:</b> lo que hace repetible el proceso no es la herramienta, sino las reglas escritas. Pregunta opcional al chat: «¿Qué regla de su trabajo explican todas las semanas?»',
    ]),

    # ---------------------------------------------------------------- Módulo 5 · Tema 3
    ('Supervisión humana y riesgos', '0:45', [
        '<b>Pregunta al chat:</b> «¿Qué no dejarían nunca que una máquina envíe sola?» Pausa de 15 segundos.',
        ANIM,
        '<b>Si falta tiempo en este tema:</b> se omite «Por dentro: ¿por qué la IA se equivoca con tanta seguridad?».',
    ]),
    ('Módulo 5 · Tema 3', '2:00', [
        '<b>Idea:</b> tres escalas del mismo error: la falta de revisión humana.',
        '<b>Una persona:</b> este año, en Chile, una abogada presentó ante la Corte Suprema citas de libros que no existen, inventadas por un chatbot. Fue suspendida un mes. Uno de los profesores citados integraba la sala que la sancionó.',
        '<b>Una empresa:</b> el chatbot de Air Canada inventó una regla de reembolso. La aerolínea alegó que el chatbot era «una entidad separada» y tuvo que pagar.',
        '<b>Un Estado:</b> en Australia, un sistema (Robodebt) calculó deudas de personas con beneficios sociales sin revisión humana. Los cálculos eran erróneos.',
        '<b>Cierre:</b> en los tres casos bastaba una persona que revisara. La responsabilidad no se delega. Pausa de 3 segundos.',
    ]),
    ('Por dentro: ¿Por qué la IA se equivoca con tanta seguridad?', '0:45', [
        '<b>Idea:</b> la IA predice, no sabe. Si no tiene el dato, completa la frase igual. El tono seguro de una respuesta no indica que sea correcta; por eso se revisa donde el error cuesta.',
        '<b>Conexión:</b> la votación siguiente pregunta dónde poner el control en el flujo de Rosa.',
        ESQUEMA,
    ]),
    ('¿Dónde revisa una persona?', '2:30', [
        '<b>Caso:</b> en la planilla hay una hora mal escrita (01:30), y esa hora viaja por el flujo.',
        '<b>Dinámica:</b> votación en el chat, del 1 al 4, sobre dónde poner a una persona a revisar (pausa de 20 segundos). Después, «Sin control» muestra el error llegando a los pacientes (doce citados a la 01:30) y se toca el punto más votado.',
        '<b>Respuestas:</b> la 3 (entre «la IA redacta» y el envío) es la del aula: lo que sale hacia otras personas se revisa antes de salir. La 4 también sirve. La 2 detecta la hora errónea, pero no lo que invente la IA. La 1 llega demasiado temprano.',
        '<b>Actividad 7:</b> una fila por paso, con qué puede salir mal, el tipo de riesgo y su nivel (bajo o alto). Cada riesgo alto lleva su control y su responsable.',
    ]),
    ('Si el flujo falla', '1:30', [
        '<b>Contenido:</b> seis respuestas del plan de contingencia: cómo se detecta la falla, cómo se detiene el flujo, cómo se sigue a mano, cómo se recupera lo que falló, a quién se avisa y quién decide.',
        '<b>Pregunta al chat (flujo de Rosa):</b> «Si mañana se cae el flujo, ¿cómo siguen los recordatorios?» Pausa de 15 segundos. Ejemplo de respuesta: la secretaria llama a los pacientes con la planilla impresa.',
        '<b>Precisión:</b> quien decide es una persona con cargo, no «el sistema».',
        '<b>Actividad 7:</b> son las seis respuestas cortas del plan. Debajo de la tabla van dos líneas sobre el efecto de los controles: qué errores detendrían y si valen el tiempo que piden.',
    ]),
    ('Hack 5', '1:30', [
        '<b>Hack:</b> una segunda IA revisa a la primera con una rúbrica. Detecta los errores evidentes y ahorra tiempo a quien revisa.',
        '<b>En pantalla:</b> «Error evidente» (una fecha cambiada): la auditoría lo detiene. «Error sutil» (un tono inadecuado): pasa la auditoría y lo detecta la persona, porque la IA no conoce el contexto. La persona no se reemplaza.',
        '<b>Pregunta opcional al chat:</b> «¿Qué error de su trabajo solo notaría una persona?»',
        '<b>Pestaña «Checkpoint y bitácora»:</b> cómo cambiar un flujo sin romperlo (copia que funciona, un cambio a la vez, prueba con datos inventados, registro) y la bitácora de versiones. La v1.3 falló la prueba y se volvió a la v1.2: eso es un checkpoint. Trazabilidad: cada envío registra qué versión lo hizo y quién aprobó.',
    ]),

    # ---------------------------------------------------------------- Salas 2, plenaria y cierre
    ('Misión: entregas del módulo 5', '1:30', [
        '<b>Contenido:</b> tres actividades encadenadas: la matriz, el flujo y su supervisión. La tarea de la matriz es la del flujo, y ese flujo es el que se controla en la actividad 7.',
        TARJETAS + ' (unos 45 segundos).',
        '<b>Alternativa:</b> quien no logre armar el flujo hace la actividad 7 con el flujo de Rosa.',
    ]),
    ('Abre tus plantillas: módulo 5', '1:30', [
        '<b>Acción:</b> mostrar una plantilla y pegar el enlace en el chat (unos 45 segundos). Es el mismo enlace del módulo 4.',
        PLANTILLA,
        '<b>Módulo 5:</b> la plantilla arma el documento completo de cada entrega. Las capturas del flujo se pegan en el Word descargado.',
    ]),
    ('A trabajar: módulo 5', '60 minutos', [
        '<b>Acción:</b> abrir las salas e iniciar la cuenta de 60 minutos (clic o tecla T). Recorrer las salas.',
        '<b>Ritmo:</b> aviso por difusión cada 20 minutos para pasar a la actividad siguiente.',
        '<b>Pendientes:</b> lo que no se termine se completa y se sube durante la semana.',
    ]),
    ('Plenaria: módulo 5', '6:00', [
        '<b>Dinámica:</b> dos o tres voluntarios comparten pantalla, unos 5 minutos en total.',
        '<b>Preguntas:</b> «¿Qué tarea quedó en “Empieza aquí”?» y «¿Dónde pusieron a una persona a revisar?»',
        '<b>Cierre de cada intervención:</b> se resume lo dicho y se relaciona con la rúbrica.',
    ]),
    ('Lo que nos llevamos', '3:00', [
        '<b>Tres ideas:</b> 1) Gratuito no es libre: se lee la licencia. 2) Una campaña, cuatro piezas, sin sesgos y con consentimiento. 3) Se automatiza lo que se repite y se deja a una persona donde algo sale hacia otros.',
        '<b>Encargo:</b> subir las siete entregas y traer pensada una tarea del cargo que se mejoraría con IA; con ella parte el proyecto final. El encargo no va al chat: cada persona lo anota.',
        '<b>Por indicar:</b> la fecha límite de las entregas (se confirma con la coordinación).',
        '<b>Relación con el taller 4:</b> el diagnóstico del proyecto del módulo 6 sale de la matriz y del flujo de esta sesión.',
    ]),
    ('¡Muchas gracias!', '2:30', [
        '<b>Cierre:</b> síntesis (en la sesión se crearon piezas y se automatizó una tarea; el paso siguiente es aplicarlo en el trabajo), agradecimiento a participantes y equipo, y recordatorio de subir las siete actividades al aula.',
        '<b>Dinámica:</b> emoji de despedida en el chat. Pausa de 15 segundos; lectura de algunos.',
        '<b>Por indicar:</b> la fecha del taller 4.',
        '<b>En pantalla:</b> cierre de la historia de EMPO (llegó con café, criticó, automatizó y termina enchufado). Su lectura es opcional.',
    ]),
    ('Referencias (1 de 3)', '0:30 para las tres', [
        '<b>Contenido:</b> fuentes citadas en las láminas. Son las mismas de las prácticas del aula.',
    ]),
    ('Referencias (2 de 3)', '', [
        '<b>Contenido:</b> fuentes citadas en las láminas. Son las mismas de las prácticas del aula.',
    ]),
    ('Referencias (3 de 3)', '', [
        '<b>Contenido:</b> fuentes citadas en las láminas. Son las mismas de las prácticas del aula.',
    ]),
]


def _aside(tiempo, parrafos):
    ps = ([f'<b>Tiempo:</b> {tiempo}.'] if tiempo else []) + list(parrafos)
    return '<aside class="notas">' + ''.join(f'<p>{p}</p>' for p in ps) + '</aside>'


def aplicar(laminas):
    """Cambia la nota de cada lámina por la de NOTAS, en orden. Devuelve la lista de láminas."""
    cuenta = [0]
    avisos = []

    def una(m):
        i = cuenta[0]
        cuenta[0] += 1
        sec = m.group(0)
        if i >= len(NOTAS):
            avisos.append(f'lámina {i + 1}: no tiene nota en notas_relator.py')
            return sec
        clave, tiempo, parrafos = NOTAS[i]
        t = re.search(r'data-titulo="([^"]*)"', sec)
        titulo = html.unescape(t.group(1)) if t else ''
        if clave not in titulo:
            avisos.append(f'lámina {i + 1}: se esperaba «{clave}» y es «{titulo}»')
            return sec
        nueva = _aside(tiempo, parrafos)
        if '<aside class="notas">' in sec:
            return re.sub(r'<aside class="notas">.*?</aside>', lambda _: nueva, sec, count=1, flags=re.S)
        return sec[:sec.rindex('</section>')] + '  ' + nueva + '\n</section>'

    salida = [re.sub(r'<section class="slide.*?</section>', una, s, flags=re.S) for s in laminas]
    if cuenta[0] != len(NOTAS):
        avisos.append(f'hay {cuenta[0]} láminas y {len(NOTAS)} notas')
    print(f'notas del relator: {cuenta[0] - len([a for a in avisos if a.startswith("lámina")])} de {cuenta[0]} aplicadas')
    for a in avisos:
        print('  AVISO notas:', a)
    return salida
