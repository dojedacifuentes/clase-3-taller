# Taller 3 · Crear contenido y automatizar con IA (módulos 4 y 5)

Curso «IA generativa para entornos laborales» (Empoderatech). Lunes 14-12-2026, de 18:00 a 22:00. Tiene 40 láminas y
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

## Láminas reservadas (vacías a propósito)

- 4 · Actividad de interacción
- 13 · Hack 1 (M4 · Tema 2)
- 18 · Hack 2 (M4 · Tema 4)
- 28 · Hack 3 (M5 · Tema 2)
- 32 · Hack 4 (M5 · Tema 3)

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
- No hay plantillas en blanco (.docx). Lo que se escribe se guarda en el navegador con la clave `plantillas-taller3-`.

## Pendiente

- Llenar la actividad de interacción y los 4 hacks.
- Las imágenes de las portadillas son provisorias: usan los banners del aula de los módulos 4 y 5. Ver `IMAGENES.md`.
- Cuando exista el dominio de Vercel: en `armar.py`, cambiar `PLANTILLAS_TXT` y agregar el código QR en
  «Abre tus plantillas».
- Repositorio en GitHub y Vercel: no está creado.
