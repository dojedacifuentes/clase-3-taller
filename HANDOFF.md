# Handoff · Taller 3 (10-12-2026)

Clase: lunes 14-12-2026, 18:00 a 22:00. 52 láminas. Publicada en https://clase-3-taller.vercel.app; Vercel despliega solo
con cada push a `main`.

## Para retomar

1. `git pull`, y lee `README.md`. `index.html` no se edita a mano: se rehace con `python datos/armar.py`.
2. Vista local: configuración `clase-3`, puerto 3117. Tras cambiar JS o CSS, recarga con `?v=N#lámina`.
3. Antes de publicar: `revisar.py . --borrador` (skill `presentacion-web-clase`). Las capturas de `exportar.py` ocultan a EMPO y
   las animaciones: para verlas hay que capturar la página en vivo, sin `?export`.

## Hecho

- Videos de EMPO: lámina 3 y arriba de cada plantilla, con chat de árbol de decisiones. Cargan al abrirlos, así que no hacen
  lenta la presentación y no hace falta YouTube.
- Portadillas 3D con partículas; noticias nuevas; Hack 1 con tres identidades; letra mínima de 15 px.
- Demostraciones animadas distintas para imagen (ruido → EMPO), voz y video; diagrama de flujo en «Así te clona».
- EMPO con su tono nuevo: chat, cuatro escenas (láminas 3, 18, 38 y 49) y diálogos que rotan (16, 20 y 24).

## Falta (pedido y no hecho), en orden

1. **Hack de EVA**, después del Hack 3 (los rótulos pasan a «de 5»: están en `datos/hacks.py` y `datos/armar.py`). Idea: no lineal;
   Claude Code y el repositorio al centro, y seis estaciones alrededor: marca y logotipo · skills con las directrices y la voz ·
   guion · Flow/Veo para personaje y tomas · HeyGen para voz y labios · montaje (Whisper + ffmpeg). Al lado, un teléfono con
   el video «¿Soy alguien o algo?». Termina en una persona que aprueba y publica.
   - Ya están `img/eva-cara.webp`, `img/eva-simbolo.svg` e `img/eva-nombre.svg`.
   - Los clips y el video final están en el PC 1, en la carpeta del proyecto EVA: `EVA_CAPSULAS_v1/03-alguien-o-algo/reel/`
     (`LEEME.md` explica cómo se armó). Usar una versión liviana, con `preload="none"`.
   - Enlace: instagram.com/eva.proyecto01 (dado por el relator, sin comprobar). El video no apareció en una búsqueda en
     YouTube: falta el enlace. No se encontró un repositorio «eva.studio»; existe «EVA Social Studio» dentro de `eva.proyecto01`.
2. **Tips con ejemplos** (imagen, voz y video): pedido débil → pedido bueno, con sus partes marcadas y el resultado al lado.
   Una idea por pestaña; el relator hace la demostración en vivo.
3. **Más interrupciones y diálogos de EMPO** en otras láminas. Idea: que se asome unos segundos y se vaya, para no tapar contenido.
4. **Menos información compitiendo:** las láminas 3, 8, 10, 13, 18, 22, 25, 27, 34 y 44 pasan de 115 palabras.
5. Los esquemas de las láminas 12, 33, 36 y 40 siguen con el diseño anterior.
6. La lámina 6 (actividad de interacción) sigue vacía a pedido. El demo de avatar con labios sincronizados no tiene video.
7. Los videos de EMPO se grabaron antes del tono nuevo: su voz y sus textos siguen neutros.

## Reglas del relator

Español; datos inventados; sin logos de herramientas; nada que se toque en la esquina inferior derecha; letras claras sobre el
fondo; las ideas a un lado y lo interactivo al otro; creativo pero profesional, ni repetitivo ni estático; sin personajes con
derechos de autor (se pidió Mario Bros y se usó a EMPO); preguntar antes de gastar muchos créditos.
