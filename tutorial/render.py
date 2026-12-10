# -*- coding: utf-8 -*-
"""Renderiza los videos tutoriales del taller 3 cuadro a cuadro (montaje.html + guiones.js) y los pasa a MP4.

Uso (desde clase-3):  python tutorial/render.py [base m4-1 ...]      (sin argumentos: todos)
Deja video/tutorial-<guion>.mp4 y su miniatura .jpg. Necesita un servidor en http://localhost:3117 (preview «clase-3»).
"""
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
FPS = 25
FF = next(iter(sorted(Path.home().glob('AppData/Local/Programs/ffmpeg-*/bin/ffmpeg.exe'))), None) or 'ffmpeg'
GUIONES = sys.argv[1:] or ['base', 'm4-1', 'm4-2', 'm4-3', 'm4-4', 'm5-1', 'm5-2', 'm5-3']

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    pag = nav.new_page(viewport={'width': 1920, 'height': 1080})
    for g in GUIONES:
        pag.goto(f'http://localhost:3117/tutorial/montaje.html?guion={g}')
        pag.evaluate('window.precargar()')
        pag.wait_for_function("document.getElementById('empo').readyState >= 2", timeout=20000)
        dur = pag.evaluate('window.DURACION')
        salida = RAIZ / 'video' / f'tutorial-{g}.mp4'
        cmd = [str(FF), '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-',
               '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(salida)]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        n = int(dur * FPS)
        for i in range(n):
            pag.evaluate(f'window.pintar({i / FPS})')
            ff.stdin.write(pag.screenshot(type='jpeg', quality=92))
            if g == 'base' and i == int(1.8 * FPS) or g != 'base' and i == int(1.5 * FPS):
                (RAIZ / 'video' / f'tutorial-{g}.jpg').write_bytes(pag.screenshot(type='jpeg', quality=82))
        ff.stdin.close(); ff.wait()
        print(f'{salida.name}: {dur:.1f} s, {salida.stat().st_size // 1024} KB')
    nav.close()
