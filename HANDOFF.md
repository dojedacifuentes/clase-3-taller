# Correcciones del 14-12 (mañana) para la sesión que está trabajando en la clase 3

Las pidió el relator en otro chat. **Ese chat ya no toca este repo**: quien lea esto las revisa, las integra con lo suyo y
publica (commit y push a `main`) cuando el relator dé el sí. Nada de esto tiene commit.

**Ojo:** las correcciones **ya están escritas en la carpeta de trabajo**, mezcladas con los cambios sin commit de esta
sesión (`datos/fvlam.py`, `datos/notas_relator.py`, `img/fv/ven-formulario.webp`, `plantillas/recorridos.js`). No hay que
rehacerlas: basta no pisarlas. Si se edita alguno de los archivos de abajo, releerlo antes y rearmar con
`python datos/armar.py` (debe decir «64 láminas» y «notas del relator: 64 de 64 aplicadas»).

Los números de lámina son los del contador de la presentación (la de espera cuenta como 1).

## 1. Lámina 31 antigua, «Tip: pedir un video»: borrada

- `datos/armar.py`: se quitó `TP.video(B, notas, fuente)` de la lista de láminas del tema 4 del módulo 4. La función
  sigue en `datos/tips.py`, sin uso.
- `datos/notas_relator.py`: se quitó su entrada. La demostración en Flow pasó a la nota del Hack 2 (pestaña «Clip de
  producto»), que sube de 2:15 a 3:30; la nota de la portadilla del tema ya no nombra el tip.
- La presentación queda en **64 láminas**; todo lo que venía después baja un número.

## 2. Lámina 32 antigua (ahora 31), Hack 2, pestaña «Que salga consistente»: EMPO en vez de la trabajadora

Pedido: «cambia primera y última frame por video de EMPO, más gracioso».

- `datos/hacks.py`, `CONSISTENTE()`: primer cuadro = EMPO apagado («apagado y en paz»); al centro, el clip en bucle y sin
  sonido («la IA inventa solo el medio»); último cuadro = EMPO saludando («saludando, a su pesar»); debajo, EMPO crítico:
  «Me despertaron solo para mostrarles dos cuadros. De nada, *homo sapiens*.»
- Archivos nuevos (hay que agregarlos al commit): `video/empo-cuadros.mp4`, `img/empo-cuadro-1.jpg`,
  `img/empo-cuadro-2.jpg`. Salen del brand reveal aprobado (versión limpia, 6,35 a 9,35 s); no se gastaron créditos.
- `css/v7.css`: bloque nuevo al final, «Hack 2 · Que salga consistente» (`.v7-cons-d`, `.v7-cons-clip`, `.v7-cons-empo`).

## 3. Lámina 40 antigua (ahora 39), «Flujo, automatización e IA»: rehecha con agente y botones

Pedido: el juego «¿Qué es?» y la banda de la llave «están de más»; falta «agente»; mostrar cómo se relacionan, con
botones que al tocarlos muestren la información.

- `datos/v7.py`, `conceptos()`: reescrita. Título nuevo, «Flujo, automatización, IA y agente» (también en `data-titulo`).
  Una cadena de siete botones (cuatro conceptos y tres flechas: «se automatiza», «llama a la IA», «decide y actúa») y una
  ficha debajo que cambia con el botón. Conceptos: qué es, la clave, quién decide el paso siguiente y el ejemplo de Rosa.
  Flechas: cómo se relacionan, ojo y el ejemplo de Rosa. Ya no existen `.v7-quiz` ni `.v7-q` en esta lámina.
- `js/v7.js`: manejador de clic para `.v7-rel-b` y `.v7-rel-u` (junto al de `.v7-q`).
- `css/v7.css`: bloque nuevo al final, «Flujo, automatización, IA y agente» (`.v7-rel*`, `.v7-agente`).
- `datos/notas_relator.py`: entrada renombrada a «Flujo, automatización, IA y agente», con recorrido sugerido y una
  pregunta al chat en lugar del juego.

## Comprobado y por hacer

- Comprobado en la vista local (1280×720): las láminas 31 y 39 no se desbordan, el clip corre, los siete botones abren su
  ficha y no hay errores en la consola. No se pasó `revisar.py` ni se probó la exportación a PPTX y PDF.
- Por hacer, sin tocar todavía:
  - Los tres guiones (`docs/guion-clase.md`, `guion-breve.md`, `guion-leido.md` y sus Google Docs) siguen con la lámina 31
    antigua y con un número de más desde ahí; en la 40 antigua describen el juego.
  - `docs/laminas-flujos/revisar-v7.cjs` busca el título «Flujo, automatización e IA» y hace clic en `.v7-q`.
  - `README.md` (línea 128) aún nombra el tip de video.

---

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

# Ventanilla de EMPO con dashboard (14-12, ~09:00)

- El formulario tiene cuatro preguntas. La tarea programada `demo-ventanilla-de-empo` (18:40) responde buscando en el
  contenido del curso (`curso-ia-generativa-laboral/contenido/`), con sección y frase literal, y una segunda IA audita.
- El resultado va a `Desktop\NATY,PROYECTO01\consultas-empo\` (repo `dojedacifuentes/consultas-empo`, subido; sin sitio en
  Vercel todavía). La tarea escribe `datos.json` y corre `validar.py`; una persona revisa y publica con `python publicar.py`.
- La tarea ya no hace la lámina de EMPO ni el Google Doc; deja el borrador de correo.
- Instrucción vigente: `docs/muestras/ventanilla/prompt-clase.txt`. Ensayo e informe: `prueba-informe-v3.md` (misma carpeta).
  La instrucción se corrigió después del ensayo y esa versión no se volvió a ensayar.
- Cambiaron en local y no tienen commit: `docs/laminas-flujos/laminas.html` (lámina del flujo), `datos/notas_relator.py`,
  `img/fv/ven-dashboard.webp`, `index.html`. Los tres guiones (.md, .html y Google Docs) ya dicen «contenido del curso».
