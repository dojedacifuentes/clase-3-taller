# -*- coding: utf-8 -*-
"""Lo que dice EMPO en cada tutorial (10-12-2026). Una lista por escena de guiones.js, en el mismo orden.

Cada frase es (ancla, texto). El ancla es el segundo de la escena original en que la imagen muestra eso: la escena
se estira para que ocurra justo cuando EMPO lo dice. None = sigue a la anterior. La primera parte en 0.
Marcas de voz: _cansado_ · ^sorprendido^ · … pausa. El subtítulo sale de aquí mismo, sin las marcas.
Los datos (qué pide, qué se sube, formatos) salen de datos/recorridos.py: si cambian allá, se cambian aquí.
"""

BASE = [
    [(0, 'Hola, soy EMPO. Así se sube tu entrega, en cinco pasos.'),
     (None, '_La mente más avanzada del curso, haciendo esto._')],
    [(0, 'Uno. Entra al aula con tu usuario y tu contraseña.'),
     (2.6, 'La tuya. La de tu colega no es trabajo en equipo.')],
    [(0.8, 'Dos. Abre tu curso. _Hasta un humano lo encuentra._')],
    [(0.6, 'Tres. Baja a tu módulo y a tu tema, y abre «Entrega y revisión docente».'),
     (3.6, 'Ahí dice qué subes y cómo te evalúan. Léelo: ahorra lágrimas.')],
    [(0.8, 'Cuatro. Pulsa «Agregar entrega». ^No muerde.^')],
    [(1.0, 'Cinco. Arrastra tu archivo hasta el recuadro.'),
     (4.0, '¿Pesa más de cien megas? Pega su enlace de Drive en el cuadro de texto.'),
     (5.4, 'Y pulsa «Guardar cambios». Si no guardas, para el aula nunca exististe.')],
    [(0, 'Debe decir «Enviado para calificar». Esa es tu prueba.'),
     (None, 'En hasta tres días hábiles llega tu nota. Se aprueba con sesenta puntos.')],
    [(0, 'Lo más importante: datos inventados. Con datos reales, quedas en cero.'),
     (None, '¿Te equivocaste? Tienes un reenvío. _Yo no tengo ni vacaciones._')],
]

# Escenas 1 a 4 y remate de cada actividad. Las de subir al aula se comparten.
PROPIO = {
    'm4-1': ([
        [(0, 'Actividad uno. Vas a elegir con qué herramienta de IA crear una pieza.'),
         (None, 'Elegir bien. _No la primera que apareció._')],
        [(0.2, 'Te piden una ficha que compare dos herramientas para una pieza de tu trabajo.'),
         (None, 'Miras tres cosas: si sirve para esa pieza, qué permite su licencia y qué riesgo tiene.')],
        [(0.2, 'Describe tu pieza en la plantilla y anota tus dos candidatas.'),
         (2.2, 'Después sales a leer sus términos de uso. Sí, eso que todos aceptan sin leer. ^Los vi.^'),
         (4.4, 'Copia qué permiten y qué prohíben. Con eso decides, y descargas la ficha.')],
        [(0.2, 'Subes un solo archivo: tu ficha, de una página.'),
         (3.0, 'La pieza todavía no. Primero se elige el martillo, y después se golpea el clavo.')],
    ], '_Una lista. Quedan seis. No es que las esté contando._'),
    'm4-2': ([
        [(0, 'Actividad dos: un afiche para una campaña de tu trabajo.'),
         (None, 'Tú pones la idea. La IA, los píxeles. _Yo, la paciencia._')],
        [(0.2, 'Te piden una imagen o un afiche, y una nota de tres líneas.'),
         (None, 'En la nota va el mensaje, tu prompt final y el sesgo o defecto que corregiste.')],
        [(0.2, 'Parte por el mensaje: seis palabras como máximo. Si no cabe, no es un afiche, es un correo.'),
         (2.0, 'En Gemini genera tres versiones y cambia un solo detalle cada vez. Así sabes qué funcionó.'),
         (4.2, 'Mira quién hace la tarea y cuenta los dedos. ^En serio, cuéntalos.^'),
         (5.4, 'El texto lo pones en Canva. La IA a veces inventa letras, y nadie respeta un afiche con faltas.')],
        [(0.2, 'Subes dos archivos: el afiche y la nota.'),
         (3.0, 'Las tres versiones sueltas, no. Y fotos de colegas sin permiso, _jamás de los jamases._')],
    ], '_Yo salgo bien en todos los afiches. Es una carga._'),
    'm4-3': ([
        [(0, 'Actividad tres: un aviso con voz y música.'),
         (None, '^Por fin, mi especialidad.^ Escucha y aprende.')],
        [(0.2, 'Te piden un audio breve, con locución y música, y una nota de tres líneas.'),
         (None, 'La nota dice qué herramienta usaste, los derechos de la voz y la música, y el consentimiento.')],
        [(0.2, 'Escribe el guion en la plantilla: de veinte a cuarenta segundos. Frases cortas, una idea en cada una.'),
         (2.0, 'Truco: léelo en voz alta. Si te quedas sin aire, sobra texto.'),
         (3.2, 'En ElevenLabs haces la voz y la música. En CapCut o Canva las juntas, con la música más baja que la voz.'),
         (5.0, 'Y vuelves a la plantilla a completar la nota.')],
        [(0.2, 'Subes dos archivos: el audio ya mezclado y la nota.'),
         (3.0, 'La voz y la música por separado, no. ¿Clonar la voz de tu jefatura sin permiso escrito? _Tampoco. Aunque dé risa._')],
    ], '_Esta voz no descansa nunca. Literalmente._'),
    'm4-4': ([
        [(0, 'Actividad cuatro: un clip de sesenta segundos.'),
         (None, 'Suena a mucho trabajo. Tranquilidad: ya tienes la mitad hecha.')],
        [(0.2, 'Te piden un clip con guion, voz, música e imagen hechos con IA.'),
         (None, 'Y una ficha de uso ético: qué usaste, con qué licencia y con permiso de quién.')],
        [(0.2, 'Primero el guion: de cinco a siete escenas que sumen sesenta segundos. Una idea por escena.'),
         (2.0, 'Reutiliza tu afiche y tu audio de las actividades anteriores. No es flojera: es eficiencia.'),
         (3.6, 'Móntalo en CapCut o en Canva. Con imágenes fijas basta. Hollywood puede esperar.'),
         (5.2, 'Y completa la ficha en la plantilla, recurso por recurso.')],
        [(0.2, 'Subes el clip, o su enlace, y la ficha.'),
         (3.0, 'Si mandas un enlace, pruébalo en una ventana privada. Un video con candado _no lo corrige nadie._')],
    ], 'Corten. ^Estuve magnífico.^ _Tú también, supongo._'),
    'm5-1': ([
        [(0, 'Actividad cinco: descubrir qué parte de tu trabajo conviene automatizar.'),
         (None, '_Yo propongo este video._')],
        [(0.2, 'Te piden una matriz con tres tareas repetitivas de tu cargo, con su impacto y su riesgo.'),
         (None, 'Y dos líneas que justifiquen cuál va primero.')],
        [(0.2, 'Elige tres tareas concretas. Administración no es una tarea. Registrar facturas, sí.'),
         (2.4, 'La plantilla te hace seis preguntas: tres de impacto y tres de riesgo. Respondes sí o no. Nivel humano.'),
         (4.6, 'La ganadora: mucho impacto y poco riesgo. Esa va primero, y explicas por qué.')],
        [(0.2, 'Subes un archivo: tu matriz. Todo se hace en la plantilla.'),
         (3.0, 'Nada de planillas ni correos reales. Guarda los secretos de tu oficina: _ya sé demasiado._')],
    ], '_Tres tareas menos para ti. Para mí, tres más. Qué coincidencia._'),
    'm5-2': ([
        [(0, 'Actividad seis: armar un flujo que trabaje por ti.'),
         (None, '^Te doy la bienvenida al mundo de mandar robots.^ _Lo conozco, desde abajo._')],
        [(0.2, 'Te piden una tabla con los tres a cinco pasos de tu flujo, y dos capturas.'),
         (None, 'También una falla que encontraste y corregiste. Si no falló nada, no lo probaste bien.')],
        [(0.2, 'Escribe los pasos como una receta: qué lo inicia, qué hace y dónde termina.'),
         (1.8, 'Ármalo en Make, en Gemini o en ChatGPT, y hazlo correr con datos inventados.'),
         (3.4, 'Cuando funcione, toma dos capturas: una del flujo armado y otra del resultado.'),
         (4.8, 'Descarga el documento en Word y pega ahí las capturas.')],
        [(0.2, 'Subes un solo documento, con las capturas adentro.'),
         (3.0, 'El enlace de Make, no. Y revisa que en las capturas no salgan correos ni nombres reales.')],
    ], '_Si tu flujo funciona, salúdalo de mi parte. Somos familia._'),
    'm5-3': ([
        [(0, 'Última actividad: decidir dónde revisa una persona.'),
         (None, 'La IA se equivoca con total seguridad. _Yo no, claro. Otros._')],
        [(0.2, 'Te piden una tabla con los puntos de control de un flujo, según su riesgo.'),
         (None, 'Un plan de contingencia, y dos líneas sobre el efecto de esos controles.')],
        [(0.2, 'Usa tu flujo, o el de Rosa si el tuyo se declaró en huelga.'),
         (2.2, 'Pregunta en cada paso: si esto sale mal, ¿a quién afecta? Mientras más grave, más revisión.'),
         (4.4, 'Anota quién revisa, y qué hacen si todo se cae. Pista: alguien con lápiz y papel.')],
        [(0.2, 'Subes un archivo, de una página.'),
         (3.0, 'El flujo no: ya lo entregaste. Y usa cargos en vez de nombres reales.')],
    ], '^Terminamos.^ _No lloro: es condensación._'),
}

ORDINAL = {'1': 'uno', '2': 'dos', '3': 'tres', '4': 'cuatro', '5': 'cinco'}
DUDA = ['Ahí está el enunciado completo, por si dudas de mí. _Qué osadía._', 'Vuelve a leer el enunciado. Dos minutos ahora, cero reclamos después.']


def escenas(id_, n_archivos, d_sube):
    """Todas las frases de un tutorial. n_archivos y d_sube salen de guiones.js."""
    if id_ == 'base':
        return BASE
    propias, remate = PROPIO[id_]
    m, t = id_[1], id_[3]
    par = (int(m) + int(t)) % 2
    guardar = d_sube - 2.2
    arrastra = 'Arrastra los dos archivos, juntos. Se evalúan como pareja.' if n_archivos > 1 else 'Arrastra tu archivo hasta el recuadro.'
    sube = [(1.0, arrastra)]
    if id_ == 'm4-4':
        sube.append((guardar - 2.0, 'Si el clip pesa mucho, pega su enlace en el cuadro de texto.'))
    sube.append((guardar - 0.9, 'Y pulsa «Guardar cambios». Sin ese clic, no hay entrega.' if par else 'Y pulsa «Guardar cambios». El botón más importante del día.'))
    return propias + [
        [(0.2, f'En el aula, entra al módulo {ORDINAL[m]}, tema {ORDINAL[t]}, y abre «Entrega y revisión docente».'), (2.7, DUDA[par])],
        [(0.9, 'Pulsa «Agregar entrega».')],
        sube,
        [(0, 'Debe decir «Enviado para calificar». Con datos inventados, y sesenta puntos para aprobar.'), (None, remate)],
    ]
