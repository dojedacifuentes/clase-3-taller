# Handoff · Taller 3 (10-12-2026)

Clase: lunes 14-12-2026, 18:00 a 22:00. 52 láminas. Publicada en https://clase-3-taller.vercel.app; Vercel despliega solo
con cada push a `main`.

## Para retomar

1. `git pull`, y lee `README.md`. `index.html` no se edita a mano: se rehace con `python datos/armar.py`.
2. Vista local: configuración `clase-3`, puerto 3117. Tras cambiar JS o CSS, recarga con `?v=N#lámina`.
2. Antes de publicar: `revisar.py . --borrador` (skill `presentacion-web-clase`). Las capturas de `exportar.py` ocultan a EMPO y
   las animaciones: para verlas hay que capturar la página en vivo, sin `?export`.

## Hecho

- Hack 4 (lámina 38): cómo se hace un video de EVA, en una rueda de seis estaciones. Solo el proceso: el video lo muestra el relator.
- Videos de EMPO arriba de cada plantilla (el de la actividad y el de cómo subirla) y chat de árbol de decisiones. No van en la presentación. Cargan al abrirlos, así que no hacen
  lenta la presentación y no hace falta YouTube.
- Portadillas 3D con partículas; noticias nuevas; Hack 1 con tres identidades; letra mínima de 15 px.
- Demostraciones animadas distintas para imagen (ruido → EMPO), voz y video; diagrama de flujo en «Así te clona».
- EMPO con su tono nuevo: chat, escenas (láminas 17, 37, 38 y 49, y las plantillas) y diálogos que rotan (15, 19, 23 y 38).
- EMPO interrumpe en las láminas 4, 8, 14, 18, 31, 34, 39, 42 y 47, en «A trabajar» y en el receso. Tecla **E** para repetir.
- Ojo: las imágenes dentro de algo oculto no llevan `loading="lazy"`, porque `exportar.py` se queda esperándolas.

- EMPO tiene voz propia («alienígena metálico», skill `empo-voz`), solo para los 8 tutoriales: narrados, sincronizados
  y con subtítulos. En las láminas va con burbuja de texto, sin voz (pedido del relator). Cómo rehacerlos: `README.md`, «Minitutorial en video».

## Falta (pedido y no hecho), en orden

1. **Tips con ejemplos** (imagen, voz y video): pedido débil → pedido bueno, con sus partes marcadas y el resultado al lado.
   Una idea por pestaña; el relator hace la demostración en vivo.
2. **Menos información compitiendo:** las láminas 7, 9, 12, 17, 21, 24, 26, 33 y 44 pasan de 115 palabras.
3. Los esquemas de las láminas 11, 32, 35 y 40 siguen con el diseño anterior.
4. La lámina 5 (actividad de interacción) sigue vacía a pedido. El demo de avatar con labios sincronizados no tiene video.

## Reglas del relator

Español; datos inventados; sin logos de herramientas; nada que se toque en la esquina inferior derecha; letras claras sobre el
fondo; las ideas a un lado y lo interactivo al otro; creativo pero profesional, ni repetitivo ni estático; sin personajes con
derechos de autor (se pidió Mario Bros y se usó a EMPO); preguntar antes de gastar muchos créditos.
