#!/usr/bin/env python3
"""Draw the 3D models that KiCad's library does not have.

Sizes come from the makers' datasheets. Needs: pip install cadquery
"""
import math
from pathlib import Path

import cadquery as cq

ROOT = Path(__file__).resolve().parent.parent
SW = ROOT / 'hardware/parts.3dshapes'
WR = ROOT / 'wireless-remote/hardware/parts.3dshapes'
C = lambda *rgb: cq.Color(*rgb)
METAL, BRASS, WHITE, COPPER = C(.42, .43, .45), C(.85, .68, .3), C(.93, .93, .9), C(.72, .36, .16)
BLACK, FERRITE, YELLOW, STEEL = C(.05, .05, .06), C(.22, .22, .24), C(.95, .72, .1), C(.33, .34, .36)


def cyl(d, h, z=0, x=0, y=0): return cq.Workplane('XY', origin=(x, y, z)).circle(d / 2).extrude(h)
def box(x0, x1, y0, y1, z0, z1): return cq.Workplane('XY').box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def save(path, *parts):
    a = cq.Assembly()
    for i, (shape, color) in enumerate(parts): a.add(shape, name=f'p{i}', color=color)
    a.export(str(path)); print(path.relative_to(ROOT))


def rod(a, b, d):
    a, b = cq.Vector(*a), cq.Vector(*b); v = b - a
    return cq.Workplane(cq.Plane(a, normal=v)).circle(d / 2).extrude(v.Length).union(cq.Workplane('XY').sphere(d / 2).translate(b.toTuple()))


def so239(path, screws, gap=12.0, board=1.6):
    """083-1R jack held off the board by 12 mm metal spacers. z = 0 is the board face, the jack points up."""
    q = 9.12; f = gap
    body = box(-12.7, 12.7, -12.7, 12.7, f, f + 1.6).edges('|Z').fillet(3).union(cyl(15.9, 12.6, f + 1.6))
    for i in range(9): body = body.cut(cq.Workplane('XY').circle(8.2).circle(7.35).extrude(.55).translate((0, 0, f + 3.6 + i * 1.1)))
    body = body.cut(cyl(12.6, 11, f + 4)).union(cyl(12.5, 2, f - 2))
    for x in (-q, q):
        for y in (-q, q): body = body.cut(cyl(3.2, 5, f - 1, x, y))
    pin = cyl(4.6, 6, f - 8).union(cyl(6, 9, f + 3)).cut(cyl(4, 9, f + 5))
    hw = None
    for x, y in screws:
        s = cyl(5.5, gap, 0, x, y).cut(cyl(3.2, gap, 0, x, y)).union(cyl(3, 25, f + 1.6 - 25 + .2, x, y)).union(cyl(5.5, 2.2, f + 1.6, x, y))
        s = s.union(cq.Workplane('XY', origin=(x, y, -board - 2.4)).polygon(6, 6.2).extrude(2.4)); hw = s if hw is None else hw.union(s)
    save(path, (body, METAL), (cyl(12.5, 3, f + 1.2).cut(cyl(6, 9, f)), WHITE), (pin, BRASS), (cyl(2, f - 2, -board - 1), COPPER), (hw, STEEL))


def choke(path):
    """FT-82 core, 16 turns of 24 AWG. Starts at the pad above the core, ends at the pad on its left."""
    core = cq.Workplane('XY').circle(10.5).circle(6.6).extrude(6.35).translate((0, 0, 1.4)); ri, ro, z0, z1, d = 6.1, 11.0, 1.05, 8.1, .55
    wire = None; add = lambda s: s if wire is None else wire.union(s)
    pt = lambda r, a, z: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)
    ang = [80 - i * 16.7 for i in range(16)]
    for i, a in enumerate(ang):
        for u, v in ((pt(ro, a, z0), pt(ro, a, z1)), (pt(ro, a, z1), pt(ri, a, z1)), (pt(ri, a, z1), pt(ri, a, z0))): wire = add(rod(u, v, d))
        if i < 15: wire = add(rod(pt(ri, a, z0), pt(ro, ang[i + 1], z0), d))
    wire = add(rod((0, 14.2, -2), (0, 14.2, 1.05), d)); wire = add(rod((0, 14.2, 1.05), pt(ro, ang[0], z0), d))
    wire = add(rod((-14.2, 0, -2), (-14.2, 0, 1.05), d)); wire = add(rod(pt(ri, ang[-1], z0), (-14.2, 0, 1.05), d))
    nylon = cyl(3, 13, -3.9).union(cyl(15.5, 1, 8.5)).union(cyl(12, 1, .0)).union(cyl(5.6, 2.2, 9.5)).cut(box(-3, 3, -.4, .4, 10.8, 12)).union(cq.Workplane('XY', origin=(0, 0, -4)).polygon(6, 6.2).extrude(2.4))
    save(path, (core, FERRITE), (wire, COPPER), (nylon, WHITE))


def heatsink(path):
    """507302B00000G bolted to the back of a vertical TO-220, fins pointing away from it. Hole 13.34 mm from the bottom edge."""
    x, y, zh = 2.54, 3.17, 16.0; z0 = zh - 13.34; w = 9.525
    s = box(x - w, x + w, y, y + 1.27, z0, z0 + 19.05).union(box(x - w, x - w + 1.27, y, y + 9.65, z0, z0 + 19.05)).union(box(x + w - 1.27, x + w, y, y + 9.65, z0, z0 + 19.05))
    for i in range(4): s = s.cut(box(x - 12, x + 12, y + 3, y + 12, z0 + 2.9 + i * 4, z0 + 4.15 + i * 4))
    hole = cq.Workplane('XZ', origin=(x, 30, zh)).circle(1.905).extrude(60); s = s.cut(hole)
    rodm = lambda d, a, b: cq.Workplane('XZ', origin=(x, b, zh)).circle(d / 2).extrude(b - a)
    bolt = rodm(3, y - 1.3, y + 6.7 - .3).union(rodm(5.5, y - 1.27 - 2.2, y - 1.27)).union(cq.Workplane('XZ', origin=(x, y + 1.27 + 2.4, zh)).polygon(6, 6.2).extrude(2.4))
    save(path, (s, BLACK), (bolt, STEEL))


def ptc(path, dy):
    """MF-R075: 10.4 x 16 x 3.1 mm at most. Leads 5.1 mm apart, one behind the other by dy."""
    disc = cq.Workplane('XZ', origin=(2.55, 1.4, 8.6)).circle(5).extrude(2.8).edges().fillet(.9)
    save(path, (disc, YELLOW), (cyl(.51, 6, -3, 0, 0).union(cyl(.51, 6, -3, 5.1, dy)), METAL))


def usb(path):
    """61729-0010BLF, USB type B, right angle. Standard type B sizes, placed on the board's pads."""
    x0, x1, y0, y1, h = -1.6, 14.9, -7.3, 4.8, 11.0; m = (y0 + y1) / 2
    shell = box(x0, x1, y0, y1, 0, h).edges('|X and >Z').fillet(.6)
    port = cq.Workplane('YZ', origin=(x1 - 9, 0, 0)).polyline([(m - 4.22, 1.6), (m + 4.22, 1.6), (m + 4.22, 7.6), (m + 2.6, 9.4), (m - 2.6, 9.4), (m - 4.22, 7.6)]).close().extrude(10)
    pins = None
    for x, y in ((0, 0), (0, -2.5), (2, -2.5), (2, 0)): p = cyl(.6, 3.2, -3, x, y); pins = p if pins is None else pins.union(p)
    tabs = box(3.9, 5.5, 4.4, 5.1, -3, 3).union(box(3.9, 5.5, -7.6, -6.9, -3, 3))
    save(path, (shell.cut(port).union(tabs), METAL), (box(x1 - 9, x1 - .6, m - 2.8, m + 2.8, 4, 7.2), WHITE), (pins, BRASS))


if __name__ == '__main__':
    q = 9.12
    so239(SW / 'SO239_083-1R_one_screw.step', [(q, -q)])
    so239(WR / 'SO239_083-1R_four_screws.step', [(a, b) for a in (-q, q) for b in (-q, q)])
    choke(WR / 'Choke_FT82_16turns.step'); heatsink(WR / 'Heatsink_507302B00000G.step'); ptc(WR / 'PTC_MF-R075.step', 0); usb(WR / 'USB_B_61729-0010BLF.step')
