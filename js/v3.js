/* =====================================================================
   VERSIÓN 3 · piezas interactivas nuevas del taller 2 (datos/v3.py)
     · Pestañas (.v3-tabs): un clic en una etiqueta muestra su panel.
     · Combinador (.v3-combo): «Para» × «Por» × «Cercanía» muestra uno de los 36 mensajes, el mapa de empatía y arma el prompt.
     · Al entrar a una lámina, pestañas y combinador vuelven a su primera opción.
   ===================================================================== */
(function () {
  'use strict';

  function verTab(grupo, n) {
    grupo.querySelectorAll('[data-v3-tab]').forEach((b) => {
      const on = b.dataset.v3Tab === n;
      b.classList.toggle('on', on);
      b.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    grupo.querySelectorAll('[data-v3-panel]').forEach((p) => {
      const on = p.dataset.v3Panel === n;
      p.hidden = !on;
      if (on) { p.classList.remove('entra'); void p.offsetWidth; p.classList.add('entra'); }
    });
  }

  function actualizar(k) {
    const a = k.querySelector('[data-grupo="a"] .on');
    const f = k.querySelector('[data-grupo="f"] .on');
    const c = k.querySelector('[data-grupo="c"] .on');
    if (!a || !f) return;
    const clave = [a, f, c].filter(Boolean).map((x) => x.dataset.v3Opt).join('|');
    const ver = (t, on) => {
      const antes = !t.hidden;
      t.hidden = !on;
      if (on && !antes) { t.classList.remove('entra'); void t.offsetWidth; t.classList.add('entra'); }
    };
    k.querySelectorAll('[data-combo]').forEach((t) => ver(t, t.dataset.combo === clave));
    k.querySelectorAll('[data-emp]').forEach((t) => ver(t, t.dataset.emp === a.dataset.v3Opt));
    if (c) k.querySelectorAll('[data-cer]').forEach((t) => ver(t, t.dataset.cer === c.dataset.v3Opt));
    const pr = k.querySelector('.cmb-prompt');
    if (!pr) return;
    if (k.dataset.cmb) {
      // Tres elecciones: el prompt lleva el canal, la persona, la relación y lo que le importa (del mapa de empatía)
      let d = null;
      try { d = JSON.parse(k.dataset.cmb); } catch (e) { d = null; }
      if (d && c) {
        const quien = d.a[a.dataset.v3Opt];
        pr.textContent = `Escribe ${d.f[f.dataset.v3Opt]} para ${quien.quien}. Relación: ${d.c[c.dataset.v3Opt]}. Le importa ${quien.importa}. Hecho: […]`;
      }
      return;
    }
    const para = a.textContent.trim().toLowerCase();
    const quien = para === 'jefatura' ? 'mi jefatura' : (para === 'equipo' ? 'mi equipo' : `un ${para}`);
    pr.textContent = `Escribe ${f.dataset.extra}, para ${quien}, ${a.dataset.extra}, sobre este hecho: […]`;
  }
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-v3-tab]');
    if (b) { verTab(b.closest('.v3-tabs'), b.dataset.v3Tab); return; }
    const o = e.target.closest('[data-v3-opt]');
    if (o) {
      o.parentElement.querySelectorAll('[data-v3-opt]').forEach((x) => x.classList.toggle('on', x === o));
      actualizar(o.closest('.v3-combo'));
    }
  });

  // Las tarjetas que abren una ventana (role="button") también responden a Enter y Espacio
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    const b = e.target.closest && e.target.closest('[role="button"][data-popup]');
    if (b) { e.preventDefault(); e.stopPropagation(); b.click(); }
  }, true);

  // Al volver a una lámina, todo parte desde la primera opción
  function reiniciar(slide) {
    slide.querySelectorAll('.v3-tabs').forEach((g) => verTab(g, '0'));
    slide.querySelectorAll('.v3-combo').forEach((k) => {
      k.querySelectorAll('.cmb-g').forEach((g) => { const ini = g.querySelector('[data-ini]'); g.querySelectorAll('[data-v3-opt]').forEach((x, i) => x.classList.toggle('on', ini ? x === ini : i === 0)); });
      actualizar(k);
    });
  }

  function iniciar() {
    document.querySelectorAll('.v3-tabs [data-v3-tab]').forEach((b) => b.setAttribute('role', 'tab'));
    const obs = new MutationObserver((ms) => {
      ms.forEach((m) => {
        const s = m.target;
        if (s.classList && s.classList.contains('activa') && !(m.oldValue || '').includes('activa')) reiniciar(s);
      });
    });
    document.querySelectorAll('.escenario > .slide').forEach((s) => obs.observe(s, { attributes: true, attributeFilter: ['class'], attributeOldValue: true }));
    // Si el video del logo no puede correr, queda el logo fijo
    document.querySelectorAll('.v3-intro-logo, .v3-gr-logo').forEach((v) => {
      v.addEventListener('playing', () => v.closest('.slide').classList.add('v3-video-ok'));
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar);
  else iniciar();
})();
