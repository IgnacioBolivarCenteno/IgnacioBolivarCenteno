"""Draws the figures of the profile page as SVG files, one light and one dark version of each.

Usage: python assets/make_figures.py   (needs numpy and scipy)
"""
from math import cos, exp, hypot, pi, sin, sqrt
from pathlib import Path
from random import Random

import numpy as np
from scipy.spatial import Delaunay

OUT = Path(__file__).parent
THEMES = {
    "light": dict(gold="#c8922a", hi="#f6dc98", lo="#8a5d12", blue="#4f7899", red="#b8604a", green="#6b8f71",
                  faint="#c9d1d9", line="#7d8894"),
    "dark": dict(gold="#dfae45", hi="#fff0c2", lo="#7d5512", blue="#7fabd0", red="#d98468", green="#8fb996",
                 faint="#3d444d", line="#9aa4af"),
}


def smooth(x, a, b):
    t = min(1, max(0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def save(name, theme, w, h, body, defs=""):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
           f"<defs>{defs}</defs>{''.join(body)}</svg>\n")
    (OUT / f"{name}-{theme}.svg").write_text(svg, encoding="utf8")


def ball(theme, key="ball"):
    return (f'<radialGradient id="{key}" cx=".36" cy=".32" r=".75"><stop offset="0" stop-color="{theme["hi"]}"/>'
            f'<stop offset=".45" stop-color="{theme["gold"]}"/><stop offset="1" stop-color="{theme["lo"]}"/></radialGradient>')


def rooted_forest(nbrs, mass, rnd):
    """Random rooted spanning forest by Wilson's algorithm; a walk stops with probability mass / (mass + degree)."""
    root, parent = {}, {}
    for s in range(len(nbrs)):
        u = s
        while u not in root:
            if rnd.random() < mass / (mass + len(nbrs[u])):
                parent[u] = None
                break
            parent[u] = rnd.choice(nbrs[u])
            u = parent[u]
        r = root.get(u, u)
        u = s
        while u is not None and u not in root:
            root[u] = r
            u = parent[u]
    return parent, root


def banner(name, t):
    """A layer of gold atoms that turns into a random forest on the same lattice."""
    w, h, a = 1200, 190, 24
    dy, rnd = a * sqrt(3) / 2, Random(11)
    rows = int((h - a) / dy) + 1
    y0 = (h - (rows - 1) * dy) / 2
    pts, at = [], {}
    for j in range(rows):
        for i in range(int(w / a)):
            x = a / 2 + 1 + i * a + (j % 2) * a / 2
            if x + a / 2 <= w:
                at[i, j] = len(pts)
                pts.append((x, y0 + j * dy))
    nbrs = [[] for _ in pts]
    for (i, j), p in at.items():
        s = j % 2
        for q in ((i + 1, j), (i - 1, j), (i + s, j + 1), (i + s - 1, j + 1), (i + s, j - 1), (i + s - 1, j - 1)):
            if q in at:
                nbrs[p].append(at[q])
    parent, root = rooted_forest(nbrs, .3, rnd)
    colour = {r: rnd.choice([t["gold"], t["blue"], t["red"], t["green"]]) for r in sorted(set(root.values()))}
    body = []
    for u, v in parent.items():
        if v is not None:
            (x1, y1), (x2, y2) = pts[u], pts[v]
            o = smooth((x1 + x2) / 2, 330, 640)
            if o > .02:
                body.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{colour[root[u]]}" stroke-width="2.6" '
                            f'stroke-linecap="round" opacity="{o:.2f}"/>')
    for u, (x, y) in enumerate(pts):
        s = smooth(x + 26 * (rnd.random() - .5), 240, 640)
        r = 11.6 + (3.4 - 11.6) * s
        if s < .97:
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#ball)"/>')
        o = smooth(s, .55, .97)
        if o > .02:
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{colour[root[u]]}" opacity="{o:.2f}"/>')
    save("banner", name, w, h, body, ball(t))


def nanoparticle(name, t):
    """A truncated octahedron cut from the fcc lattice."""
    n, cut = 6, 9
    p = np.array([(i, j, k) for i in range(-n, n + 1) for j in range(-n, n + 1) for k in range(-n, n + 1)
                  if (i + j + k) % 2 == 0 and abs(i) + abs(j) + abs(k) <= cut and max(abs(i), abs(j), abs(k)) <= n], float)
    a, b = .42, .33
    ry = np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]])
    rx = np.array([[1, 0, 0], [0, cos(b), -sin(b)], [0, sin(b), cos(b)]])
    q = p @ (rx @ ry).T
    q = q[np.argsort(q[:, 2])]
    s, r = 19.5, 19.5 / sqrt(2) * .99
    z0, z1 = q[:, 2].min(), q[:, 2].max()
    body = []
    for x, y, z in q:
        if z < -1.5:
            continue
        cx, cy = 150 + s * x, 150 - s * y
        body.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#ball)"/>')
        shade = .42 * (1 - (z - z0) / (z1 - z0))
        body.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{t["lo"]}" opacity="{shade:.2f}"/>')
    save("nanoparticle", name, 300, 300, body, ball(t))


def geodesic(name, t):
    """A sphere with a waist, drawn as a surface of revolution; the waist is a closed geodesic."""
    w, h, cx, cy, s = 420, 240, 210, 120, 74
    L, R, neck = -2.35, 2.35, .25

    def rad(u):
        end = max(0., 1 - ((u - (L + R) / 2) / ((R - L) / 2)) ** 2)
        return end ** .5 * (.52 + .72 * (1 - exp(-((u - neck) / .95) ** 2)))

    waist = min(np.linspace(-.5, 1, 1501), key=rad)
    yaw, tilt = .50, .30

    def point(u, v):
        x, y, z = u, rad(u) * cos(v), rad(u) * sin(v)
        x, z = x * cos(yaw) + z * sin(yaw), -x * sin(yaw) + z * cos(yaw)
        return x, y * cos(tilt) - z * sin(tilt), y * sin(tilt) + z * cos(tilt)

    def front(u, v, e=1e-4):
        u = min(R - 1e-3, max(L + 1e-3, u))
        p = np.array(point(u, v))
        n = np.cross(np.array(point(u + e, v)) - p, np.array(point(u, v + e)) - p)
        return n[2] < 0

    def curve(params, colour, width, back):
        out = []
        for side in (False, True):
            d, on = "", False
            for u, v in params:
                x, y, _ = point(u, v)
                if front(u, v) == side:
                    d += f"{'L' if on else 'M'}{cx + s * x:.1f} {cy - s * y:.1f}"
                    on = True
                else:
                    on = False
            o = 1 if side else back
            out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" opacity="{o}"/>')
        return out

    ring = [2 * pi * k / 120 for k in range(121)]
    body = []
    for u in np.linspace(L, R, 21)[1:-1]:
        body += curve([(u, v) for v in ring], t["line"], 1, .22)
    for k in range(16):
        body += curve([(u, 2 * pi * k / 16) for u in np.linspace(L, R, 120)], t["line"], 1, .22)
    body += curve([(waist, v) for v in ring], t["gold"], 4.5, .4)
    save("geodesic", name, w, h, body)


def forest(name, t):
    """A random rooted spanning forest of a planar graph."""
    w, h, rnd, pts = 420, 240, Random(5), []
    while len(pts) < 74:
        p = (rnd.uniform(14, w - 14), rnd.uniform(14, h - 14))
        if all(hypot(p[0] - q[0], p[1] - q[1]) > 25 for q in pts):
            pts.append(p)
    edges = {tuple(sorted((int(s[i]), int(s[j])))) for s in Delaunay(pts).simplices for i, j in ((0, 1), (0, 2), (1, 2))}
    edges = sorted(e for e in edges if hypot(pts[e[0]][0] - pts[e[1]][0], pts[e[0]][1] - pts[e[1]][1]) < 58)
    nbrs = [[] for _ in pts]
    for u, v in edges:
        nbrs[u].append(v)
        nbrs[v].append(u)
    parent, root = rooted_forest(nbrs, .6, rnd)
    names = sorted(set(root.values()), key=lambda r: -list(root.values()).count(r))
    palette = [t["gold"], t["blue"], t["red"], t["green"]]
    colour = {r: palette[k % 4] for k, r in enumerate(names)}
    line = lambda u, v, c, width: (f'<path d="M{pts[u][0]:.1f} {pts[u][1]:.1f}L{pts[v][0]:.1f} {pts[v][1]:.1f}" stroke="{c}" '
                                   f'stroke-width="{width}" stroke-linecap="round"/>')
    body = [line(u, v, t["faint"], 1.2) for u, v in edges]
    body += [line(u, v, colour[root[u]], 3.4) for u, v in parent.items() if v is not None]
    body += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{colour[root[u]]}"/>' for u, (x, y) in enumerate(pts)]
    save("forest", name, w, h, body)


def spins(name, t):
    """A sample of the classical Heisenberg model on a square lattice; gold arrows point out of the plane, blue ones into it."""
    nx, ny, a, beta = 13, 7, 32, 2.2
    rng = np.random.default_rng(8)
    s = rng.normal(size=(nx, ny, 3))
    s /= np.linalg.norm(s, axis=2, keepdims=True)
    for _ in range(400):
        for i in range(nx):
            for j in range(ny):
                f = s[(i + 1) % nx, j] + s[i - 1, j] + s[i, (j + 1) % ny] + s[i, j - 1]
                k = beta * np.linalg.norm(f)
                c = 1 + np.log(rng.random() * (1 - np.exp(-2 * k)) + np.exp(-2 * k)) / k
                f = f / np.linalg.norm(f)
                e = np.cross(f, rng.normal(size=3))
                e /= np.linalg.norm(e)
                s[i, j] = c * f + sqrt(max(0, 1 - c * c)) * e
    body = []
    for i in range(nx):
        for j in range(ny):
            x, y = 18 + i * a, 24 + j * a
            u, v, z = s[i, j]
            c = t["gold"] if z > 0 else t["blue"]
            m = max(hypot(u, v), .25)
            u, v = u / hypot(u, v), v / hypot(u, v)
            q = 14 * m
            tip, base = (x + q * u, y + q * v), (x - q * u, y - q * v)
            b = (tip[0] - 10 * m * u, tip[1] - 10 * m * v)
            body.append(f'<path d="M{base[0]:.1f} {base[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
                        f'<path d="M{tip[0]:.1f} {tip[1]:.1f}L{b[0] - 5.5 * m * v:.1f} {b[1] + 5.5 * m * u:.1f}L{b[0] + 5.5 * m * v:.1f} {b[1] - 5.5 * m * u:.1f}Z" fill="{c}"/>')
    save("spins", name, 420, 240, body)


if __name__ == "__main__":
    for theme, colours in THEMES.items():
        for draw in (banner, nanoparticle, geodesic, forest, spins):
            draw(theme, colours)
