"""Láminas «flujo vivo» (14-12-2026): Ventanilla de EMPO, el informe que se compila y el video de EVA, más la lámina QR
de la Ventanilla al inicio. El contenido vive en docs/laminas-flujos/laminas.html (con su vista previa); aquí se copia
a la presentación con las rutas de img/fv/, y fv.css y fv.js pasan a css/ y js/."""
import re
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FV = RAIZ / 'docs' / 'laminas-flujos'
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSeEKxJV16ZT8RqTTucXOQsAQfZNLAg3KT6VxO9UXkwWwq13zw/viewform'


def copiar():
    dest = RAIZ / 'img' / 'fv'
    dest.mkdir(exist_ok=True)
    for f in (FV / 'v').iterdir():
        if f.name.startswith(('ven-lamina-canva', 'inf-cadena')):
            continue
        shutil.copy(f, dest / f.name)
    shutil.copy(FV / 'fv.css', RAIZ / 'css' / 'fv.css')
    shutil.copy(FV / 'fv.js', RAIZ / 'js' / 'fv.js')


def laminas():
    copiar()
    t = (FV / 'laminas.html').read_text(encoding='utf-8')
    t = t.replace('src="IMG/', 'src="img/').replace('src="V/', 'src="img/fv/').replace('src="QR"', 'src="img/fv/qr-ventanilla-empo.png"')
    t = t.replace('<div class="fv-onda">ONDA</div>', '<div class="fv-onda">' + ''.join('<i style="--k:%d"></i>' % k for k in range(42)) + '</div>')
    secs = re.findall(r'<section class="slide fv.*?</section>', t, re.S)
    assert len(secs) == 3, len(secs)
    return secs  # ventanilla, informe, eva


def qr(parte, cab, notas):
    return f'''<section class="slide vqr" data-titulo="Ventanilla de EMPO: cómo vas" data-parte="{parte}">
  {cab('Apertura · Antes de empezar', '¿Cómo vas con el curso?')}
  <div class="vqr-grid crece">
    <div class="vqr-txt anim" style="--d:2">
      <ol class="vqr-pasos">
        <li><b>Escanea el código</b> o abre el enlace del chat.</li>
        <li><b>Responde cuatro preguntas:</b> cómo vas con las tareas, en qué te ayudamos, qué te ha gustado y qué mejorarías. Sin datos personales ni de tu empresa.</li>
        <li><b>EMPO las va a leer todas.</b> Con monóculo. Envía y sigue con la clase.</li>
      </ol>
      
    </div>
    <figure class="vqr-qr anim" style="--d:3"><img src="img/fv/qr-ventanilla-empo.png" alt="Código QR del formulario Ventanilla de EMPO"><figcaption>Ventanilla de EMPO</figcaption></figure>
    <div class="vqr-empo anim" style="--d:4" aria-hidden="true"><img src="img/empo-critico.webp" alt=""><p>Leeré sus respuestas sin juzgar. Bueno… juzgando un poquito.</p></div>
  </div>
  {notas('Proyecta esta lámina al comienzo y pega en el chat el enlace del formulario: ' + FORM,
         'Da dos minutos para que respondan las cuatro preguntas. Cuenta que EMPO las leerá, pero no que responderá la ayuda que pidan: eso es la sorpresa del módulo 5. La tarea programada corre a las 18:40 y las respuestas se muestran en la lámina «La Ventanilla de EMPO» (módulo 5, tema 2).',
         'Si alguien pregunta qué pasa con lo que escribe: «la ayuda que pidan la respondemos más tarde en el taller».')}
</section>'''


CSS = '''
/* Lámina QR de la Ventanilla de EMPO (apertura) */
.vqr-grid{flex:1;min-height:0;display:grid;grid-template-columns:1fr 300px 290px;gap:30px;align-items:center}
.vqr-pasos{margin:0;padding:0;list-style:none;counter-reset:p;display:flex;flex-direction:column;gap:18px}
.vqr-pasos li{counter-increment:p;position:relative;padding-left:52px;font:400 19px/1.4 var(--cuerpo);color:var(--tx-2)}
.vqr-pasos li b{color:var(--tx);font-weight:700}
.vqr-pasos li::before{content:counter(p);position:absolute;left:0;top:-2px;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;font:700 17px var(--cuerpo);color:#fff;background:rgb(var(--fu-rgb));box-shadow:0 0 18px rgba(var(--fu-rgb),.5)}
.vqr-gancho{margin:26px 0 0;font:500 15px var(--cuerpo);color:var(--rosa-tx)}
.vqr-qr{margin:0;padding:18px;border-radius:22px;background:#fff;text-align:center;box-shadow:0 0 0 6px rgba(var(--fu-rgb),.35),0 24px 60px rgba(0,0,0,.55)}
.vqr-qr img{width:100%;display:block}
.vqr-qr figcaption{font:700 15px var(--cuerpo);color:#111;margin-top:8px}
.vqr-empo{display:flex;flex-direction:column;align-items:center;gap:12px}
.vqr-empo img{width:270px;border-radius:24px;box-shadow:0 0 0 1px rgba(255,255,255,.08),0 0 40px rgba(var(--fu-rgb),.35)}
.vqr-empo p{margin:0;padding:12px 14px;border-radius:14px;background:#fff;color:#111;font:500 14px/1.35 var(--cuerpo);text-align:center}
'''
