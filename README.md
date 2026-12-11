# Taller 3 · Crear contenido y automatizar con IA (módulos 4 y 5)

Curso «IA generativa para entornos laborales» (Empoderatech). Lunes 14-12-2026, de 18:00 a 22:00. Tiene 54 láminas y
7 entregas. Está hecho con la skill `presentacion-web-clase`, sobre el motor y el diseño de la clase 2.

## Cómo se arma

```
python datos/armar.py        # rehace index.html (y los íconos)
```

- No edites `index.html` a mano: todo sale de `datos/armar.py`.
- Las láminas que son iguales a las de la clase 2 (bienvenida, portada, equipo, ¿dónde estamos?, receso y gracias)
  se toman de `datos/base-clase2.html` y se les cambia el texto.
- Las 7 actividades están en la lista `ACT` de `armar.py`, con su texto del aula, la rúbrica y los tips. Esa lista
  arma las láminas «Misión» y sus ventanas.
- Para verla en local: en `.claude/launch.json` está la configuración `clase-3` (puerto 3117).

## Qué trae la segunda versión (09-12)

- **Portadillas animadas** para cada tema: imagen de Flow con acercamiento lento y un efecto propio dibujado en canvas
  (red, partículas, onda, cabezal, grilla, paquetes y escáner). Se arman en `datos/t3.py` (`seccion_t3`).
- **«Por dentro»**: después de cada portadilla hay una lámina que explica cómo funciona la tecnología, en 4 pasos
  que se tocan: tokens, difusión, síntesis de voz, video por cuadros, reglas frente a IA, datos con nombre (JSON) y
  por qué la IA se equivoca. Están en el diccionario `TEC` de `datos/t3.py`, con sus fuentes en APA.
- **Simulador del flujo de Rosa** (lámina 35): el flujo corre con un paquete animado; el botón «con falla» muestra
  cómo el filtro lo detiene.
- **Sin logos de herramientas.**
- **EMPO**, la mascota, aparece de forma discreta en las láminas «Por dentro», en «Abre tus plantillas», en el receso
  y en los videos.
- **Minitutorial en video** (`video/`): uno base (cómo subir una entrega) y uno por actividad, de 75 a 95 s,
  con el enunciado del aula, el recorrido, lo que se sube y lo que no, dónde está en el aula y la subida de sus archivos.
  EMPO los narra con su voz (skill `empo-voz`), con subtítulos incrustados. Están hechos con capturas reales del aula en vista de estudiante, sin datos
  personales. Se rehacen con la vista previa en el puerto 3117: `python tutorial/voz.py m4-2 --revisar` graba la voz
  y calcula los tiempos (`tiempos.js`), y `python tutorial/render.py m4-2` arma el MP4. Lo que dice EMPO está en
  `tutorial/guion_voz.py`; las escenas, en `tutorial/guiones.js`; la imagen, los subtítulos y qué paso se ilumina
  mientras habla, en `tutorial/montaje.html`.
- **La voz de EMPO es solo para los tutoriales.** En las láminas habla con burbujas de texto, sin audio.

## Tercera versión (09-12, noche): más explícito y gráfico

- **Una sola fuente para cada entrega:** `datos/recorridos.py`. Tiene el enunciado del aula, el recorrido (qué se
  hace en la plantilla, qué en otra herramienta y qué en el aula), lo que se sube y lo que no, y las herramientas con su
  minitutorial (pasos con los nombres de los botones). Escribe `plantillas/recorridos.js`. Lo usan las ventanas de las
  misiones, el paso «Lo que pide» y el último paso de cada plantilla, las tarjetas y la sección «Herramientas» del índice,
  y los videos. Los estilos están en `css/recorrido.css`.
- **Minitutoriales de herramientas:** Gemini, Canva, ElevenLabs (voz y música), CapCut, NotebookLM (de minuta a video),
  Make y Hojas de cálculo. Están en las plantillas, en las misiones y en las láminas de flujo de trabajo («Del prompt al
  afiche», «Escribe para el oído», «Un clip de 60 segundos» y el simulador del flujo). Son guías paso a paso, no capturas.
- **Portadillas vivas:** la imagen entra desde el negro, el objeto flota nítido delante del fondo desenfocado, con halo,
  barrido de luz y paralaje con el mouse.
- **Lámina 3 · Noticias de la semana:** vacía, solo con el título.
- Videos a 30 cuadros, con transiciones suaves; las animaciones de las tarjetas siguen el tiempo del video.

## Quinta versión (10-12): esquemas animados y noticias

- **Láminas «Por dentro»** (11, 15, 19, 23, 32, 35 y 39): cada una tiene un esquema animado que muestra el mecanismo
  con un ejemplo concreto (tokens y mapa de significados, difusión, texto a voz, cuadros y montaje, reglas frente a IA,
  el paquete JSON que viaja entre pasos, por qué la IA se equivoca). El esquema avanza solo por los cuatro pasos cada
  4,2 s; un clic en un paso lo fija 15 s. Junto al esquema queda una línea por paso; el detalle pasa a «Profundiza».
  Código: `datos/esquemas.py`, `css/esquemas.css`, `js/esquemas.js`.
- **Noticias de la semana** (lámina 3): cuatro tarjetas con esquema animado y ventana «Leer más», sacadas de los
  correos de Google AI Studio, Google Cloud y MIT Technology Review de la semana del 03 al 09-12-2026.

## Cuarta versión (09-12, noche): hacks, estadísticas, clonación e imágenes

- **Hacks llenos** (`datos/hacks.py`, `css/hacks.css`, `js/hacks.js`), cada uno con un formato distinto:
  1. comparador deslizable del mismo prompt en Nano Banana 3 y GPT Image 2.6, con fichas de motores;
  2. tres flujos de idea a video en pestañas (clip de producto, avatar con bucle de aprobación, de minuta a video);
  3. cuatro IA en cadena (ChatGPT → Claude → Gemini audita → Claude Code + MCP → persona → programador), el repositorio
     con la skill y el panel de estados: un proceso repetible;
  4. auditoría cruzada con simulación de un error evidente y uno sutil.
- **¿Por qué aprender esto?** (lámina 6): cuatro datos con anillos que se llenan y detalle al tocar (Work Trend Index
  2024; Foro Económico Mundial 2025).
- **Así te clona una herramienta** (lámina 22): cinco pasos y una demostración animada de labios sincronizados.
- **«En tu trabajo» y «Profundiza»**: botones en cada tema que abren una ventana sobre la misma lámina con tres usos
  reales por área y un concepto en profundidad.
- Imágenes nuevas hechas para la clase (ver IMAGENES.md) e ilustraciones de fondo en láminas que se veían planas.
- Portadillas: velo oscuro bajo el título para que se lea.

## Láminas reservadas (vacías a propósito)


- 5 · Actividad de interacción

Para llenarlas, edita `interaccion()` y `hack()` en `datos/armar.py`.

## Plantillas (`plantillas/`)

Son las 7 entregas guiadas. Usan el motor de la clase 2 y le agregan un paso: **«Lo que pide la actividad»**. Ese paso
muestra para qué sirve la actividad, los pasos del aula, cómo se entrega (archivo, formato y dónde se sube), la rúbrica
con el nivel «logrado», tips y errores que bajan la nota.

- Textos y partes de cada entrega: `entregas.js` (`pide` = lo explícito de cada una).
- Ejemplos ficticios, prompts y datos de prueba: `ayudas.js`.
- Pasos de la guía, cuándo está listo cada paso y la ayuda de cada paso: `guia.js` (`RUTA`, `LISTO`, `AYUDA`).
- En el módulo 4, la plantilla arma el documento que acompaña a la pieza: la ficha, la nota o la ficha de uso ético.
  La imagen, el audio y el clip se suben junto con ese documento.
- **Qué se hace aquí y qué no** (`ALCANCE` en `entregas.js`): la matriz (M5·T1), el flujo (M5·T2, salvo las
  capturas) y la supervisión (M5·T3) se hacen completas en la plantilla. En las otras cuatro, la plantilla arma el texto
  y la pieza (afiche, audio, clip) se hace en otra herramienta. Cada tarjeta y el paso «Lo que pide» lo dicen.
- El índice tiene el minitutorial completo y el último paso de cada entrega, el tramo de esa actividad.
- No hay plantillas en blanco (.docx). Lo que se escribe se guarda en el navegador con la clave `plantillas-taller3-`.

## Pendiente

- Llenar la actividad de interacción y los 4 hacks.
- Cuando exista el dominio de Vercel: en `armar.py`, cambiar `PLANTILLAS_TXT` y agregar el código QR en
  «Abre tus plantillas».
- Repositorio: github.com/dojedacifuentes/clase-3-taller. Vercel: falta conectarlo.

## Sexta versión (10-12)

- Arriba de cada plantilla, «¿Qué hago y cómo lo subo?»: el video de EMPO de esa actividad y el de cómo subirla; abajo, el chat de EMPO
  (`plantillas/empo.js`). No hay lámina de videos en la presentación. El recorrido de la plantilla se abre solo con su botón.
- **Hack 4, «Cómo se hace un video de EVA»** (`datos/eva.py`, `css/eva.css`, `js/eva.js`): rueda de seis estaciones con Claude Code al
  centro. Muestra solo el proceso; el video terminado lo presenta el relator. Los hacks son cinco.
- Portadillas 3D con partículas (`js/exp-portadilla-t3.js`, Three.js en `js/vendor/`), al estilo de la clase 1.
- Noticias en mosaico y Hack 1 con «Tres identidades».
- «Por dentro» de imagen, voz y video: demostraciones en pixel art (`js/demos.js`). «Así te clona»: diagrama de flujo (`datos/flujos.py`, `js/flujos.js`).
- EMPO con tono de robot superior, quejumbroso y cansado: `t3.empo()` acepta una frase, una lista (diálogo que rota) y una escena.
- Letra mínima de 15 px (`js/legible.js`).
- Estado y pendientes: `HANDOFF.md`.
- **EMPO interrumpe** (`js/interrupciones.js`, `css/interrupciones.css`): nueve láminas con una aparición breve, cada una con su forma, más
  frases que rotan en «A trabajar» (cada 4 min) y en el receso (cada 2). Se van solas y salen una vez; la tecla **E** las repite. Los textos
  están en `GUION`, `LARGAS` y `FRASES`.
- **Tips para la demostración** (`datos/tips.py`, `js/tips.js`, `css/tips.css`): pedido débil → pedido bueno → resultado, en imagen,
  voz y video. El movimiento del tip de video es un boceto, no un clip generado. Correcciones del 11-12 en `css/reparos-11-12.css`.
- **Enunciado en simple** (`plantillas/enunciado.js`, `plantillas/enunciado.css`): resume lo que pide el aula. Si cambia `entregas.js`, hay que
  revisarlo. Sale una vez por pestaña; se vuelve a abrir con «Ver explicación».
