# -*- coding: utf-8 -*-
"""Graba la voz de EMPO de los tutoriales y calcula los tiempos de cada escena.

Uso (desde clase-3, con el servidor en http://localhost:3117):  python tutorial/voz.py [m4-1 ...]
Lee guion_voz.py y guiones.js; deja tutorial/voz/<id>.mp3 y tutorial/tiempos.js, que usan montaje.html y render.py.
La voz la hace la skill «empo-voz» (~/.claude/skills/empo-voz). Con --revisar avisa qué frases no se entienden.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path.home() / '.claude/skills/empo-voz/scripts'))
import voz_empo as V  # noqa: E402
import guion_voz as T  # noqa: E402

AQUI = Path(__file__).resolve().parent
ANTES, ENTRE, DESPUES, MAXIMA = 0.45, 0.24, 0.6, 1.5  # segundos; MAXIMA: cuánto se puede acelerar la imagen


def trozos(texto):
    """Subtítulos de hasta unas 80 letras, cortados en un punto o una coma."""
    texto = V.limpio(texto)
    if len(texto) <= 84:
        return [texto]
    cortes = [m.end() for m in re.finditer(r'[.:?!]\s', texto)] or [m.end() for m in re.finditer(r',\s', texto)]
    if not cortes:
        return [texto]
    c = min(cortes, key=lambda x: abs(x - len(texto) / 2))
    return trozos(texto[:c].strip()) + trozos(texto[c:].strip())


def main():
    sys.stdout.reconfigure(encoding='utf8')
    revisar = '--revisar' in sys.argv
    ids = [a for a in sys.argv[1:] if a[0] != '-'] or ['base', *T.PROPIO]
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pag = nav.new_page()
        pag.goto('http://localhost:3117/tutorial/montaje.html?guion=base')
        orig = pag.evaluate('''Object.fromEntries(Object.entries(window.GUIONES).map(([k, g]) =>
            [k, g.escenas.map(e => ({d: e.d0 || e.d, n: (e.arrastres || []).length}))]))''')
        nav.close()
    js = AQUI / 'tiempos.js'
    tiempos = json.loads(js.read_text(encoding='utf8').split('=', 1)[1].rstrip(';\n')) if js.exists() else {}
    (AQUI / 'voz').mkdir(exist_ok=True)
    for id_ in ids:
        esc = orig[id_]
        guion = T.escenas(id_, max(e['n'] for e in esc), esc[6]['d'])
        assert len(guion) == len(esc), id_
        ondas = V.decir({f'{i}-{k}': f[1] for i, e in enumerate(guion) for k, f in enumerate(e)})
        pista, salida, t0 = [], [], 0.0
        for i, (e, frases) in enumerate(zip(esc, guion)):
            t, mapa, subs = ANTES, [[0, 0]], []
            for k, (ancla, texto) in enumerate(frases):
                y = ondas[f'{i}-{k}']
                if ancla:
                    t = max(t, mapa[-1][0] + (ancla - mapa[-1][1]) / MAXIMA)
                    mapa.append([round(t, 3), ancla])
                dur = len(y) / V.SR
                partes, ini = trozos(texto), t
                for p in partes:
                    fin = ini + dur * len(p) / sum(map(len, partes))
                    subs.append([round(ini, 2), round(fin, 2), p])
                    ini = fin
                pista.append((t0 + t, y))
                if revisar:
                    oido = V.transcribir(y)
                    r = V.parecido(texto, oido)
                    if r < 0.8:
                        print(f'  {id_} {i + 1}.{k + 1} {r:.0%} «{V.limpio(texto)}» → {oido}', flush=True)
                t += dur + ENTRE
            d = max(t - ENTRE + DESPUES, mapa[-1][0] + (e['d'] - mapa[-1][1]) / MAXIMA)
            mapa.append([round(d, 3), e['d']])
            salida.append({'d': round(d, 3), 'mapa': mapa, 'subs': subs})
            t0 += d
        mezcla = np.zeros(int(t0 * V.SR) + 1)
        for a, y in pista:
            j = int(a * V.SR)
            mezcla[j:j + len(y)] += y[:len(mezcla) - j]
        V.guardar(mezcla, AQUI / 'voz' / f'{id_}.mp3')
        tiempos[id_] = salida
        print(f'{id_}: {t0:.1f} s', flush=True)
        js.write_text('/* Generado por tutorial/voz.py: no editar a mano. */ window.TIEMPOS =' + json.dumps(tiempos, ensure_ascii=False) + ';\n',
                      encoding='utf8', newline='\n')


main()
