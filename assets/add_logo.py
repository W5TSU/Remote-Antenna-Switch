#!/usr/bin/env python3
"""Put the W5TSU logo and call sign on both boards (KiCad 9 python).

Only the white printing changes. Safe to run again: old logos are removed first.
"""
import json
import os
import re

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
D = json.load(open(f'{HERE}/w5tsu-logo.json'))
X0, Y0, X1, Y1 = D['bounds']
NAME = 'W5TSU logo'
ARC_X = 107          # middle of the arc; the call sign is centered under it
mm = lambda v: int(round(v * 1e6))


def shapes(width, x, top, back):
    """Logo outlines in mm. x is the middle, top is the upper edge."""
    k = width / (X1 - X0)
    for poly in D['polygons']:
        ps = pcbnew.SHAPE_POLY_SET()
        for i, ring in enumerate(poly):
            ps.NewOutline() if i == 0 else ps.NewHole()
            for u, v in ring:
                dx = (u - (X0 + X1) / 2) * k
                ps.Append(mm(x + (-dx if back else dx)), mm(top + (v - Y0) * k), -1, -1 if i == 0 else i - 1)
        ps.Fracture()
        yield ps


def clean(board):
    for g in list(board.Groups()):
        if g.GetName() == NAME:
            for i in list(g.GetItems()):
                board.Delete(i)
            board.Delete(g)


def add(board, width, x, top, back, text, gap=.5):
    layer = pcbnew.B_SilkS if back else pcbnew.F_SilkS
    g = pcbnew.PCB_GROUP(board)
    g.SetName(NAME)
    board.Add(g)
    for ps in shapes(width, x, top, back):
        s = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_POLY)
        s.SetPolyShape(ps)
        s.SetFilled(True)
        s.SetWidth(0)
        s.SetLayer(layer)
        board.Add(s)
        g.AddItem(s)
    k = width / (X1 - X0)
    t = pcbnew.PCB_TEXT(board)
    t.SetText('W5TSU')
    t.SetLayer(layer)
    t.SetMirrored(back)
    t.SetTextSize(pcbnew.VECTOR2I(mm(text), mm(text)))
    t.SetTextThickness(mm(text * .19))
    off = (ARC_X - (X0 + X1) / 2) * k
    y = top + (Y1 - Y0) * k + gap + text / 2
    t.SetPosition(pcbnew.VECTOR2I(mm(x + (-off if back else off)), mm(y)))
    board.Add(t)
    g.AddItem(t)


def move_gear(path):
    """Switch board, top side: shrink the open hardware mark to 80% and slide it
    between the two TRX relays. That clears the spot for the logo."""
    k = .8
    t = open(path).read()
    a = t.index('\t(footprint "ok1hra:Open-HW-100"')
    e = t.index('\n\t)\n', a)
    f = t[a:e]
    if '\n\t\t(at 54 -34.5)' not in f:
        return
    n2 = lambda m: '(%s %.4f %.4f%s' % (m[1], float(m[2]) * k, float(m[3]) * k, m[4])
    head, rest = f.split('\n\t\t(at 54 -34.5)')
    rest = re.sub(r'\((at|xy|start|center|mid|end|size) (-?[\d.]+) (-?[\d.]+)([ )])', n2, rest)
    rest = re.sub(r'\((thickness|width) ([\d.]+)\)', lambda m: '(%s %.4f)' % (m[1], float(m[2]) * k), rest)
    open(path, 'w').write(t[:a] + head + '\n\t\t(at 17.9 -36.8)' + rest + t[e:])


if __name__ == '__main__':
    p = f'{ROOT}/hardware/ant-sw.kicad_pcb'
    move_gear(p)
    b = pcbnew.LoadBoard(p)
    clean(b)
    add(b, 11, 53.8, -36, False, text=1.4, gap=.4)
    add(b, 10.6, 18.75, -38.2, True, text=1.4, gap=.35)
    pcbnew.SaveBoard(p, b)

    p = f'{ROOT}/wireless-remote/hardware/wireless-remote.kicad_pcb'
    if os.path.exists(p):
        b = pcbnew.LoadBoard(p)
        clean(b)
        add(b, 13, 67.9, 83.4, False, text=1.8)
        add(b, 14.5, 95.4, 52, True, text=2.2, gap=.7)
        pcbnew.SaveBoard(p, b)
