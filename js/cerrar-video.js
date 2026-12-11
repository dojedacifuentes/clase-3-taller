/* Los minitutoriales tienen voz (10-12-2026): al cerrar su ventana, el video se detiene. */
document.addEventListener('close', function (e) {
  e.target.querySelectorAll('video').forEach(function (v) { v.pause(); });
}, true);
