#!/usr/bin/env python3
"""Draw the black and white W5TSU logo.

The shapes are traced by hand over the color logo (213 x 213 units, y down).
Lines are at least 3 units wide so the logo prints at 12 mm and up.

Needs: pip install shapely pillow numpy scipy
Makes: w5tsu-logo-white.svg (white lines, for dark backgrounds)
       w5tsu-logo-black.svg (black lines, for paper)
       w5tsu-logo.json      (outlines, used to put the logo on the boards)
"""
import json
import os

import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from shapely.affinity import scale
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))


def smooth(pts, n=60, curve=PchipInterpolator):
    """Smooth curve through the points."""
    p = np.array(pts, float)
    t = np.r_[0, np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))]
    return curve(t, p)(np.linspace(0, t[-1], n))


def brush(pts, n=60, curve=PchipInterpolator):
    """A line with round ends. Each point is (x, y, half width)."""
    s = smooth(pts, n, curve)
    return unary_union([
        unary_union([Point(a[:2]).buffer(a[2]), Point(b[:2]).buffer(b[2])]).convex_hull
        for a, b in zip(s, s[1:])])


def line(pts, half):
    return brush([(x, y, half) for x, y in pts])


def oval(x, y, rx, ry):
    return scale(Point(x, y).buffer(1, 48), rx, ry)


def drop(x, tip, y, r):
    """Teardrop with its point at the top."""
    return unary_union([Point(x, tip).buffer(.3), Point(x, y).buffer(r, 32)]).convex_hull


GAP = 2.4     # dark gap where one part passes in front of another

bolt = Polygon([(11.3, 15), (16, 50), (20.8, 71.5), (24.6, 72), (27.6, 67.5),
                (31.5, 92), (34.2, 117.5), (37.4, 118.4), (40.4, 113), (43.6, 138),
                (48.8, 166), (51, 164), (46.6, 128), (41.8, 100.5), (37.6, 107),
                (34, 82), (28.8, 58.5), (24, 63.5), (20.2, 43)])

hammer = unary_union([brush([(181, 74.3, 4.8), (199, 79.2, 4.8)]),
                      brush([(189.5, 79, 3.3), (180.5, 109, 3.6)])])

hands = unary_union([oval(33, 92, 8.2, 5), oval(185.5, 91, 7, 4.4)])
body = unary_union([
    hands,
    brush([(34, 92, 2.9), (60, 93.3, 3.7), (80, 94.6, 5)]),        # left arm
    brush([(80, 95, 5), (89, 119, 4.2), (96.8, 141, 2.9)]),        # left leg
    brush([(81, 94.5, 4.6), (91, 103, 3.3), (102, 107.6, 2.5)]),   # left collar
    brush([(185, 91, 2.9), (155, 92.6, 3.7), (133, 94, 5)]),       # right arm
    brush([(133, 95, 5), (122, 118, 4.2), (112.2, 140, 2.9)]),     # right leg
    brush([(131, 94, 4.6), (119, 103, 3.3), (108, 107.6, 2.5)]),   # right collar
])

flame = drop(105, 101, 125.5, 8.8).intersection(box(0, 111.5, 213, 213))
flame = unary_union([flame.difference(drop(105, 114, 125.5, 5.6)), drop(105, 119, 126, 2.6)])

ring = oval(105, 85, 16, 14.6).difference(oval(105, 85, 10.6, 9.4))
ring = ring.difference(box(103.9, 60, 106.1, 110))
pupil = oval(104, 84.8, 7.4, 6.8).intersection(box(104, 60, 130, 110))

RAY = 1.55
rays = unary_union([line(p, RAY) for p in [
    [(64, 73.8), (69, 72.6), (74, 75.2), (80, 74), (85, 75.2)],
    [(75.5, 52), (79.5, 53.2), (81.5, 57.5), (86, 60.5), (91, 68)],
    [(91.5, 38), (94, 42), (95.3, 48), (99.8, 53), (102, 57.5), (101.5, 61.5)],
    [(120.8, 39), (118.5, 44), (115.4, 48.5), (114.3, 54), (111.8, 58.5), (113, 65)],
    [(138, 50), (131.5, 53), (128, 58.5), (123.5, 61.5), (121, 67.5)],
    [(150.3, 66.5), (146.3, 71.5), (140, 72.8), (136, 76.3), (129.5, 75.6), (125, 79)],
]])

ground = unary_union([
    brush([(4, 141, .8), (15, 138.2, 1.5), (40, 137.4, 1.7), (60, 135.7, 1.9), (75, 134, 2.1), (88, 134.6, 1.8)]),
    brush([(120, 134.8, 1.8), (140, 133.8, 2.1), (165, 135.8, 2.1), (185, 139, 1.9), (208, 143, .8)])])

arc = brush([(35.5, 194.5, 3.8), (45, 181, 3.8), (60, 168, 3.8), (81, 158.2, 3.8), (107, 154.6, 3.8),
             (133, 158.2, 3.8), (153, 167.6, 3.8), (168, 180, 3.8), (180.5, 194.5, 3.8)], curve=CubicSpline)

ground = ground.difference(bolt.buffer(GAP)).difference(body.buffer(GAP * .8))
bolt = bolt.difference(hands.buffer(GAP))
hammer = hammer.difference(hands.buffer(GAP))

logo = unary_union([bolt, hammer, body, flame, ring, pupil, rays, ground, arc]).simplify(.06)


def path(poly):
    return ''.join('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in r.coords[:-1]) + 'Z'
                   for r in [poly.exterior, *poly.interiors])


if __name__ == '__main__':
    x0, y0, x1, y1 = logo.bounds
    d = ''.join(path(p) for p in logo.geoms)
    for name, color in (('white', '#fff'), ('black', '#000')):
        with open(f'{HERE}/w5tsu-logo-{name}.svg', 'w') as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0-4:.1f} {y0-4:.1f} {x1-x0+8:.1f} {y1-y0+8:.1f}">'
                    f'<title>W5TSU logo</title><path fill="{color}" fill-rule="evenodd" d="{d}"/></svg>\n')
    with open(f'{HERE}/w5tsu-logo.json', 'w') as f:
        json.dump({'bounds': logo.bounds, 'polygons': [
            [[[round(x, 2), round(y, 2)] for x, y in r.coords[:-1]] for r in [p.exterior, *p.interiors]]
            for p in logo.geoms]}, f)
    thin = logo.difference(logo.buffer(-1.2).buffer(1.25))
    print('size %.0f x %.0f' % (x1 - x0, y1 - y0), 'parts', len(logo.geoms),
          'points', sum(len(p.exterior.coords) for p in logo.geoms), 'area under 2.4 wide: %.0f' % thin.area)
