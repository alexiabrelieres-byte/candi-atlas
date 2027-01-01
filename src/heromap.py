#!/usr/bin/env python3
"""The map of Indonesia behind the front page hero, with a dot for every temple in the atlas. Called by build.py before homepage.py.
Writes site/img/hero-map.svg and site/img/hero-map-s.svg (bigger dots, for everything narrower than 1700 px). New temples join by themselves:
positions come from the lists in src/index.html. Outlines: Natural Earth, simplified once into src/assets/hero_map.json.
The picture covers longitude 60 to 170 and latitude 25 to -45, so the sea and the neighbours run on past the edges of wide screens."""
import os, re, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
W, N, E, S, U = 60, 25, 170, -45, 40          # edges in degrees, units per degree
X = lambda lon: (lon - W) * U
Y = lambda lat: (N - lat) * U
def temples():
    s = open(os.path.join(HERE, 'index.html'), encoding='utf-8').read(); out = []
    for m in re.finditer(r'^const T[A-Z]=(\[\[".*?\]\]);', s, re.M):
        out += [(r[0], r[10], r[11]) for r in json.loads(m[1])]
    return out
def spread(ts, gap):
    """sites that are close together are moved apart a little, so that every temple keeps its own dot"""
    P = [[X(lo), Y(la)] for _, la, lo in ts]; home = [p[:] for p in P]
    for i, p in enumerate(P): p[0] += math.cos(i * 2.4) * .5; p[1] += math.sin(i * 2.4) * .5
    for step in range(600):
        for i in range(len(P)):
            for j in range(i):
                dx, dy = P[i][0] - P[j][0], P[i][1] - P[j][1]; d = math.hypot(dx, dy) or .01
                if d < gap:
                    k = (gap - d) / d / 2; P[i][0] += dx * k; P[i][1] += dy * k; P[j][0] -= dx * k; P[j][1] -= dy * k
        if step < 450:
            for p, h in zip(P, home): p[0] += (h[0] - p[0]) * .03; p[1] += (h[1] - p[1]) * .03
    return P
def path(polys):
    return ''.join('M' + 'L'.join(f'{X(a):.0f} {Y(b):.0f}' for a, b in p[:-1]) + 'Z' for p in polys)
def svg(r, gap, line):
    m = json.load(open(os.path.join(HERE, 'assets', 'hero_map.json'))); ts = temples()
    dots = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>' for x, y in sorted(spread(ts, gap), key=lambda p: p[1]))
    w, h = (E - W) * U, (N - S) * U
    return len(ts), (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="#5D576B"/>'
        f'<defs><path id="i" d="{path(m["idn"])}"/></defs>'
        f'<g fill="none" stroke="#9BC1BC" stroke-linejoin="round"><use href="#i" stroke-width="64" opacity=".10"/><use href="#i" stroke-width="40" opacity=".13"/><use href="#i" stroke-width="20" opacity=".2"/></g>'
        f'<path d="{path(m["other"])}" fill="#736C82"/>'
        f'<use href="#i" fill="#F0CF5C" stroke="#2b2833" stroke-width="{line}" stroke-linejoin="round"/>'
        f'<g fill="#ED6A5A" stroke="#2b2833" stroke-width="{r * .36:.1f}">{dots}</g></svg>')
os.makedirs(os.path.join(DIST, 'img'), exist_ok=True)
for name, a in {'hero-map': (3.7, 6.9, 2), 'hero-map-s': (6.6, 11.6, 2.8)}.items():
    n, s = svg(*a); open(os.path.join(DIST, 'img', name + '.svg'), 'w', encoding='utf-8').write(s); print(f'{name}.svg: {n} temples, {len(s) // 1000} kB')
