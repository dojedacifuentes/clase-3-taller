/* =====================================================================
   RENDIMIENTO 2 (14-12-2026) · avisa a css/rendimiento.css que ya puede dejar de calcular las láminas ocultas.
   Espera a que la página termine de cargar: hasta entonces todas las láminas se calculan y piden sus imágenes,
   igual que antes. Si este script no corre, la clase funciona como siempre (solo más lenta).
   ===================================================================== */
(function () {
  'use strict';
  const marcar = () => setTimeout(() => document.documentElement.classList.add('ahorro'), 1200);
  if (document.readyState === 'complete') marcar();
  else window.addEventListener('load', marcar, { once: true });
})();
