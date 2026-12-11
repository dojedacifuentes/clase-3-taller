# Handoff · Taller 3 (11-12-2026)

Clase: lunes 14-12-2026, 18:00 a 22:00. 54 láminas. Publicada en https://clase-3-taller.vercel.app; Vercel despliega solo
con cada push a `main`.

## Para retomar

1. `git pull`, y lee `README.md`. `index.html` no se edita a mano: se rehace con `python datos/armar.py`.
2. Vista local: configuración `clase-3`, puerto 3117. Tras cambiar JS o CSS, recarga con `?v=N#lámina`.
2. Antes de publicar: `revisar.py . --borrador` (skill `presentacion-web-clase`). Las capturas de `exportar.py` ocultan a EMPO y
   las animaciones: para verlas hay que capturar la página en vivo, sin `?export`.

## Hecho

- Hack 4 (lámina 40): cómo se hace un video de EVA, en una rueda de seis estaciones. Solo el proceso: el video lo muestra el relator.
- Videos de EMPO arriba de cada plantilla (el de la actividad y el de cómo subirla) y chat de árbol de decisiones. No van en la presentación. Cargan al abrirlos, así que no hacen
  lenta la presentación y no hace falta YouTube.
- Portadillas 3D con partículas; noticias nuevas; Hack 1 con tres identidades; letra mínima de 15 px.
- Demostraciones animadas distintas para imagen (ruido → EMPO), voz y video; diagrama de flujo en «Así te clona».
- EMPO con su tono nuevo: chat, escenas (láminas 18, 39, 40 y 51, y las plantillas) y diálogos que rotan (15, 20, 24 y 40).
- EMPO interrumpe en las láminas 4, 8, 14, 19, 33, 36, 41, 44 y 49, en «A trabajar» y en el receso. Tecla **E** para repetir.
- Ojo: las imágenes dentro de algo oculto no llevan `loading="lazy"`, porque `exportar.py` se queda esperándolas.

- EMPO tiene voz propia («alienígena metálico», skill `empo-voz`), solo para los 8 tutoriales: narrados, sincronizados
  y con subtítulos. En las láminas va con burbuja de texto, sin voz (pedido del relator). Cómo rehacerlos: `README.md`, «Minitutorial en video».
- **Tips para la demostración** (láminas 17, 21 y 26): pedido débil → «Mejorar el pedido» → partes que se tocan y se ven en el
  resultado. «Copiar y abrir» deja el pedido listo para pegarlo en Gemini, ElevenLabs o Flow. Código: `datos/tips.py`, `js/tips.js`, `css/tips.css`.
- Las actividades se numeran del 1 al 7 en toda la presentación, igual que en las plantillas y los videos (`num()` en `armar.py`).
  Tiempo de trabajo: 66 min (módulo 4) y 60 min (módulo 5); el bloque del reloj suma además la explicación (70 y 63).
- **Enunciado en simple** (11-12, pedido de los evaluadores): cada plantilla abre con una pantalla completa (qué haces, qué entregas,
  dónde) y al cerrarla queda una franja con la tarea. Los videos se abren desde la franja. Textos en `plantillas/enunciado.js`.

## Falta (pedido y no hecho), en orden

1. **Menos información compitiendo:** las láminas 7, 9, 12, 18, 22, 25, 28, 35 y 46 pasan de 115 palabras.
2. Los esquemas de las láminas 11, 34, 37 y 42 siguen con el diseño anterior.
3. La lámina 5 (actividad de interacción) sigue vacía a pedido. El demo de avatar con labios sincronizados no tiene video.

## Reglas del relator

Español; datos inventados; sin logos de herramientas; nada que se toque en la esquina inferior derecha; letras claras sobre el
fondo; las ideas a un lado y lo interactivo al otro; creativo pero profesional, ni repetitivo ni estático; sin personajes con
derechos de autor (se pidió Mario Bros y se usó a EMPO); preguntar antes de gastar muchos créditos.
