# Taller 3 · Crear contenido y automatizar con IA (módulos 4 y 5)

Curso «IA generativa para entornos laborales» (Empoderatech). Lunes 14-12-2026, de 18:00 a 22:00. Tiene 48 láminas y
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
- **Simulador del flujo de Rosa** (lámina 33): el flujo corre con un paquete animado; el botón «con falla» muestra
  cómo el filtro lo detiene.
- **Sin logos de herramientas.**
- **EMPO**, la mascota, aparece de forma discreta en las láminas «Por dentro», en «Abre tus plantillas», en el receso
  y en los videos.
- **Minitutorial en video** (`video/`): uno base de 41 s (cómo subir una entrega) y un tramo de 14 s por actividad
  (dónde está y qué archivos se suben). Están hechos con capturas reales del aula en vista de estudiante, sin datos
  personales. Se rehacen con `python tutorial/render.py` (necesita la vista previa en el puerto 3117); el montaje está
  en `tutorial/montaje.html` y los textos y movimientos, en `tutorial/guiones.js`.

## Láminas reservadas (vacías a propósito)

- 4 · Actividad de interacción
- 15 · Hack 1 (M4 · Tema 2)
- 22 · Hack 2 (M4 · Tema 4)
- 34 · Hack 3 (M5 · Tema 2)
- 39 · Hack 4 (M5 · Tema 3)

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
