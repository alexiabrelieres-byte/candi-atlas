#!/usr/bin/env python3
"""The illustrated map of Indonesia behind the front page hero, with a little candi for every temple in the atlas. Run by homepage.py.
Writes site/img/hero-map.svg and site/img/hero-map-s.svg (bigger candi and trees, for everything narrower than 1700 px). New temples join by themselves:
positions come from the lists in src/index.html. Outlines: Natural Earth, simplified once into src/assets/hero_map.json.
The view leans back a little: the south is slightly wider than the north (see X). Trees, clouds and waves are decoration.
moving(), used by homepage.py, gives the boats and aeroplanes that travel over the map: small separate pictures, so the big map is never drawn again.
The picture covers longitude 60 to 170 and latitude 25 to -45, so the sea and the neighbours run on past the edges of wide screens."""
import os, re, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
W, N, E, S, U = 60, 25, 170, -45, 40          # edges in degrees, units per degree
SEA, INK = '#4C8DBE', '#2b2833'               # SEA is also the hero's background colour in homepage.py
X = lambda lon, lat: (118 + (lon - 118) * max(.8, min(1.25, 1 - (lat + 2.5) * .010)) - W) * U
Y = lambda lat: (N - lat) * U
VOLCANOES = [(98.35, 3.2), (101.3, -1.75), (103.5, -4.1), (106.95, -6.8), (108.35, -7.0), (114.1, -8.05), (116.45, -8.4), (118.0, -8.3), (121.75, -8.75), (123.5, -8.45),
             (124.75, 1.3), (127.75, 1.1)]
PEAKS = [(135.6, -3.7), (137.1, -4.1), (138.6, -4.2), (140.1, -4.7)]                 # snow on top: Papua only
HILLS = [(115.6, 2.6), (114.3, 1.5), (97.2, 4.5), (120.1, -2.6), (121.2, -1.5), (120.1, -4.9)]
RIVERS = [[(109.2, 0), (110.5, .05), (111.5, .15), (112.5, .7), (113.5, .9)], [(114.5, -3.45), (114.8, -2.3), (114.9, -1.2), (114.6, 0)],
          [(117.5, -.6), (116.9, -.4), (116.2, -.1), (115.6, .4), (115, .7)], [(104.3, -1.1), (103.6, -1.6), (102.8, -1.5), (101.8, -1.2)],
          [(104.9, -2.4), (104.7, -3), (103.8, -3), (103, -3.5)], [(137.9, -1.5), (138, -2.6), (137.6, -3)], [(138.8, -7.1), (139.8, -6.8), (140.2, -6)]]
CLOUDS = [(96.6, -.6, .9), (112.3, 3.9, 1.1), (112.4, -1.9, 1), (121.6, .9, .8), (130.5, 1.3, 1.1), (133.6, -5.9, 1), (138.4, -2.2, 1), (106.8, 3.4, 1), (102.8, -7.4, 1.2), (110.8, -4.6, .9),
          (126.2, -4.6, .9), (117, -12.2, 1.3), (107.5, -11.4, 1.1), (124.5, -14.5, 1.4), (111.5, -16.5, 1.5), (118.5, -20.5, 1.5), (126, 5.8, 1), (137, 3.6, 1.2), (96, -3.4, 1),
          (104, -19.5, 1.4), (88, 1, 1.5), (80, -9, 1.6), (91, -15, 1.4), (73, 4, 1.4), (69, -13, 1.5), (147, -9, 1.4), (130, -12.3, 1), (101, 9, 1), (120, 10, 1.1), (134, 9, 1.2)]
WAVES = [(108.2, -3.6), (112.6, -5.7), (104, -9), (113.5, -10.6), (119.6, -6.4), (126.5, -2.4), (129, -7), (123.8, 3.6), (132.5, 3), (108.5, 5.6), (98.5, -5.3), (110, -14), (121.5, -17.3), (115.3, -18.3),
         (116, -14.6), (105.5, -15.6), (85, -4), (76, -3), (82, -16), (68, -5), (92, 4), (146, 0), (118.5, 6), (129, 8)]
# moving boats: from, to (they turn around at each end), seconds there and back. Keep both ends and the line between them at sea.
BOATS = [((107.7, -4.9), (113.6, -4.9), 150), ((117.7, -3.9), (118.6, -.5), 120), ((125, -5.7), (130, -6.2), 140), ((104.5, -9.2), (112.5, -11.5), 190), ((97, -3.6), (101.4, -6.8), 150),
         ((129.5, 3.9), (136, 2.7), 170), ((105.5, 1.9), (108.4, 1), 110), ((119.5, -13.5), (112, -15), 180), ((119.6, 3), (124, 3.5), 130), ((86, -10), (77, -8), 200)]
# moving aeroplanes: from, to (behind the text card on the left, past the edge of the screen elsewhere), seconds to cross, how far along they are when the page opens
PLANES = [((87, -9), (150, 3), 95, .2), ((150, -5), (87, 1), 105, .52), ((87, 3), (150, -11), 100, .78), ((127, -34), (108, 16), 110, .3)]
ROUTES = [[(106.9, -5.5), (109.5, -5.2), (113, -6.1), (116.5, -6.6), (118.9, -5.3)], [(119, -5.9), (122.2, -6.6), (125.5, -4.6), (127.9, -4.1)], [(105.9, -3.9), (107.3, -4.6), (109.5, -3.6), (113.9, -4.5)]]
def temples():
    s = open(os.path.join(HERE, 'index.html'), encoding='utf-8').read(); out = []
    for m in re.finditer(r'^const T[A-Z]=(\[\[".*?\]\]);', s, re.M):
        out += [(r[0], r[10], r[11]) for r in json.loads(m[1])]
    return out
def spread(ts, gap):
    """sites that are close together are moved apart a little, so that every temple keeps its own candi"""
    P = [[X(lo, la), Y(la)] for _, la, lo in ts]; home = [p[:] for p in P]
    for i, p in enumerate(P): p[0] += math.cos(i * 2.4) * .5; p[1] += math.sin(i * 2.4) * .5
    for step in range(600):
        for i in range(len(P)):
            for j in range(i):
                dx, dy = P[i][0] - P[j][0], (P[i][1] - P[j][1]) * 1.15; d = math.hypot(dx, dy) or .01
                if d < gap:
                    k = (gap - d) / d / 2; P[i][0] += dx * k; P[i][1] += dy * k; P[j][0] -= dx * k; P[j][1] -= dy * k
        if step < 450:
            for p, h in zip(P, home): p[0] += (h[0] - p[0]) * .03; p[1] += (h[1] - p[1]) * .03
    return P
pts = lambda p: [(X(a, b), Y(b)) for a, b in p]
def inside(x, y, p):
    c = False; j = len(p) - 1
    for i in range(len(p)):
        (a, b), (d, e) = p[i], p[j]
        if (b > y) != (e > y) and x < (d - a) * (y - b) / (e - b) + a: c = not c
        j = i
    return c
DEFS = f'''<g id="t1"><path d="M0 0V-5" stroke="#6b4526" stroke-width="2.4"/><path d="M-4 -7a4 4.6 0 0 1 8 0v1.6a4 3 0 0 1-8 0Z" fill="#2F7D45" stroke="{INK}" stroke-width="1.1"/></g>
<g id="t2"><path d="M0 0V-5" stroke="#6b4526" stroke-width="2.4"/><path d="M-3.4 -12a3.4 3.4 0 0 1 6.8 0v6a3.4 2.6 0 0 1-6.8 0Z" fill="#3B8C4C" stroke="{INK}" stroke-width="1.1"/></g>
<g id="t3"><path d="M0 0Q1.6 -5 .6 -10" fill="none" stroke="#7a5230" stroke-width="1.9"/><path d="M.6 -10Q-4 -14 -7 -8.6Q-3.400 -10.400 .6 -10Q-2 -16.500 -5 -15.500Q-1 -14 .6 -10Q3 -16.500 6.500 -14.600Q2.600 -13.600 .6 -10Q5.600 -13 8 -8Q4.400 -10.400 .6 -10Z" fill="#2F7D45" stroke="{INK}" stroke-width=".9" stroke-linejoin="round"/></g>
<g id="h"><path d="M-7 0v-4a7 7 0 0 1 14 0v4Z" fill="#54A75F" stroke="#2E6E40" stroke-width="1.3"/></g>
<g id="v"><path d="M-17 0L-5 -19Q0 -16.500 5 -19L17 0Q0 4 -17 0Z" fill="#8C6A52" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><path d="M5 -19L17 0Q9 2 3 1.800Z" fill="#6E5040"/><path d="M-5 -19Q0 -16.500 5 -19L6.500 -16.600L3.500 -12L1 -15L-1.500 -10.500L-4 -14.500L-6.500 -16.600Z" fill="#ED6A5A"/><path d="M-1 -22a3 3 0 0 1 1 -5.600a3.600 3.600 0 0 1 6.600 -1.400a3 3 0 0 1 1 5.800a3 3 0 0 1-4.600 1.600a3 3 0 0 1-4 -.4Z" fill="#F3F1EA" stroke="{INK}" stroke-width="1"/></g>
<g id="m"><path d="M-15 0L-2 -20L4 -11L7 -14L16 0Q0 3 -15 0Z" fill="#8F8B93" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><path d="M-2 -20L4 -11L1.500 -12.500L-1 -9.500L-3.500 -12L-7 -12.300Z" fill="#fff"/></g>
<g id="n"><path d="M-15 0L-3 -16L3 -9L6 -12L16 0Q0 3 -15 0Z" fill="#7E9A63" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><path d="M-3 -16L3 -9L6 -12L16 0Q9 1.500 3 1.500L-1 -7Z" fill="#627F4E"/></g>
<g id="c"><path d="M-22 7h42" stroke="#1d3b57" stroke-opacity=".22" stroke-width="5" stroke-linecap="round" transform="translate(4 15)"/><path d="M-20 6a7 7 0 0 1 1 -13.500a10 10 0 0 1 18.500 -5a8 8 0 0 1 12 5a7 7 0 0 1 6 13.500Z" fill="#fff"/><path d="M-20 6a7 7 0 0 1-5.500 -4q20 4 47 -.5a7 7 0 0 1-4 4.500Z" fill="#D5E1EA"/></g>
<path id="w" d="M-22 0q4 -5 8 0q4 -5 8 0q4 -5 8 0q4 -5 8 0M-14 7q4 -5 8 0q4 -5 8 0q4 -5 8 0q4 -5 8 0M-20 14q4 -5 8 0q4 -5 8 0q4 -5 8 0" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="1.7" stroke-linecap="round"/>
<g id="k" stroke="{INK}" stroke-width="1" stroke-linejoin="round"><path d="M-5.600 0V-2H-4.300V-7.500H4.300V-2H5.600V0Z" fill="#F4F1BB"/><path d="M-5.300 -7.500H5.300L3.800 -10H3.400L2.500 -12.500H2L0 -17L-2 -12.500H-2.500L-3.400 -10H-3.800Z" fill="#ED6A5A"/><path d="M-1.300 -2V-4.600a1.300 1.300 0 0 1 2.600 0V-2Z" fill="{INK}" stroke="none"/></g>'''.replace('\n', '')
DEFS = re.sub(r'(\.\d)00\b', r'\1', DEFS)
def svg(k, gap, t, n):
    """k: size of a candi, gap: room around it, t: size of trees and clouds, n: number of forests"""
    m = json.load(open(os.path.join(HERE, 'assets', 'hero_map.json'))); ts = temples(); R = random.Random(8)
    land = [pts(p) for p in m['idn']]; box = [(min(x for x, _ in p), min(y for _, y in p), max(x for x, _ in p), max(y for _, y in p)) for p in land]
    on = lambda x, y: any(a <= x <= c and b <= y <= d and inside(x, y, p) for (a, b, c, d), p in zip(box, land))
    ok = lambda x, y, q: on(x, y) and on(x - q, y) and on(x + q, y) and on(x, y + q * .6)
    C = spread(ts, gap); V = [(X(a, b), Y(b) + 6, 'v') for a, b in VOLCANOES] + [(X(a, b), Y(b) + 6, 'm') for a, b in PEAKS] + [(X(a, b), Y(b) + 6, 'n') for a, b in HILLS]
    V = [(x, y, i) for x, y, i in V if on(x, y)]
    rv = [pts(r) for r in RIVERS]; rp = [(a[0] + (b[0] - a[0]) * q / 8, a[1] + (b[1] - a[1]) * q / 8) for r in rv for a, b in zip(r, r[1:]) for q in range(9)]
    free = lambda x, y, q: (all(abs(x - a) > 9 * k + q or not -19 * k - 2 < y - b < 20 * t for a, b in C) and all(abs(x - a) > 17 * t + q or not -24 * t < y - b < 16 * t for a, b, _ in V)
                            and all(math.hypot(x - a, y - b) > 7 + q for a, b in rp))
    spot = lambda: (R.uniform(X(94.5, 0), X(141, -9)), R.uniform(Y(6), Y(-11)))
    items = [(y, f'<use href="#{i}" transform="translate({x:.0f} {y:.0f})scale({1.15 * t:.2f})"/>') for x, y, i in V]; wood = []; T = []
    def tree(x, y, kinds):
        if ok(x, y, 5 * t) and free(x, y, 2) and all(math.hypot(x - a, (y - b) * 1.4) > 9.5 * t for a, b in T):
            T.append((x, y)); items.append((y, f'<use href="#{R.choice(kinds)}" transform="translate({x:.0f} {y:.0f})scale({t * R.uniform(.85, 1.15):.2f})"/>')); return 1
    f = 0
    for _ in range(9000):                     # forests: a dark patch with trees on it
        if f >= n: break
        x, y = spot()
        if not ok(x, y, 14) or not free(x, y, 6): continue
        f += 1; r = R.uniform(22, 50) * t; a0 = R.random() * 6; g = [(x + math.cos(a0 + i * .9) * r * R.uniform(.6, 1.15), y + math.sin(a0 + i * .9) * r * .6 * R.uniform(.6, 1.15)) for i in range(7)]
        wood.append(g)
        for _ in range(int(r * .9 / t)): tree(x + R.uniform(-r, r) * .85, y + R.uniform(-r, r) * .5, ['t1', 't1', 't2'])
    for _ in range(1500): tree(*spot(), ['t3', 't3', 't1', 't2'] if R.random() < .5 else ['h'])
    items += [(y + .1, f'<use href="#k" transform="translate({x:.1f} {y + 5 * k:.1f})scale({k})"/>') for x, y in C]
    w, h = (E - W) * U, (N - S) * U; D = 15                       # D: height of the cliffs
    at = lambda i, L, sc=1: ''.join(f'<use href="#{i}" transform="translate({X(q[0], q[1]):.0f} {Y(q[1]):.0f})scale({(q[2] if len(q) > 2 else 1) * sc:.2f} {(abs(q[2]) if len(q) > 2 else 1) * sc:.2f})"/>' for q in L)
    riv = ''.join('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in r) for r in rv)
    steps = range(D, 0, -1)
    return len(ts), (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{SEA}"/>'
        f'<defs><path id="i" d="{path_xy(land)}"/><clipPath id="l"><use href="#i"/></clipPath>{DEFS}</defs>'
        f'<path d="{path_xy([pts(p) for p in m["other"]])}" fill="#6AA3CC"/>'
        f'<g fill="none" stroke="#7FB6DA" stroke-linejoin="round" transform="translate(0 8)"><use href="#i" stroke-width="58" opacity=".22"/><use href="#i" stroke-width="32" opacity=".35"/></g>'
        + at('w', WAVES, t) + f'<path d="{"".join("M" + "L".join(f"{X(a, b):.0f} {Y(b):.0f}" for a, b in r) for r in ROUTES)}" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="{2 * t:.1f}" stroke-dasharray="{1 * t:.1f} {6 * t:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
        + f'<g fill="{INK}" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round">' + ''.join(f'<use href="#i" y="{d}"/>' for d in steps) + '</g>'
        + '<g fill="#8A6038" stroke="#8A6038" stroke-width=".6">' + ''.join(f'<use href="#i" y="{d}"/>' for d in steps) + '</g>'
        + f'<use href="#i" fill="#62B46A" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
        f'<g clip-path="url(#l)"><path d="{path_xy([g + g[:1] for g in wood])}" fill="#45985A"/><path d="{riv}" fill="none" stroke="{INK}" stroke-width="7.5" stroke-linejoin="round"/><path d="{riv}" fill="none" stroke="{SEA}" stroke-width="4.6" stroke-linejoin="round"/>'
        f'<ellipse cx="{X(98.85, 2.65):.0f}" cy="{Y(2.65):.0f}" rx="9" ry="14" transform="rotate(-38 {X(98.85, 2.65):.0f} {Y(2.65):.0f})" fill="{SEA}" stroke="{INK}" stroke-width="1.5"/></g>'
        + ''.join(s for _, s in sorted(items, key=lambda q: q[0])) + at('c', CLOUDS, t) + '</svg>')
path_xy = lambda P: ''.join('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in p[:-1]) + 'Z' for p in P)
BOAT = '<svg viewBox="-19 -24 38 38"><path d="M-14 9q14 5 30 0" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2"/><path d="M-13 0L16 -2Q12 7 7 7H-7Q-11 6 -13 0Z" fill="#8A5A34" stroke="' + INK + '" stroke-width="1.5" stroke-linejoin="round"/><path d="M0 0V-21" stroke="' + INK + '" stroke-width="1.6"/><path d="M1.5 -20Q12 -12 13 -4H1.500Z" fill="#F4F1BB" stroke="' + INK + '" stroke-width="1.3" stroke-linejoin="round"/><path d="M-1.5 -17Q-8 -10 -9 -3H-1.500Z" fill="#ED6A5A" stroke="' + INK + '" stroke-width="1.3" stroke-linejoin="round"/></svg>'
PLANE = ('<svg viewBox="-20 -20 40 40"><path d="M18 0Q17 -2.6 12 -2.7H5L-4 -16H-8L-3.500 -2.6H-10L-14 -7H-16.500L-14.500 0L-16.500 7H-14L-10 2.6H-3.500L-8 16H-4L5 2.7H12Q17 2.6 18 0Z" fill="#fff" stroke="' + INK + '" stroke-width="1.5" stroke-linejoin="round"/>'
         '<path d="M12.500 -1.600L14.500 0L12.500 1.600Z" fill="#4C8DBE"/><path d="M-15.300 -5H-13.300L-11 -2.500H-14.500ZM-15.300 5H-13.300L-11 2.500H-14.500Z" fill="#ED6A5A"/></svg>')
def moving():
    w, h = (E - W) * U, (N - S) * U; out = []
    for i, (a, b, sec) in enumerate(BOATS):
        x, y = X(*a), Y(a[1]); dx, dy = (X(*b) - x) / U, (Y(b[1]) - y) / U
        out.append(f'<i class="hb" style="left:{x / w * 100:.2f}%;top:{y / h * 100:.2f}%;--dx:{dx:.2f};--dy:{dy:.2f};--f:{1 if dx > 0 else -1};--s:{sec}s;--d:{-sec * (i * .37 % 1):.0f}s"><b><u>{BOAT}</u></b></i>')
    for a, b, sec, q in PLANES:
        x, y = X(*a), Y(a[1]); dx, dy = (X(*b) - x) / U, (Y(b[1]) - y) / U; r = math.degrees(math.atan2(dy, dx))
        out.append(f'<i class="hp" style="left:{x / w * 100:.2f}%;top:{y / h * 100:.2f}%;--dx:{dx:.2f};--dy:{dy:.2f};--r:{r:.0f}deg;--s:{sec}s;--d:{-sec * q:.0f}s"><b class="sh">{PLANE}</b><b>{PLANE}</b></i>')
    return '<div class="heromap hmv" aria-hidden="true">' + ''.join(out) + '</div>'
os.makedirs(os.path.join(DIST, 'img'), exist_ok=True)
for name, a in {'hero-map': (.8, 9.4, 1, 130), 'hero-map-s': (1.15, 12.6, 1.5, 75)}.items():
    n, s = svg(*a); open(os.path.join(DIST, 'img', name + '.svg'), 'w', encoding='utf-8').write(s); print(f'{name}.svg: {n} temples, {len(s) // 1000} kB')
