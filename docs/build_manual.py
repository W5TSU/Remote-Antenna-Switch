#!/usr/bin/env python3
"""Rebuild the diagrams for MANUAL.md and BUILD.md, and both Users-Manual.pdf files from their MANUAL.md.

Needs only Python 3 and Google Chrome:  python3 docs/build_manual.py
"""
import base64, html, math, posixpath, re, shutil, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "manual"
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chrome")
INK, RED, BLK, GREY = "#1b1f24", "#c62828", "#1b1f24", "#5f6b76"
C1, C2, C3 = "#1565c0", "#2e7d32", "#d35400"
COAX, PALE, GOLD = "#6d4c41", "#f3f5f7", "#e0a800"
FONT = "Liberation Sans, Arial, Helvetica, sans-serif"


class Svg:
    def __init__(s, w, h): s.w, s.h, s.b = w, h, []
    def raw(s, x): s.b.append(x)
    def line(s, pts, c=INK, w=3, dash=""):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        s.raw(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    def rect(s, x, y, w, h, f="#fff", c=INK, sw=2, r=6): s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>')
    def circ(s, x, y, r, f="#fff", c=INK, sw=2): s.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>')
    def poly(s, pts, f="#fff", c=INK, sw=2): s.raw(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{f}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"/>')
    def text(s, x, y, t, size=17, c=INK, a="start", b=False):
        for i, ln in enumerate(t.split("\n")):
            s.raw(f'<text x="{x:.1f}" y="{y + i * size * 1.25:.1f}" font-size="{size}" fill="{c}" text-anchor="{a}"' + (' font-weight="700"' if b else "") + f">{html.escape(ln)}</text>")
    def dot(s, x, y, c=INK, r=5): s.circ(x, y, r, c, c, 0)
    def ground(s, x, y, c=INK):
        s.line([(x, y), (x, y + 10)], c)
        for i, w in enumerate((16, 10, 4)): s.line([(x - w, y + 10 + i * 7), (x + w, y + 10 + i * 7)], c)
    def doc(s): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}" font-family="{FONT}"><rect width="100%" height="100%" fill="#fff"/>{"".join(s.b)}</svg>'


def chrome(*args):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={d}", "--hide-scrollbars", *args], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def save(s, name):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "f.html"
        p.write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0}}svg{{display:block}}</style>{s.doc()}')
        chrome("--force-device-scale-factor=2", f"--window-size={s.w},{s.h}", f"--screenshot={OUT / name}", p.as_uri())


def antenna(s, x, y, n, c):
    s.line([(x, y + 48), (x, y)], c, 4); s.line([(x - 18, y), (x, y + 20), (x + 18, y)], c, 4)
    s.text(x, y - 10, f"Antenna {n}", 17, c, "middle", True)


TERMS = [("+", RED), ("+", RED), ("3", C3), ("2", C2), ("1", C1), ("-", BLK)]
def strip(s, x, y, step=32):
    s.rect(x, y - step / 2 - 4, 44, step * 6 + 8, "#cfe3f5")
    pos = []
    for i, (t, c) in enumerate(TERMS):
        yy = y + i * step; s.circ(x + 22, yy, 12, "#fff", c, 3)
        s.text(x + 22, yy + 6, t if t != "-" else "−", 18, c, "middle", True); pos.append((x + 44, yy))
    return pos


def fuse(s, x, y):
    s.rect(x, y - 11, 62, 22, "#fff", RED, 2.5, 4); s.line([(x, y), (x + 62, y)], RED, 2); s.text(x + 31, y - 18, "1 A fuse", 16, RED, "middle", True)


def supply(s, x, y, w=150, h=80):
    s.rect(x, y, w, h, PALE); s.text(x + w / 2, y + h / 2 - 2, "12 V DC\nsupply", 18, INK, "middle", True)


def fig_hookup():
    s = Svg(1000, 680)
    for x, n, c in ((180, 1, C1), (290, 2, C2), (400, 3, C3)):
        antenna(s, x, 45, n, c); s.line([(x, 93), (x, 215)], COAX, 7)
        s.rect(x - 17, 122, 34, 38, "#fff8e1", GOLD, 2.5, 4); s.text(x, 147, "LA", 16, INK, "middle", True)
    s.text(20, 136, "LA = lightning\narrestor", 15, GREY); s.text(20, 192, "50 ohm coax", 15, COAX)
    s.rect(120, 215, 400, 230, PALE, INK, 3, 10); s.text(290, 310, "ANTENNA SWITCH", 22, INK, "middle", True); s.text(290, 336, "one board in a metal box", 16, GREY, "middle")
    for x, n in ((180, 1), (290, 2), (400, 3)): s.circ(x, 215, 14, "#ddd"); s.circ(x, 215, 5, GOLD); s.text(x, 250, f"ANT {n}", 16, INK, "middle", True)
    s.circ(290, 445, 14, "#ddd"); s.circ(290, 445, 5, GOLD); s.text(290, 422, "TRX", 16, INK, "middle", True)
    s.line([(290, 459), (290, 560)], COAX, 7); s.rect(195, 560, 190, 74, "#fff"); s.text(290, 604, "Radio", 22, INK, "middle", True)
    s.line([(120, 420), (70, 420), (70, 470)], "#2e7d32", 3); s.ground(70, 470, "#2e7d32"); s.text(20, 525, "Station\nground", 15, "#2e7d32")
    p = strip(s, 476, 250)
    ys = [q[1] for q in p]
    s.line([(520, ys[0]), (640, ys[0])], RED, 4); fuse(s, 640, ys[0]); s.line([(702, ys[0]), (900, ys[0]), (900, 470)], RED, 4)
    s.text(536, ys[1] + 5, "spare +", 14, GREY)
    # rotary switch
    s.rect(660, 285, 175, 185, "#fff", GREY, 2, 10); s.text(782, 492, "Rotary switch,\n1 pole, 4 positions", 16, INK, "end", True)
    for i, c in ((2, C3), (3, C2), (4, C1)):
        s.line([(520, ys[i]), (700, ys[i])], c, 4); s.circ(706, ys[i], 7, "#fff", c, 3)
    s.circ(706, 420, 7, "#fff", GREY, 3); s.text(690, 446, "OFF", 15, GREY)
    px, py = 795, ys[3] + 16
    s.line([(px, py), (713, ys[4])], INK, 5); s.dot(px, py, INK, 8)
    s.line([(px, py), (px, 540), (850, 540), (850, 580)], BLK, 4)
    s.line([(520, ys[5]), (560, ys[5]), (560, 540), (795, 540)], BLK, 4); s.dot(795, 540, BLK, 6)
    supply(s, 800, 580, 160, 78); s.line([(900, 470), (900, 580)], RED, 4)
    s.text(912, 568, "+", 24, RED, "start", True); s.text(826, 568, "−", 24, BLK, "start", True)
    s.text(568, 562, "common (−)", 15, BLK)
    save(s, "hookup-switch.png")


def fig_controller():
    s = Svg(1000, 590)
    s.rect(20, 60, 180, 235, PALE, INK, 3, 10); s.text(82, 160, "ANTENNA\nSWITCH", 19, INK, "middle", True); s.text(82, 212, "terminal\nblock", 15, GREY, "middle")
    p = strip(s, 156, 96); ys = [q[1] for q in p]
    cx, cw = 440, 170
    s.rect(cx, 90, cw, 330, "#fff", INK, 3, 6); s.text(cx + cw / 2, 118, "ULN2803A", 21, INK, "middle", True); s.text(cx + cw / 2, 140, "driver chip", 15, GREY, "middle")
    chip = {3: (C3, 16, 180), 2: (C2, 17, 230), 1: (C1, 18, 280)}
    for n, (c, pin, y) in chip.items():
        i = {3: 2, 2: 3, 1: 4}[n]; bx = {3: 370, 2: 340, 1: 310}[n]
        s.line([(200, ys[i]), (bx, ys[i]), (bx, y), (cx, y)], c, 4); s.text(cx + 10, y + 6, f"{pin}", 16, INK, "start", True)
        s.line([(cx + cw, y), (760, y)], c, 4); s.text(cx + cw - 10, y + 6, str(n), 16, INK, "end", True); s.text(775, y + 6, f"Output {n}", 17, c, "start", True)
    s.text(cx + 10, 341, "10  COM", 16, INK, "start", True); s.text(cx - 12, 341, "leave open", 15, GREY, "end")
    s.text(cx + cw - 10, 391, "GND  9", 16, INK, "end", True)
    s.rect(760, 90, 215, 330, PALE, INK, 3, 10); s.text(867, 122, "Arduino, ESP32,\nor other controller", 18, INK, "middle", True)
    s.text(775, 391, "GND", 17, INK, "start", True)
    s.line([(200, ys[0]), (255, ys[0]), (255, 40), (300, 40)], RED, 4); fuse(s, 300, 40); s.line([(362, 40), (700, 40), (700, 470)], RED, 4)
    s.line([(200, ys[5]), (230, ys[5]), (230, 450), (650, 450)], BLK, 4); s.line([(cx + cw, 385), (760, 385)], BLK, 4); s.line([(650, 385), (650, 490)], BLK, 4); s.dot(650, 385); s.dot(650, 450)
    supply(s, 600, 490, 160, 76); s.line([(700, 470), (700, 490)], RED, 4); s.text(712, 482, "+", 24, RED, "start", True); s.text(622, 482, "−", 24, BLK, "start", True)
    s.text(30, 510, "The numbers on the chip are its pin numbers.\nAll the grounds must be joined.", 17, INK)
    save(s, "hookup-controller.png")


def relay(s, x, y, on, c):
    """Common on the left, resting contact on top, energised contact below."""
    s.rect(x - 22, y - 62, 150, 124, "#fff", GREY, 2, 8)
    s.circ(x + 90, y - 32, 6, "#fff", INK, 2.5); s.circ(x + 90, y + 32, 6, "#fff", INK, 2.5)
    s.line([(x + 6, y), (x + 84, y + (30 if on else -30))], c, 5); s.circ(x, y, 7, "#fff", INK, 2.5)


def fig_path():
    s = Svg(1000, 610)
    for k, (on, title) in enumerate(((True, "Antenna 1 selected"), (False, "Antenna 1 not selected, or power off"))):
        o = k * 305; c = C1 if on else GREY
        s.text(20, 34 + o, title, 21, C1 if on else INK, "start", True)
        y = 150 + o
        s.circ(70, y, 15, "#ddd"); s.circ(70, y, 5, GOLD); s.text(70, y + 42, "ANT 1", 17, INK, "middle", True)
        s.line([(85, y), (223, y)], c, 6); relay(s, 230, y, on, c); s.text(284, y - 74, "Relay RL3", 16, INK, "middle", True)
        s.line([(326, y - 32), (440, y - 32), (440, y - 60), (850, y - 60)], INK if on else c, 3 if on else 6)
        s.circ(865, y - 60, 15, "#ddd"); s.circ(865, y - 60, 5, GOLD); s.text(890, y - 54, "OUT 1", 17, INK, "start", True)
        yb = y + 32
        s.line([(326, yb), (553, yb)], c if on else INK, 6 if on else 3); relay(s, 560, yb, on, c if on else INK); s.text(614, yb + 84, "Relay RL1", 16, INK, "middle", True)
        s.line([(656, yb - 32), (740, yb - 32), (740, yb - 24)], INK, 3); s.ground(740, yb - 26)
        s.line([(656, yb + 32), (850, yb + 32)], c if on else INK, 6 if on else 3)
        s.circ(865, yb + 32, 15, "#ddd"); s.circ(865, yb + 32, 5, GOLD); s.text(890, yb + 38, "TRX", 17, INK, "start", True)
        if on: s.text(890, yb + 60, "to the radio", 15, GREY)
        else:
            s.text(890, yb + 60, "not connected", 15, GREY); s.text(890, y - 34, "antenna is here", 15, GREY)
    s.line([(20, 300), (980, 300)], "#c9d1d9", 2)
    save(s, "signal-path.png")


# Board outline and points in mm, taken from hardware/ant-sw.kicad_pcb (relay side up)
EDGE = [(0.25, -1.5), (0.25, -83), (9, -83), (11, -85), (17, -85), (19, -83), (69, -83), (83, -69), (83, -19), (85, -17), (85, -11), (83, -9), (83, -0.25), (1.5, -0.25)]
ANT = [(56.02, -15.01), (41.01, -41.01), (15.01, -56.02)]
SCREWS = [(9.12, -9.12), (49.57, -3.84), (41.01, -28.11), (3.84, -49.57)]


def fig_map():
    img = base64.b64encode((ROOT / "images" / "board-top.png").read_bytes()).decode()
    s = Svg(1000, 700); X, Y, W = 215, 60, 570
    s.raw(f'<image href="data:image/png;base64,{img}" x="{X}" y="{Y}" width="{W}" height="{W}"/>')
    # board-top.png is 1000 px wide; scale and offset come from the board outline
    sc, ox, oy = 11.560, 7.3, 992.7
    P = lambda x, y: (X + (ox + x * sc) * W / 1000, Y + (oy + y * sc) * W / 1000)
    def tag(pt, lab, at, c, a):
        s.line([at, pt], c, 2.5); s.circ(*pt, 6, c, "#fff", 2); s.text(at[0] + (6 if a == "start" else -6), at[1] + 6, lab, 17, c, a, True)
    tag(P(*ANT[0]), "ANT 1 jack", (795, 560), C1, "start")
    tag(P(*ANT[1]), "ANT 2 jack", (795, 480), C2, "start")
    tag(P(*ANT[2]), "ANT 3 jack", (205, 330), C3, "end")
    tag(P(2, -8), "TRX: bare copper\nat this corner", (205, 625), RED, "end")
    tag(P(78, -76), "Control terminals\n+  +  3  2  1  −", (795, 90), INK, "start")
    tag(P(81.3, -35.6), "K3 and K4: link\nto a second board", (795, 330), GREY, "start")
    tag(P(13.89, -78.78), "OUT 3", (205, 100), GREY, "end")
    s.text(500, 38, "Relay side (top). The jacks and lights are on the other side.", 18, INK, "middle", True)
    s.text(500, 668, "OUT 1, OUT 2 and OUT 3 are only used with two or more radios.", 17, GREY, "middle")
    save(s, "board-map.png")


def fig_mount():
    s = Svg(1000, 500)
    s.rect(110, 300, 780, 16, "#b0bec5", INK, 2, 0); s.text(120, 340, "Metal front panel", 17, INK, "start", True)
    s.rect(160, 170, 680, 14, "#2c4b3b", INK, 2, 0); s.text(630, 160, "Circuit board", 17, INK, "start", True)
    # jack
    s.rect(330, 316, 180, 12, "#cfd8dc", INK, 2, 0); s.rect(384, 328, 72, 80, "#cfd8dc", INK, 2, 3)
    for i in range(6): s.line([(384, 340 + i * 11), (456, 340 + i * 11)], GREY, 1.5)
    s.rect(400, 262, 40, 54, "#fff", INK, 2, 0); s.rect(412, 214, 16, 90, GOLD, INK, 2, 0)
    s.line([(420, 222), (420, 150)], RED, 6); s.poly([(396, 170), (412, 152), (428, 152), (444, 170)], "#cfd8dc")
    s.text(320, 372, "SO-239 jack", 17, INK, "end", True)
    s.line([(360, 98), (414, 148)], RED, 2); s.text(352, 76, "Heavy solid wire from the jack's\ncenter pin, soldered to the board", 16, RED, "end")
    # screw through flange, panel, spacer, board
    s.rect(484, 146, 12, 190, "#90a4ae", INK, 1.5, 0); s.rect(474, 328, 32, 14, "#90a4ae", INK, 2, 3); s.rect(472, 152, 36, 17, "#90a4ae", INK, 2, 2)
    s.rect(474, 184, 32, 116, "#eceff1", INK, 2, 0); s.rect(484, 184, 12, 116, "#90a4ae", INK, 1, 0)
    s.line([(508, 240), (560, 240)], INK, 2); s.text(566, 232, "Metal spacer: sets the\ngap and grounds the\nboard to the panel", 16)
    s.line([(508, 336), (560, 372)], INK, 2); s.text(566, 378, "M3 jack screw, longer than the\nother three", 16)
    s.text(520, 128, "Nut", 16); s.line([(516, 130), (500, 150)], INK, 2)
    # LED
    s.rect(748, 268, 28, 42, "#ef5350", RED, 2, 12); s.line([(755, 268), (755, 176)], GREY, 3); s.line([(769, 268), (769, 176)], GREY, 3)
    s.text(790, 214, "LED shows\nthrough a\n5.2 mm hole", 16, RED)
    # relay
    s.rect(210, 122, 100, 48, "#263238", INK, 2, 3); s.text(260, 152, "relay", 16, "#fff", "middle")
    s.text(500, 40, "Side view, not to scale", 18, GREY, "middle"); s.text(500, 460, "Outside of the box", 18, GREY, "middle"); s.text(170, 215, "Inside of the box", 16, GREY)
    save(s, "mounting.png")


def rot(p, k):
    x, y = p
    for _ in range(k): x, y = -y, x
    return x, y


def fig_join():
    s = Svg(1000, 560); sc = 2.45
    def board(cx, cy, k, first):
        T = lambda p: (cx + rot(p, k)[0] * sc, cy + rot(p, k)[1] * sc)
        s.poly([T(p) for p in EDGE], "#dfe9e3", INK, 2)
        strips = [([(1.6, -2), (1.6, -18)], GOLD), ([(2, -1.6), (18, -1.6)], GOLD), ([(1.6, -52), (1.6, -82)], "#78909c"), ([(52, -1.6), (82, -1.6)], "#78909c")]
        for pts, c in strips: s.line([T(p) for p in pts], c, 7)
        for i, p in enumerate(ANT): x, y = T(p); s.circ(x, y, 17, "#fff", (C1, C2, C3)[i], 3); s.text(x, y + 6, str(first + i), 17, INK, "middle", True)
        a = T((69, -83)); b = T((83, -69)); s.line([a, b], "#64b5f6", 9)
    cx, cy = 250, 330
    board(cx, cy, 0, 4); board(cx, cy, 3, 1)
    s.circ(cx, cy, 14, RED, "#fff", 2); s.text(cx, 50, "6 antennas: two boards", 20, INK, "middle", True)
    cx2, cy2 = 730, 285
    for k, f in ((3, 1), (0, 4), (1, 7), (2, 10)): board(cx2, cy2, k, f)
    s.circ(cx2, cy2, 14, RED, "#fff", 2); s.text(cx2, 50, "12 antennas: four boards", 20, INK, "middle", True)
    y = 392
    for c, t in ((RED, "One TRX jack, shared by all boards"), (GOLD, "Bridge TRX copper to TRX copper"), ("#78909c", "Bridge ground copper to ground copper"), ("#64b5f6", "Control terminals")):
        s.rect(60, y - 13, 24, 16, c, c, 0, 3); s.text(94, y, t, 17); y += 30
    s.text(60, y + 12, "Seen from the relay side.", 16, GREY)
    save(s, "joining-boards.png")


def fig_six():
    s = Svg(1000, 560)
    for y0, t, base in ((60, "Board A\nantennas 1 to 3", 0), (300, "Board B\nantennas 4 to 6", 3)):
        s.rect(20, y0, 200, 215, PALE, INK, 3, 10); s.text(92, y0 + 95, t, 17, INK, "middle", True)
        p = strip(s, 176, y0 + 30); ys = [q[1] for q in p]
        for i in (2, 3, 4):
            n = base + {2: 3, 3: 2, 4: 1}[i]; c = TERMS[i][1]
            y = ys[i]; s.line([(220, y), (600, y)], c, 4); s.circ(607, y, 7, "#fff", c, 3); s.rect(400, y - 13, 28, 26, "#fff", "#fff", 0); s.text(414, y + 6, str(n), 17, c, "middle", True)
        s.line([(220, ys[0]), (300, ys[0])], RED, 4); s.line([(220, ys[5]), (340, ys[5])], BLK, 4)
        if base: s.line([(300, 90), (300, ys[0])], RED, 4); s.line([(340, 250), (340, 520)], BLK, 4)
    s.dot(300, 90, RED, 6); s.dot(340, 490, BLK, 6)
    s.line([(300, 90), (470, 90)], RED, 4); fuse(s, 470, 90); s.line([(532, 90), (900, 90), (900, 400)], RED, 4)
    s.rect(565, 122, 220, 366, "none", GREY, 2, 10);
    s.circ(607, 278, 7, "#fff", GREY, 3); s.text(622, 284, "OFF", 15, GREY)
    s.line([(740, 278), (614, 218)], INK, 5); s.dot(740, 278, INK, 8); s.line([(740, 278), (740, 520)], BLK, 4)
    s.text(797, 160, "Rotary\nswitch,\n1 pole,\n7 positions", 15, INK, "start", True)
    s.line([(340, 520), (850, 520), (850, 478)], BLK, 4); s.dot(740, 520, BLK, 6)
    supply(s, 815, 400, 160, 78); s.text(912, 392, "+", 24, RED, "start", True); s.text(862, 502, "−", 24, BLK, "start", True)
    save(s, "hookup-six.png")


def fig_two():
    s = Svg(1000, 560)
    for x, n, c in ((150, 1, C1), (250, 2, C2), (350, 3, C3)):
        antenna(s, x, 45, n, c)
        s.line([(x, 93), (x, 165)], COAX, 7)
    for x0, nm in ((90, "Board 1: first choice"), (570, "Board 2: gets what is left")):
        s.rect(x0, 165, 340, 180, PALE, INK, 3, 10); s.text(x0 + 170, 262, nm, 19, INK, "middle", True)
        for i, c in enumerate((C1, C2, C3)):
            x = x0 + 60 + i * 100; s.circ(x, 165, 13, "#ddd", c, 3); s.text(x, 200, f"ANT {i + 1}", 15, INK, "middle", True)
            s.circ(x, 345, 13, "#ddd" if x0 < 500 else "#fff", c, 3); s.text(x, 325, f"OUT {i + 1}", 15, INK, "middle", True)
    for i, c in enumerate((C1, C2, C3)):
        xa = 150 + i * 100; xb = 630 + i * 100; yb = 440 - i * 28; xm = 492 - i * 24; yt = 138 - i * 28
        s.line([(xa, 358), (xa, yb), (xm, yb), (xm, yt), (xb, yt), (xb, 152)], c, 5)
    s.text(530, 40, "RG-142 coax, one per antenna", 16, INK); s.text(800, 380, "Board 2 OUT: not used", 15, GREY, "middle")
    for x0, xt, n in ((90, 90, 1), (570, 570, 2)):
        s.circ(xt, 255, 13, "#ddd"); s.circ(xt, 255, 5, GOLD); s.text(xt + 20, 236, "TRX", 15, INK, "start", True)
        xx = xt - 45; s.line([(xt - 13, 255), (xx, 255), (xx, 485)], COAX, 7); s.rect(xx - 30 if n == 1 else xx, 485, 170, 56, "#fff"); s.text((xx - 30 if n == 1 else xx) + 85, 520, f"Radio {n}", 20, INK, "middle", True)
    save(s, "two-radios.png")


# ---- Build instructions (BUILD.md). Pad positions in mm, from hardware/ant-sw.kicad_pcb ----
BUILD = ROOT / "images" / "build"
DIODES = {  # name: (band end, plain end)
    "D4": ((52.41, -69.59), (59.59, -62.41)), "D5": ((68.59, -52.41), (61.41, -59.59)), "D6": ((70.41, -50.59), (77.59, -43.41)),
    "D7": ((79.76, -52.07), (79.76, -41.91)), "D8": ((68.80, -49.06), (75.98, -41.87)), "D9": ((75.95, -39.37), (75.95, -29.21))}
LEDS = {"D1": ((80.44, -21.55), (77.98, -20.89)), "D2": ((58.88, -58.88), (57.08, -57.08)), "D3": ((21.55, -80.44), (20.89, -77.98))}  # long lead, short lead
RES = {"R1": ((32.51, -80.77), (24.89, -80.77)), "R2": ((64.42, -49.63), (59.03, -55.02)), "R3": ((78.49, -29.01), (75.89, -21.85))}
CAPS = {"C1": ((55.29, -76.05), (58.88, -72.45)), "C2": ((60.88, -70.46), (64.47, -66.87)), "C3": ((70.06, -61.28), (66.47, -64.87)), "C4": ((75.65, -55.69), (72.05, -59.28))}
VARS = {"V1": ((56.1, -69.96), (53.27, -74.2)), "V2": ((61.56, -64.24), (58.73, -68.48)), "V3": ((64.42, -62.8), (67.25, -58.55)), "V4": ((70.01, -57.21), (72.84, -52.97))}
RELAYS = {"RL1": ((42, -10.75), (42, -3.25), (17, -3.25), (17, -10.75)), "RL2": ((33.35, -60.35), (38.65, -65.65), (56.33, -47.97), (51.03, -42.67)), "RL3": ((74.62, -4.97), (67.38, -3.03), (60.91, -27.18), (68.15, -29.12)),
          "RL4": ((24.25, -42), (31.75, -42), (31.75, -17), (24.25, -17)), "RL5": ((3.03, -67.38), (4.97, -74.62), (29.12, -68.15), (27.18, -60.91)), "RL6": ((3.25, -42), (10.75, -42), (10.75, -17), (3.25, -17))}


def art(s, name, x, y, w, h, fade=0.35):
    d = base64.b64encode((ROOT / "docs" / "art" / name).read_bytes()).decode()
    s.raw(f'<image href="data:image/png;base64,{d}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" opacity="{fade}"/>')


def diode(s, a, b, px, body=5.2, dia=2.7):
    """Draw a diode between two points with its band at end a. px = pixels per mm."""
    (x1, y1), (x2, y2) = a, b; ang = math.degrees(math.atan2(y2 - y1, x2 - x1)); L = math.hypot(x2 - x1, y2 - y1); bw, bh = body * px, dia * px; o = (L - bw) / 2
    s.raw(f'<g transform="translate({x1:.1f},{y1:.1f}) rotate({ang:.1f})"><line x1="0" y1="0" x2="{L:.1f}" y2="0" stroke="#9aa5ae" stroke-width="{0.8 * px:.1f}" stroke-linecap="round"/>'
          f'<rect x="{o:.1f}" y="{-bh / 2:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="{px * .3:.1f}" fill="#111" stroke="#fff" stroke-width="1.5"/><rect x="{o + bw * .1:.1f}" y="{-bh / 2:.1f}" width="{bw * .16:.1f}" height="{bh:.1f}" fill="#f4f6f8"/></g>')


def badge(s, x, y, polar):
    s.rect(x, y, 214, 30, RED if polar else "#2e7d32", "none", 0, 15); s.text(x + 107, y + 21, "HAS A DIRECTION" if polar else "Either way around", 16, "#fff", "middle", True)


def fig_parts():
    s = Svg(1000, 700)
    names = [("Diode, 1N4007", "D4 to D9", "6", True), ("LED, red 5 mm", "D1 to D3", "3", True), ("Resistor, 1.2 k", "R1 to R3", "3", False), ("Capacitor, 4700 pF", "C1 to C4", "4", False),
             ("Varistor, 22 V", "V1 to V4", "4", False), ("Relay, 12 V", "RL1 to RL6", "6", None), ("Screw terminal", "K1 and K2", "2", None), ("SO-239 jack", "ANT 1 to 3, TRX", "4", None)]
    for i, (n, ref, q, pol) in enumerate(names):
        x, y = 8 + (i % 4) * 248, 10 + (i // 4) * 345; s.rect(x, y, 240, 330, "#fff", RED if pol else "#c9d1d9", 4 if pol else 2, 10)
        cx = x + 120; s.text(cx, y + 34, n, 20, INK, "middle", True); s.text(cx, y + 58, f"{ref}   (need {q})", 16, GREY, "middle"); cy = y + 150
        if i == 0: diode(s, (cx - 100, cy), (cx + 100, cy), 19); s.text(cx - 36, cy + 58, "band", 16, RED, "middle", True); s.line([(cx - 36, cy + 42), (cx - 36, cy + 30)], RED, 2)
        elif i == 1:
            s.raw(f'<path d="M{cx-26} {cy-10} v-26 a26 26 0 0 1 52 0 v26 z" fill="#ef5350" stroke="{RED}" stroke-width="2"/>'); s.rect(cx - 31, cy - 12, 57, 10, "#ef5350", RED, 2, 1)
            s.line([(cx - 10, cy), (cx - 10, cy + 45)], "#7b8790", 5); s.line([(cx + 10, cy), (cx + 10, cy + 72)], "#7b8790", 5); s.text(cx - 18, cy + 48, "short", 16, INK, "end"); s.text(cx + 20, cy + 74, "long (+)", 16, RED, "start", True)
        elif i == 2:
            s.line([(cx - 100, cy), (cx + 100, cy)], "#9aa5ae", 6); s.rect(cx - 55, cy - 18, 110, 36, "#e8d3a8", INK, 1.5, 12)
            for j, c in enumerate(("#6d3b16", "#d32f2f", "#d32f2f")): s.rect(cx - 38 + j * 21, cy - 18, 10, 36, c, "none", 0, 0)
            s.rect(cx + 34, cy - 18, 8, 36, "#c9a227", "none", 0, 0); s.text(cx, cy + 52, "brown, red, red, gold", 16, INK, "middle")
        elif i == 3: s.line([(cx - 20, cy), (cx - 20, cy + 60)], "#9aa5ae", 5); s.line([(cx + 20, cy), (cx + 20, cy + 60)], "#9aa5ae", 5); s.rect(cx - 32, cy - 42, 64, 50, "#d9a441", INK, 2, 14); s.text(cx, cy - 11, "472", 19, INK, "middle", True)
        elif i == 4: s.line([(cx - 20, cy), (cx - 20, cy + 66)], "#9aa5ae", 5); s.line([(cx + 20, cy), (cx + 20, cy + 66)], "#9aa5ae", 5); s.circ(cx, cy - 14, 44, "#2f6fb5"); s.text(cx, cy - 16, "07D", 17, "#fff", "middle", True); s.text(cx, cy + 4, "220K", 17, "#fff", "middle", True)
        elif i == 5:
            s.rect(cx - 90, cy - 45, 180, 85, "#263238", INK, 2, 4); s.text(cx, cy - 8, "RT314012", 19, "#fff", "middle", True); s.text(cx, cy + 16, "12 VDC", 16, "#fff", "middle")
            for d in (-80, 15, 47, 80): s.line([(cx + d, cy + 41), (cx + d, cy + 58)], "#9aa5ae", 5)
        elif i == 6:
            s.rect(cx - 75, cy - 40, 150, 80, "#66a5dd", INK, 2, 3)
            for d in (-50, 0, 50): s.circ(cx + d, cy - 16, 13, "#cfd8dc"); s.line([(cx + d - 8, cy - 16), (cx + d + 8, cy - 16)], INK, 3); s.rect(cx + d - 14, cy + 8, 28, 24, "#1b1f24", INK, 1, 2)
            s.text(cx, cy + 62, "wire openings", 16, INK, "middle")
        else:
            s.rect(cx - 55, cy - 55, 110, 110, "#cfd8dc", INK, 2, 6); s.circ(cx, cy, 36, "#eceff1", INK, 3); s.circ(cx, cy, 24, "#fff", INK, 1.5); s.circ(cx, cy, 8, GOLD, INK, 1.5)
            for dx in (-42, 42):
                for dy in (-42, 42): s.circ(cx + dx, cy + dy, 6, "#fff", INK, 1.5)
        if pol is None: s.text(cx, y + 292, {5: "Fits only one way", 6: "Openings face board edge", 7: "Mounts on the panel"}[i], 17, INK, "middle", True)
        else: badge(s, x + 13, y + 272, pol)
    save(s, "../build/parts.png")


def fig_polarity():
    s = Svg(1000, 480)
    s.text(250, 34, "Diode", 24, INK, "middle", True); s.text(750, 34, "LED", 24, INK, "middle", True); s.line([(500, 15), (500, 465)], "#c9d1d9", 2)
    s.text(40, 82, "The part", 17, GREY, "start", True); diode(s, (110, 130), (390, 130), 27)
    s.line([(150, 192), (178, 172)], RED, 2.5); s.text(40, 212, "Band end", 19, RED, "start", True); s.text(300, 212, "Plain end", 18, INK)
    s.text(40, 266, "The board", 17, GREY, "start", True); s.rect(96, 306, 28, 28, GOLD, RED, 4, 0); s.circ(110, 320, 6, "#fff", INK, 1); s.circ(390, 320, 15, GOLD, GOLD, 0); s.circ(390, 320, 6, "#fff", INK, 1)
    s.line([(126, 320), (180, 320)], INK, 3); s.line([(320, 320), (373, 320)], INK, 3); s.rect(180, 288, 140, 64, "#fff", INK, 3, 0); s.line([(196, 288), (196, 352)], INK, 3); s.line([(205, 288), (205, 352)], INK, 3)
    s.text(40, 392, "Square pad and\ndouble line", 19, RED, "start", True); s.text(300, 392, "Round pad", 18, INK)
    s.text(250, 456, "Band goes to the square pad", 21, RED, "middle", True)
    # LED
    s.text(530, 82, "The part", 17, GREY, "start", True); x, y = 640, 150
    s.raw(f'<path d="M{x-34} {y} v-24 a34 34 0 0 1 68 0 v24 z" fill="#ef5350" stroke="{RED}" stroke-width="2"/>'); s.rect(x - 34, y, 76, 12, "#ef5350", RED, 2, 1)
    s.line([(x - 13, y + 13), (x - 13, y + 62)], "#7b8790", 6); s.line([(x + 13, y + 13), (x + 13, y + 96)], "#7b8790", 6)
    s.text(x - 24, y + 62, "short", 17, INK, "end"); s.text(x + 24, y + 96, "long = +", 19, RED, "start", True); s.text(x - 44, y + 8, "flat", 17, INK, "end")
    s.text(765, 82, "From below", 17, GREY, "start", True); bx, by, r = 850, 150, 44
    def led(cx, cy, r, fill):
        h = r * .80; w = (r * r - h * h) ** .5; s.raw(f'<path d="M{cx-h:.1f} {cy-w:.1f} A{r} {r} 0 1 1 {cx-h:.1f} {cy+w:.1f} Z" fill="{fill}" stroke="{INK}" stroke-width="3"/>')
    led(bx, by, r, "#ffd6d3"); s.circ(bx - 16, by, 6, "#7b8790"); s.circ(bx + 16, by, 6, "#7b8790"); s.text(bx + 16, by - 14, "+", 22, RED, "middle", True); s.text(bx - 48, by + 62, "flat side", 16, INK, "middle"); s.line([(bx - 42, by + 45), (bx - 37, by + 28)], INK, 2)
    s.text(530, 296, "The board (back)", 17, GREY, "start", True); led(750, 340, 46, "#fff"); s.circ(733, 340, 12, GOLD, GOLD, 0); s.circ(733, 340, 5, "#fff", INK, 1); s.circ(767, 340, 12, GOLD, GOLD, 0); s.circ(767, 340, 5, "#fff", INK, 1)
    s.text(700, 334, "Flat side:", 17, INK, "end"); s.text(700, 356, "short lead", 17, INK, "end"); s.text(805, 334, "Round side:", 19, RED, "start", True); s.text(805, 358, "long lead (+)", 19, RED, "start", True)
    s.text(750, 456, "Long lead goes nearer the board edge", 21, RED, "middle", True)
    save(s, "../build/polarity.png")


def fig_place():
    s = Svg(1000, 720); X, Y, W = 20, 20, 680; k = W / 86; art(s, "top.png", X, Y, W, W * 86.2 / 86, .5); P = lambda p: (X + (p[0] + .4) * k, Y + (p[1] + 85.8) * k)
    CR, CD, CC, CV, CK, CL = "#8e44ad", RED, "#d35400", "#1565c0", "#00838f", "#37474f"
    def lab(pts, t, sz=15, dx=0, dy=0): x = sum(p[0] for p in pts) / len(pts) + dx; y = sum(p[1] for p in pts) / len(pts) + dy; s.text(x, y + sz * .36, t, sz, "#fff", "middle", True)
    for n, q in RELAYS.items():
        c = [P(p) for p in q]; mx, my = sum(p[0] for p in c) / 4, sum(p[1] for p in c) / 4; f = [(mx + (x - mx) * 1.12, my + (y - my) * 1.12) for x, y in c]; s.poly(f, CL, "#fff", 2); lab(c, n, 18)
    for a, b in (((62.16, -79.84), (69.23, -72.77)), ((72.77, -69.23), (79.84, -62.16))): s.line([P(a), P(b)], "#fff", 47); s.line([P(a), P(b)], CK, 43)
    lab([P((62.16, -79.84)), P((69.23, -72.77))], "K1", 18); lab([P((72.77, -69.23)), P((79.84, -62.16))], "K2", 18)
    for d, c, w in ((RES, CR, 20), (CAPS, CC, 16), (VARS, CV, 16), (DIODES, CD, 20)):
        for n, (a, b) in d.items():
            s.line([P(a), P(b)], "#fff", w + 3); s.line([P(a), P(b)], c, w); lab([P(a), P(b)], n, 13)
            if d is DIODES:  # white stripe at the band end
                (x, y1), (x2, y2) = P(a), P(b); L = math.hypot(x2 - x, y2 - y1); ux, uy = (x2 - x) / L, (y2 - y1) / L
                s.line([(x + 6 * ux - 8 * uy, y1 + 6 * uy + 8 * ux), (x + 6 * ux + 8 * uy, y1 + 6 * uy - 8 * ux)], "#fff", 5)
    y = 70; s.text(725, 40, "Solder in this order", 21, INK, "start", True)
    for i, (c, a, b) in enumerate(((CR, "R1 to R3", "resistors"), (CD, "D4 to D9", "diodes: band direction!"), (CC, "C1 to C4", "capacitors"), (CV, "V1 to V4", "varistors"), (CK, "K1 and K2", "screw terminals"), (CL, "RL1 to RL6", "relays"), (RED, "D1 to D3", "LEDs: on the back, last"))):
        s.circ(745, y + 24, 17, c, c, 0); s.text(745, y + 30, str(i + 1), 18, "#fff", "middle", True); s.text(775, y + 20, a, 18, INK, "start", True); s.text(775, y + 42, b, 16, RED if "!" in b or "LED" in b else GREY, "start"); y += 62
    s.text(725, y + 40, "Relay side (top)", 18, INK, "start", True); s.text(725, y + 65, "White stripe on D4 to D9\n= band end.\nLeave K3, K4 and the\nRJ12 position empty.", 16, GREY)
    save(s, "../build/placement.png")


def fig_diodes():
    s = Svg(1000, 860); k = 13.6; X, Y = 238, 50; art(s, "top-corner.png", X, Y, 38.5 * k, 57.6 * k, .35); P = lambda p: (X + (p[0] - 47) * k, Y + (p[1] + 85.6) * k)
    s.text(500, 30, "Relay side, top right corner of the board", 18, GREY, "middle")
    for n, (a, b) in DIODES.items(): diode(s, P(a), P(b), k)
    for (a, _), _n in ((v, k_) for k_, v in DIODES.items()): x, y = P(a); s.raw(f'<rect x="{x-13:.1f}" y="{y-13:.1f}" width="26" height="26" fill="none" stroke="{RED}" stroke-width="4"/>')
    def call(n, t, at, end):
        a, b = DIODES[n]; m = P(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)); s.line([at, m], INK, 2.5); s.circ(*m, 5, "#fff", INK, 2); s.text(at[0] + (8 if end == "start" else -8), at[1] - 4, n, 22, INK, end, True); s.text(at[0] + (8 if end == "start" else -8), at[1] + 18, t, 16, RED, end, True)
    call("D4", "band up, to the left", (205, 230), "end"); call("D5", "band DOWN, to the right", (205, 420), "end"); call("D8", "band up, to the left", (205, 590), "end")
    call("D6", "band up, to the left", (790, 610), "start"); call("D7", "band at the top", (790, 480), "start"); call("D9", "band at the top", (790, 745), "start")
    s.text(197, 462, "Opposite to\nall the others!", 16, RED, "end", True)
    s.text(197, 632, "D6 and D8 are close\ntogether. Lift one\nto fit.", 15, GREY, "end"); s.rect(22, 740, 26, 26, "none", RED, 4, 0); s.text(58, 759, "square pad:\nband goes here", 16, INK)
    save(s, "../build/diodes.png")


def fig_leds():
    s = Svg(1000, 660); X, Y, W = 210, 50, 580; k = W / 86; art(s, "bottom.png", X, Y, W, W * 86.2 / 86, .4); P = lambda p: (X + (85.6 - p[0]) * k, Y + (p[1] + 85.8) * k)
    s.text(500, 30, "Back of the board (the side with TRX printed in the corner)", 18, GREY, "middle")
    for n, (lo, sh) in LEDS.items():
        a, b = P(lo), P(sh); cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; ang = math.degrees(math.atan2(a[1] - b[1], a[0] - b[0])); r = 22; h = r * .8; w = (r * r - h * h) ** .5
        s.raw(f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({ang:.1f})"><path d="M{-h:.1f} {-w:.1f} A{r} {r} 0 1 1 {-h:.1f} {w:.1f} Z" fill="#ef5350" stroke="#fff" stroke-width="2.5"/></g>')
        s.circ(*a, 5, "#fff", INK, 1.5); s.circ(*b, 4, INK, INK, 0)
    def call(n, at, end, lines):
        a = P(LEDS[n][0]); s.line([at, a], RED, 2.5); s.circ(*a, 5, "#fff", RED, 2); x = at[0] + (8 if end == "start" else -8); s.text(x, at[1], n, 22, INK, end, True); s.text(x, at[1] + 22, lines, 16, RED, end, True)
    call("D1", (185, 470), "end", "long lead toward\nthe left edge"); call("D2", (185, 190), "end", "long lead toward\nthe cut corner"); call("D3", (815, 90), "start", "long lead toward\nthe top edge")
    s.circ(822, 420, 6, "#fff", RED, 2); s.text(838, 426, "long lead (+)", 16); s.circ(822, 450, 5, INK, INK, 0); s.text(838, 456, "short lead,\nflat side", 16)
    save(s, "../build/leds.png")


def fig_wireless():
    s = Svg(1000, 620)
    s.text(150, 34, "IN THE SHACK", 20, GREY, "middle", True); s.text(720, 34, "AT THE ANTENNAS (metal box)", 20, GREY, "middle", True); s.line([(330, 20), (330, 600)], "#c9d1d9", 2, "8 8")
    s.rect(60, 60, 180, 80, "#fff", INK, 3); s.text(150, 108, "Radio, 100 W max", 18, INK, "middle", True)
    s.line([(150, 140), (150, 210)], COAX, 7); s.text(166, 182, "RF only", 16, COAX)
    s.rect(40, 210, 220, 150, PALE, INK, 3, 10); s.text(150, 290, "SHACK END", 21, INK, "middle", True); s.text(150, 314, "bias tee parts only", 15, GREY, "middle"); s.text(150, 236, "RF OUT", 15, INK, "middle", True); s.text(252, 256, "COAX", 15, INK, "end", True); s.text(150, 350, "12V IN/OUT", 15, INK, "middle", True)
    s.line([(150, 360), (150, 395)], RED, 5); s.rect(134, 395, 32, 50, "#fff", RED, 2.5, 4); s.text(178, 426, "1 A fuse", 16, RED, "start", True); s.line([(150, 445), (150, 480)], RED, 5); s.rect(70, 480, 160, 70, PALE); s.text(150, 521, "12 to 13.8 V DC", 17, INK, "middle", True)
    s.line([(260, 262), (430, 262)], COAX, 9); s.line([(260, 262), (430, 262)], RED, 2.5); s.text(338, 214, "One coax:", 16, COAX, "start", True); s.text(338, 236, "RF + 12 V", 16, RED, "start", True)
    s.rect(430, 210, 230, 200, PALE, INK, 3, 10); s.text(545, 300, "SWITCH END", 21, INK, "middle", True); s.text(545, 324, "full board, ESP32", 15, GREY, "middle"); s.text(438, 256, "COAX", 15, INK, "start", True); s.text(652, 256, "RF OUT", 15, INK, "end", True)
    s.line([(660, 262), (790, 262)], COAX, 7); s.text(725, 246, "RF only", 15, COAX, "middle")
    s.rect(790, 210, 190, 200, "#dfe9e3", INK, 3, 10); s.text(885, 316, "ANTENNA", 20, INK, "middle", True); s.text(885, 340, "SWITCH", 20, INK, "middle", True); s.text(798, 256, "TRX", 15, INK, "start", True)
    for i, (x, c) in enumerate(((825, C1), (885, C2), (945, C3))): s.line([(x, 210), (x, 100)], c, 4); s.line([(x - 14, 100), (x, 118), (x + 14, 100)], c, 4); s.text(x, 88, str(i + 1), 18, c, "middle", True)
    for i, (t_, c) in enumerate((("+", RED), ("3", C3), ("2", C2), ("1", C1), ("\u2212", BLK))):
        x1, x2, y = 500 + i * 26, 940 - i * 26, 520 - i * 17; s.line([(x1, 410), (x1, y), (x2, y), (x2, 410)], c, 3.5); s.text(x1, 402, t_, 17, c, "middle", True); s.text(x2, 402, t_, 17, c, "middle", True)
    s.text(720, 550, "5 control wires: connect each mark to the same mark", 16, INK, "middle")
    s.line([(590, 210), (590, 130)], "#0277bd", 4); s.circ(590, 124, 6, "#0277bd", "#0277bd")
    for r in (18, 32, 46): s.raw(f'<path d="M{590 - r * .7:.1f} {124 - r * .7:.1f} A{r} {r} 0 0 1 {590 + r * .7:.1f} {124 - r * .7:.1f}" fill="none" stroke="#0277bd" stroke-width="3"/>')
    s.text(500, 112, "WiFi antenna\noutside the box", 16, "#0277bd", "end")
    save(s, "../../wireless-remote/images/hookup.png")


# ---- Wireless Remote build guide. Part outlines in mm, from wireless-remote/hardware ----
WR = {"C1": (33.2, 5.6, 37.8, 8.9), "C2": (33.2, 10.1, 37.8, 13.4), "C3": (33.2, 14.6, 37.8, 17.9), "C4": (33.2, 19.1, 37.8, 22.4), "C5": (36.7, 43.0, 39.3, 48.0), "C6": (32.5, 43.0, 35.1, 48.0),
      "C7": (30.5, 55.0, 40.5, 65.0), "C8": (14.0, 31.0, 16.6, 36.0), "C9": (29.0, 32.5, 34.2, 37.5), "C10": (36.3, 33.0, 38.9, 38.0), "C11": (70.2, 28.0, 72.8, 33.2), "C12": (77.6, 39.1, 82.7, 41.7),
      "C13": (71.6, 13.2, 76.7, 15.8), "C14": (70.4, 35.0, 75.6, 40.2), "D1": (18.8, 52.8, 29.0, 55.6), "D2": (10.0, 59.7, 22.8, 63.3), "D3": (87.4, 63.2, 92.9, 69.2), "D4": (93.9, 63.2, 99.4, 69.2),
      "F1": (14.9, 40.3, 18.1, 50.8), "J3": (10.0, 70.2, 20.0, 79.3), "J4": (83.5, 4.6, 99.8, 16.8), "J5": (25.0, 70.2, 55.0, 79.3), "J6": (57.0, 70.2, 87.1, 79.3), "L1": (44.5, 30.5, 69.4, 55.5),
      "L2": (20.7, 38.2, 30.3, 47.8), "R1": (33.3, 27.0, 46.1, 30.2), "R2": (41.8, 57.9, 52.1, 60.5), "R3": (71.6, 2.7, 81.9, 5.3), "R4": (41.8, 61.1, 52.1, 63.7), "R5": (41.8, 64.3, 52.1, 66.9),
      "R6": (73.2, 43.8, 75.8, 54.0), "R7": (76.4, 43.8, 79.0, 54.0), "R8": (79.6, 43.8, 82.2, 54.0), "R9": (82.8, 43.8, 85.4, 54.0), "R10": (86.0, 43.8, 88.6, 54.0), "R11": (54.2, 61.1, 64.4, 63.7),
      "R12": (71.6, 6.2, 81.9, 8.8), "R13": (71.6, 9.7, 81.9, 12.3), "R14": (54.2, 57.9, 64.4, 60.5), "R15": (71.6, 16.7, 81.9, 19.3), "SW1": (91.1, 46.4, 97.2, 52.5), "SW2": (91.1, 55.6, 97.2, 61.7),
      "U1": (77.9, 21.5, 96.1, 36.0), "U2": (17.5, 30.8, 27.6, 35.3), "U3": (65.7, 59.1, 86.1, 65.5)}
WR_STEPS = [("#5e35b1", "Surface-mount", "U1  C1 C2 C3 C4"), ("#8e5a2b", "Resistors", "R1 to R15"), (RED, "Diodes", "D1  D2"), ("#d35400", "Small capacitors", "C5 C6 C8 C10 C11 C12 C13"),
            ("#1565c0", "Chip, buttons, fuse", "U3  SW1 SW2  F1"), ("#00838f", "Connectors", "J3 J4 J5 J6"), ("#37474f", "Tall parts", "C7 C9 C14  L2  U2"), ("#2e7d32", "Choke", "L1"), ("#ad1457", "LEDs", "D3  D4")]


def wr_board(s, X, Y, k, fit, steps):
    art(s, "wireless-top.png", X, Y, 100 * k, 80 * k, .55)
    for i, (c, _, names) in enumerate(steps):
        parts = {f"R{n}" for n in range(1, 16)} if "to R15" in names else set(names.split())
        for n in sorted(parts & fit):
            x1, y1, x2, y2 = WR[n]; x, y, w, h = X + x1 * k, Y + y1 * k, (x2 - x1) * k, (y2 - y1) * k; mx, my = x + w / 2, y + h / 2
            if n == "L1":
                s.circ(mx, my, w / 2, "none", "#fff", 28); s.circ(mx, my, w / 2 - 6, "none", c, 24); s.text(mx, my + 6, "L1", 17, INK, "middle", True); continue
            if n in ("C7", "C9", "C14", "L2", "D3", "D4"): s.circ(mx, my, w / 2, c, "#fff", 2)
            else: s.rect(round(x, 1), round(y, 1), round(w, 1), round(h, 1), c, "#fff", 1.5, 3)
            tall = h > w * 1.8; sz = 12 if min(w, h) < 24 else 16
            if tall: s.raw(f'<text transform="translate({mx + sz * .36:.1f},{my:.1f}) rotate(-90)" font-size="{sz}" fill="#fff" text-anchor="middle" font-weight="700">{n}</text>')
            else: s.text(mx, my + sz * .36, n, sz, "#fff", "middle", True)
    white = lambda x1, y1, x2, y2: s.line([(X + x1 * k, Y + y1 * k), (X + x2 * k, Y + y2 * k)], "#fff", 5)
    if "D1" in fit: white(27.3, 53, 27.3, 55.4)
    if "D2" in fit: white(12.2, 60, 12.2, 63)
    plus = lambda x, y: (s.circ(X + x * k, Y + y * k, 8, "#fff", RED, 2), s.text(X + x * k, Y + y * k + 6, "+", 17, RED, "middle", True))
    if "C7" in fit: plus(31.6, 57.2); plus(29.3, 33.1); plus(70.8, 35.6); plus(91.9, 64.6); plus(98.3, 64.6); s.circ(X + 85.4 * k, Y + 62.3 * k, 6, "#fff", "#fff", 0); s.line([(X + 17.9 * k, Y + 31.1 * k), (X + 27.2 * k, Y + 31.1 * k)], "#fff", 4); s.circ(X + 91.9 * k, Y + 24.5 * k, 8, GOLD, "#fff", 2)


def fig_wr_switch():
    s = Svg(1000, 800); k = 7; X, Y = 14, 40
    s.text(364, 28, "SWITCH END: fit every part", 21, INK, "middle", True); wr_board(s, X, Y, k, set(WR), WR_STEPS)
    y = 60
    for i, (c, a, b) in enumerate(WR_STEPS):
        s.circ(748, y, 16, c, c, 0); s.text(748, y + 6, str(i + 1), 17, "#fff", "middle", True); s.text(774, y - 2, a, 17, INK, "start", True); s.text(774, y + 18, b, 14, GREY); y += 57
    s.text(730, y + 10, "Leave J7 empty.", 16, INK, "start", True)
    for i, tx in enumerate(("Marks on the picture", "White stripe on D1, D2: band", "+ : long lead", "White dot on U3: notch end", "White bar on U2: metal tab side", "Gold dot on U1: antenna socket")): s.text((14, 14, 270, 380, 14, 380)[i], (640, 668, 668, 668, 696, 696)[i], tx, 16, INK if i == 0 else GREY, "start", i == 0)
    save(s, "../../wireless-remote/images/build-switch-end.png")


def fig_wr_shack():
    s = Svg(1000, 660); k = 7; X, Y = 14, 40; fit = {"C1", "C2", "C3", "C4", "C5", "C6", "R1", "L1", "L2", "F1", "D2", "J3"}
    s.text(364, 28, "SHACK END: fit only the colored parts", 21, INK, "middle", True); wr_board(s, X, Y, k, fit, WR_STEPS)
    s.text(730, 70, "Fit these 12 parts", 19, INK, "start", True)
    for i, l in enumerate(("C1 C2 C3 C4", "R1", "D2 (watch the band)", "C5 C6", "F1", "J3", "L2", "L1")): s.text(748, 102 + i * 28, l, 17)
    s.text(730, 340, "and the two SO-239 jacks.", 17); s.text(730, 400, "Leave everything else\nempty, including D1.", 18, RED, "start", True)
    s.text(730, 510, "White stripe on D2 = band.", 15, GREY)
    save(s, "../../wireless-remote/images/build-shack-end.png")


def fig_wr_polarity():
    s = Svg(1000, 640); names = [("Diodes", "D1, D2"), ("LEDs", "D3 green, D4 red"), ("Big capacitors", "C7, C9, C14"), ("Driver chip", "U3"), ("Regulator", "U2"), ("WiFi module", "U1")]
    foot = ["Band to the square pad, marked K", "Long lead to the ROUND pad", "Long lead to the + mark", "Notch toward the LEDs", "Metal tab toward the coax jacks", "Socket at the top right corner"]
    for i, ((n, r), ft) in enumerate(zip(names, foot)):
        x, y = 8 + (i % 3) * 331, 8 + (i // 3) * 316; s.rect(x, y, 322, 306, "#fff", RED, 3, 10); cx, cy = x + 161, y + 158
        s.text(cx, y + 34, n, 21, INK, "middle", True); s.text(cx, y + 58, r, 16, GREY, "middle"); s.text(cx, y + 288, ft, 17, RED, "middle", True)
        if i == 0:
            diode(s, (cx - 110, cy - 25), (cx + 110, cy - 25), 21); s.rect(cx - 124, cy + 36, 28, 28, GOLD, RED, 4, 0); s.circ(cx - 110, cy + 50, 6, "#fff", INK, 1); s.circ(cx + 110, cy + 50, 14, GOLD, GOLD, 0); s.circ(cx + 110, cy + 50, 6, "#fff", INK, 1); s.text(cx - 110, cy + 92, "K", 20, RED, "middle", True); s.line([(cx - 94, cy + 50), (cx - 50, cy + 50)], INK, 2.5); s.line([(cx + 50, cy + 50), (cx + 94, cy + 50)], INK, 2.5); s.rect(cx - 50, cy + 30, 100, 40, "#fff", INK, 2.5, 0); s.line([(cx - 38, cy + 30), (cx - 38, cy + 70)], INK, 6)
        elif i == 1:
            a = cx - 70; s.raw(f'<path d="M{a-30} {cy-10} v-26 a30 30 0 0 1 60 0 v26 z" fill="#ef5350" stroke="{RED}" stroke-width="2"/>'); s.rect(a - 36, cy - 12, 66, 11, "#ef5350", RED, 2, 1); s.line([(a - 12, cy), (a - 12, cy + 44)], "#7b8790", 6); s.line([(a + 12, cy), (a + 12, cy + 74)], "#7b8790", 6); s.text(a - 22, cy + 46, "short", 16, INK, "end"); s.text(a + 22, cy + 78, "long", 17, RED, "start", True)
            r = 46; bx = cx + 85; h = r * .8; w = (r * r - h * h) ** .5; s.raw(f'<path d="M{bx-h:.1f} {cy-w:.1f} A{r} {r} 0 1 1 {bx-h:.1f} {cy+w:.1f} Z" fill="#fff" stroke="{INK}" stroke-width="3"/>'); s.rect(bx - 29, cy - 12, 24, 24, GOLD, INK, 1.5, 0); s.circ(bx - 17, cy, 5, "#fff", INK, 1); s.circ(bx + 17, cy, 13, GOLD, RED, 4); s.circ(bx + 17, cy, 5, "#fff", INK, 1); s.text(bx, cy + 74, "on the board", 15, GREY, "middle")
        elif i == 2:
            a = cx - 60; s.rect(a - 34, cy - 70, 68, 90, "#1e4e8c", INK, 2, 6); s.rect(a - 34, cy - 70, 18, 90, "#dfe6ee", INK, 1, 3); s.text(a - 25, cy - 18, "\u2212", 20, INK, "middle", True); s.line([(a - 14, cy + 20), (a - 14, cy + 58)], "#7b8790", 6); s.line([(a + 14, cy + 20), (a + 14, cy + 84)], "#7b8790", 6); s.text(a - 24, cy + 58, "short", 16, INK, "end"); s.text(a + 24, cy + 86, "long (+)", 17, RED, "start", True); s.text(cx + 10, cy - 44, "The stripe marks", 16); s.text(cx + 10, cy - 22, "the minus side.", 16)
        elif i == 3:
            s.rect(cx - 95, cy - 38, 190, 76, "#263238", INK, 2, 4); s.circ(cx + 95, cy, 14, "#fff", INK, 2); s.rect(cx + 97, cy - 20, 20, 40, "#fff", "#fff", 0, 0); s.line([(cx + 95, cy - 38), (cx + 95, cy - 14)], INK, 2); s.line([(cx + 95, cy + 14), (cx + 95, cy + 38)], INK, 2); s.text(cx - 10, cy + 6, "ULN2003AN", 18, "#fff", "middle", True)
            for d in range(8):
                for q in (-1, 1): s.rect(cx - 86 + d * 23, cy + (40 if q > 0 else -54), 10, 14, "#9aa5ae", INK, 1, 1)
            s.text(cx + 148, cy - 26, "notch", 16, RED, "end", True); s.text(cx + 84, cy - 64, "pin 1", 15, GREY, "middle")
        elif i == 4:
            s.rect(cx - 50, cy - 74, 100, 34, "#b0bec5", INK, 2, 3); s.circ(cx, cy - 57, 10, "#fff", INK, 2); s.rect(cx - 50, cy - 40, 100, 66, "#263238", INK, 2, 3); s.text(cx, cy - 2, "LM2937", 17, "#fff", "middle", True)
            for d in (-30, 0, 30): s.line([(cx + d, cy + 26), (cx + d, cy + 78)], "#9aa5ae", 7)
            s.text(cx + 60, cy - 52, "metal tab", 16, RED, "start", True); s.text(cx - 34, cy + 100, "12 V", 14, GREY, "middle"); s.text(cx + 36, cy + 100, "3.3 V", 14, GREY, "middle")
        else:
            s.rect(cx - 95, cy - 66, 190, 140, "#37474f", INK, 2, 3); s.rect(cx - 82, cy - 54, 164, 116, "#b0bec5", GREY, 1.5, 3); s.rect(cx + 34, cy - 54, 48, 36, "#37474f", "#37474f", 0, 0); s.circ(cx + 60, cy - 38, 11, GOLD, INK, 2)
            for d in range(9): s.rect(cx - 99, cy - 60 + d * 14.5, 9, 8, GOLD, INK, .5, 0); s.rect(cx + 90, cy - 60 + d * 14.5, 9, 8, GOLD, INK, .5, 0)
            s.text(cx - 8, cy + 24, "ESP32-C3", 18, INK, "middle", True)
    save(s, "../../wireless-remote/images/polarity.png")


def fig_wr_choke():
    s = Svg(1000, 520); cx, cy, ro, ri = 330, 265, 150, 92
    s.circ(cx, cy, ro, "#455a64", INK, 2); s.circ(cx, cy, ri, "#fff", INK, 2); N = 16; a0, a1 = 100, 350  # degrees, clockwise from the left
    P = lambda r, d: (cx - r * math.cos(math.radians(d)), cy - r * math.sin(math.radians(d)))
    st = (a1 - a0) / (N - 1)
    for i in range(N):
        d = a0 + i * st; s.line([P(ri - 9, d), P(ro + 9, d)], "#d35400", 9); x, y = P(ri - 26, d); s.text(x, y + 5, str(i + 1), 14, INK, "middle", True)
    s.line([P(ro + 9, a0), (cx, 60), (cx, 38)], "#d35400", 7); s.line([P(ro + 9, a1), (cx - 215, cy), (cx - 235, cy)], "#d35400", 7)
    s.circ(cx, 34, 13, GOLD, INK, 2); s.circ(cx - 240, cy, 13, GOLD, INK, 2); s.text(cx + 24, 40, "Start: top pad", 18, INK, "start", True); s.text(cx - 190, cy - 34, "End: left pad", 18, INK, "end", True)
    s.circ(cx, cy, 24, "#eceff1", INK, 2); s.text(cx, cy + 5, "nylon", 14, INK, "middle")
    s.text(600, 230, "Count the wires inside the hole.", 19, INK, "start", True); s.text(600, 258, "There must be 16.", 19, RED, "start", True)
    s.text(600, 296, "Keep the turns side by side and never\ncrossing. Leave the gap between the two\nends, at the top left.", 17, GREY)
    save(s, "../../wireless-remote/images/choke.png")


def fig_wr_wiring():
    s = Svg(1000, 830); k = 4.6; WX, WY, SX, SY = 520, 40, 44, 402
    art(s, "wireless-top.png", WX, WY, 100 * k, 80 * k, .3); art(s, "top.png", SX, SY, 86 * k, 86.2 * k, .3)
    w = lambda x, y: (WX + x * k, WY + y * k); q = lambda x, y: (SX + (x + .4) * k, SY + (y + 85.8) * k)
    for name, xw, sw, c in (("+", 27.5, (62.16, -79.84), RED), ("3", 37.5, (69.23, -72.77), C3), ("2", 42.5, (72.77, -69.23), C2), ("1", 47.5, (76.31, -65.69), C1), ("\u2212", 52.5, (79.84, -62.16), BLK)):
        a, b = w(xw, 74.3), q(*sw)
        for col, wd in (("#fff", 8), (c, 5)): s.line([a, (a[0], b[1]), b], col, wd)
        for x, y in (a, b): s.circ(x, y, 7, "#fff", c, 3)
        s.circ(a[0], a[1] - 25, 10, "#fff", c, 2); s.text(a[0], a[1] - 19, name, 16, c, "middle", True)
    # short coax: center conductor and shield are shown separately at each end
    c1, g1 = w(15, 14), w(5.88, 4.88); c2, g2 = q(2, -8), q(9.12, -9.12); top, left = 14, 16
    path = [(c1[0], top + 30), (c1[0], top), (left, top), (left, c2[1] - 60)]
    s.line(path, "#fff", 17); s.line(path, COAX, 13)
    s.line([(c1[0], top + 30), c1], RED, 5); s.line([(c1[0] - 5, top + 30), g1], "#2e7d32", 5); s.line([(left, c2[1] - 60), (left, c2[1] - 6), c2], RED, 5); s.line([(left + 5, c2[1] - 60), (g2[0], c2[1] - 60), g2], "#2e7d32", 5)
    for (x, y), c in ((c1, RED), (g1, "#2e7d32"), (c2, RED), (g2, "#2e7d32")): s.circ(x, y, 8, "#fff", c, 4)
    s.text(270, 50, "Wireless Remote", 22, INK, "middle", True); s.text(270, 76, "parts side up", 16, GREY, "middle"); s.line([(385, 44), (512, 60)], GREY, 2)
    s.text(60, 380, "Switch board, relay side up", 20, INK, "start", True)
    s.text(60, 226, "Short RG-142 coax", 18, COAX, "start", True); s.line([(54, 220), (26, 220)], COAX, 2)
    x = 560; s.text(x, 590, "Five control wires", 19, INK, "start", True); s.text(x, 616, "Connect each mark to the same mark.\nThey also carry 12 V to the switch.", 17)
    s.text(x, 678, "Coax, at both ends", 19, INK, "start", True); s.circ(x + 8, 700, 7, "#fff", RED, 4); s.text(x + 26, 706, "Center wire: RF OUT to TRX copper", 17); s.circ(x + 8, 730, 7, "#fff", "#2e7d32", 4); s.text(x + 26, 736, "Shield: ground copper at a jack screw", 17)
    save(s, "../../wireless-remote/images/wiring.png")


# ---- Drilling templates for the lids of ready-made metal boxes ----
KIND = {"jack": ("#c62828", "Jack body", "16 mm (5/8 in)"), "short": ("#1565c0", "Jack screw, 12 mm long", "3.4 mm (9/64 in)"), "long": ("#1b1f24", "Jack or board screw, 25 mm long, with metal spacer", "3.4 mm (9/64 in)"),
        "optional": ("#90a4ae", "Extra board support, optional", "3.4 mm (9/64 in)"), "led": ("#d35400", "Antenna light", "5.2 mm (13/64 in)"), "wifi": ("#2e7d32", "WiFi antenna", "6.5 mm (17/64 in)"), "drain": ("#6a1b9a", "Drain and vent", "3 mm (1/8 in)")}
# turns: quarter turns of each switch board around TRX. remote: its top left corner. center: the point that goes at
# the middle of the lid. All seen from inside, x right and y up, with TRX at 0,0, as in wireless-remote/case/case.scad.
BUD = dict(name="Bud AN-1323-A", file="bud-an-1323-a-template", antennas=3, turns=[0], remote=(-30, -8), center=(29.5, -3.5), wifi=(79, -73), drain=(-20, -105), lid=(260.1, 160.0),
           inside=[(124.95, 75.3), (-124.95, 75.3), (-124.95, -75.3), (124.95, -75.3)], letter_legend=True)
HAMMOND = dict(name="Hammond 1590Z231", file="hammond-1590z231-template", antennas=6, turns=[3, 0], remote=(-57, -8), center=(0, 9), wifi=(66, -50), drain=(66, -89), lid=(230.0, 200.0),
               inside=[(78, 92.87), (78, 77.5), (108, 77.5), (108, -77.5), (78, -77.5), (78, -92.87), (-78, -92.87), (-78, -77.5), (-108, -77.5), (-108, 77.5), (-78, 77.5), (-78, 92.87)], letter_legend=False)


def box_holes(B):
    """Every hole as (kind, x, y, diameter, label), in mm from the center of the lid, seen from OUTSIDE with the long side left to right."""
    cx, cy = B["center"]; rx, ry = B["remote"]
    out = lambda x, y: (y - cy, x - cx)
    rem = lambda x, y: out(rx + x, ry - y); H = []
    for n, k in enumerate(B["turns"]):
        sw = lambda p: (lambda q: out(q[0], -q[1]))(rot(p, k))
        for i, (a, s) in enumerate(zip(ANT, SCREWS[1:])):
            H.append(("jack", *sw(a), 16, f"ANT {3 * n + i + 1}"))
            for q in range(4):
                dx, dy = s[0] - a[0], s[1] - a[1]
                for _ in range(q): dx, dy = -dy, dx
                H.append(("long" if q == 0 else "short", *sw((a[0] + dx, a[1] + dy)), 3.4, ""))
        for lo, sh in LEDS.values(): H.append(("led", *sw(((lo[0] + sh[0]) / 2, (lo[1] + sh[1]) / 2)), 5.2, ""))
        H += [("long", *sw((9.12, -9.12)), 3.4, "TRX ground" if n == 0 else ""), ("long", *sw((69.28, -40)), 3.4, ""), ("optional", *sw((33.81, -72.5)), 3.4, "")]
    H.append(("jack", *rem(57, 14), 16, "COAX"))
    H += [("long", *rem(x, y), 3.4, "") for x, y in ((47.88, 4.88), (47.88, 23.12), (66.12, 4.88), (66.12, 23.12), (4.5, 75.4), (95.4, 75.4))]
    H += [("long", *rem(24.12, 4.88), 3.4, "RF OUT ground")] + [("optional", *rem(x, y), 3.4, "") for x, y in ((5.88, 4.88), (5.88, 23.12), (24.12, 23.12))]
    return H + [("wifi", *out(*B["wifi"]), 6.5, "WiFi"), ("drain", *out(*B["drain"]), 3, "drain")]


def box_template(B):
    H = box_holes(B); W, Ht = 279.4, 215.9; LW, LH = B["lid"]; big = not B["letter_legend"]; ox, oy = W / 2, Ht / 2 if big else 14 + LH / 2; f = lambda v: f"{v:.3f}"; g = []
    P = lambda x, y: (ox + x, oy - y); cx, cy = B["center"]; rx, ry = B["remote"]
    poly = lambda q, e: g.append(f'<polygon points="{" ".join(f(a) + "," + f(b) for a, b in (P(*p) for p in q))}" {e}/>')
    T = lambda x, y, t, s=3, c="#1b1f24", a="middle", w=400: g.append(f'<text x="{f(x)}" y="{f(y)}" font-size="{s}" fill="{c}" text-anchor="{a}" font-weight="{w}">{html.escape(t)}</text>')
    g.append(f'<rect x="{f(ox - LW / 2)}" y="{f(oy - LH / 2)}" width="{LW}" height="{LH}" rx="{10 if big else 6}" fill="none" stroke="#1b1f24" stroke-width=".35"/>')
    shade = 'fill="#f1f4f6" stroke="#b0bec5" stroke-width=".25"'
    for k in B["turns"]: poly([(-y - cy, x - cx) for x, y in (rot(p, k) for p in EDGE)], shade)
    poly([(ry - b - cy, rx + a - cx) for a, b in ((0, 0), (100, 0), (100, 80), (0, 80))], shade)
    poly(B["inside"], 'fill="none" stroke="#90a4ae" stroke-width=".25" stroke-dasharray="3 2"')
    hx, hy = LW / 2, LH / 2
    for x1, y1, x2, y2 in ((0, hy, 0, hy - 8), (0, -hy, 0, -hy + 8), (-hx, 0, -hx + 8, 0), (hx, 0, hx - 8, 0)): a, b = P(x1, y1), P(x2, y2); g.append(f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="#1b1f24" stroke-width=".3"/>')
    if big:
        for sx in (-1, 1):
            for sy in (-1, 1): X, Y = P(sx * 105, sy * 90); g.append(f'<circle cx="{f(X)}" cy="{f(Y)}" r="4" fill="none" stroke="#90a4ae" stroke-width=".25"/>')
        T(*P(-66, 24), "Wireless Remote behind here", 3, "#90a4ae")
    else: T(*P(43, -34.5), "Switch board behind here", 3, "#90a4ae"); T(*P(-58, 12), "Wireless Remote behind here", 3, "#90a4ae")
    for k, x, y, d, lab in H:
        c = KIND[k][0]; X, Y = P(x, y); e = d / 2 + 1.6
        g.append(f'<circle cx="{f(X)}" cy="{f(Y)}" r="{f(d / 2)}" fill="#fff" stroke="{c}" stroke-width=".3"' + (' stroke-dasharray="1 .7"' if k == "optional" else "") + f'/><path d="M{f(X - e)} {f(Y)}H{f(X + e)}M{f(X)} {f(Y - e)}V{f(Y + e)}" stroke="{c}" stroke-width=".18"/>')
        if k == "jack": T(X, Y - 2.2, lab, 3.4, c, "middle", 700)
        elif k == "wifi": T(X, Y + (7.6 if big else -6.5), "WiFi", 3.2, c, "middle", 700)
        elif lab: T(X, Y + (6.2 if k != "drain" else 5.4), lab, 2.6, c)
    title = f"{B['name']} lid: {B['antennas']} antennas"
    def ruler(X, Y, L, n): g.append(f'<path d="M{f(X)} {f(Y)}h{L}m0 -2v4M{f(X)} {f(Y - 2)}v4" stroke="#1b1f24" stroke-width=".3" fill="none"/>'); T(X + L + 2, Y + 1.1, n, 3, "#1b1f24", "start")
    def legend(X, Y, step, size, full):
        for i, (k, (c, name, dia)) in enumerate(KIND.items()):
            y = Y + i * step; g.append(f'<circle cx="{f(X)}" cy="{f(y)}" r="1.5" fill="#fff" stroke="{c}" stroke-width=".5"/>'); T(X + 4, y + 1.1, f"{sum(h[0] == k for h in H)} x {dia}", size, "#1b1f24", "start", 700); T(X + (42 if full else 36), y + 1.1, name if full else {"jack": "jack", "short": "short screw", "long": "long screw", "optional": "optional", "led": "light", "wifi": "WiFi", "drain": "drain"}[k], size, "#1b1f24", "start")
    if big:
        X, Y = P(-75, 87.5); T(X, Y, title, 4.4, "#1b1f24", "start", 700); T(X, Y + 5.5, "OUTSIDE of the lid, full size", 4, "#1b1f24", "start", 700); T(X, Y + 11, "Print at 100%, then check both rulers", 3.2, "#c62828", "start", 700)
        X, Y = P(-104, 51); ruler(X, Y, 80, "80 mm")
        X, Y = P(94, 50); g.append(f'<path d="M{f(X)} {f(Y)}v100m-2 0h4M{f(X - 2)} {f(Y)}h4" stroke="#1b1f24" stroke-width=".3" fill="none"/>'); T(X, Y - 2.5, "100 mm", 3)
        X, Y = P(-73, -61); legend(X, Y, 4.2, 2.8, False)
        X, Y = P(-98, -68); T(X - 8, Y, "Ground post", 2.6, "#90a4ae", "start"); T(X - 8, Y + 3.4, "inside here", 2.6, "#90a4ae", "start")
    else:
        T(ox, 8.5, title + ". OUTSIDE of the lid, full size", 5, "#1b1f24", "middle", 700); y = 14 + LH + 7; T(ox - 130, y, "Print at 100% (Actual size). Check these before you drill:", 3.4, "#c62828", "start", 700)
        ruler(ox - 130, y + 6, 100, "100 mm"); ruler(ox - 130, y + 14, 101.6, "4 inches"); legend(ox + 4, y - 1, 4.3, 3, True)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{Ht}mm" viewBox="0 0 {W} {Ht}" font-family="{FONT}">{"".join(g)}</svg>'
    short = {"long": "25 mm screw and spacer", "short": "12 mm jack screw", "optional": "Optional support"}   # a table wider than the page would shrink page 1
    row = lambda h: f"<tr><td>{short.get(h[0], KIND[h[0]][1])}{(' (' + h[4] + ')') if h[4] and h[0] not in ('wifi', 'drain') else ''}</td><td>{KIND[h[0]][2]}</td><td>{h[1]:.1f}</td><td>{h[2]:.1f}</td></tr>"
    S = sorted(H, key=lambda h: (list(KIND).index(h[0]), h[1])); half = (len(S) + 1) // 2 if big else len(S); head = "<tr><th>Hole</th><th>Size</th><th>Right (+) or left (&minus;)</th><th>Up (+) or down (&minus;)</th></tr>"
    tables = "".join(f"<table>{head}{''.join(map(row, part))}</table>" for part in (S[:half], S[half:]) if part)
    first = "Print page 1 at <b>100%</b> on letter paper. Measure both rulers." if big else "Print page 1 at <b>100%</b> on letter or A4 paper. Measure both rulers."
    extra = "<li><b>Turn the lid the right way.</b> Inside one corner is a small post for a ground screw. From outside, it must be at the <b>lower left</b>, as marked.</li>" if big else ""
    page2 = f"""<div class="p2"><h2>How to use the template</h2><ol><li>{first}</li><li><b>Lay the boards inside the box first.</b> Check that nothing hits the corner posts or the lid seal.</li>{extra}<li>Cut out the template and line it up with the edges and center marks of the lid. Tape it to the <b>outside</b>.</li>
<li>Mark every center with a punch. Take the lid off and clamp it over scrap wood.</li><li>Drill every hole at 3 mm first, then open each to size. Use a step drill for the 16 mm holes.</li><li>Remove all burrs and chips. Scrape any paint off around the jacks, so they touch bare metal.</li></ol>
<p>Distances are in mm from the center of the lid, seen from outside, with the long side left to right.</p><div class="t">{tables}</div></div>"""
    css = f"@page{{size:{W}mm {Ht}mm;margin:0}}body{{margin:0;font-family:{FONT}}}svg{{display:block;break-after:page}}.p2{{box-sizing:border-box;width:{W}mm;overflow:hidden;padding:10mm 12mm;font-size:8.4pt;line-height:1.3}}h2{{margin:0 0 2mm;font-size:14pt}}ol{{margin:0 0 2mm;padding-left:5mm}}p{{margin:0 0 2mm}}.t{{display:flex;gap:6mm;align-items:flex-start}}table{{border-collapse:collapse;font-size:{6.6 if big else 7.4}pt}}td,th{{border:1px solid #b8c0c8;padding:.35mm {1.3 if big else 2}mm;text-align:left;white-space:nowrap}}"
    case = ROOT / "wireless-remote" / "case"
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "t.html"; p.write_text(f'<!doctype html><meta charset="utf-8"><title>{B["name"]} drilling template</title><style>{css}</style>{svg}{page2}')
        chrome("--no-pdf-header-footer", f"--print-to-pdf={case / (B['file'] + '.pdf')}", p.as_uri())
    dxf = ["0", "SECTION", "2", "HEADER", "9", "$ACADVER", "1", "AC1009", "9", "$INSUNITS", "70", "4", "0", "ENDSEC", "0", "SECTION", "2", "ENTITIES"]
    for k, x, y, d, _ in H: dxf += ["0", "CIRCLE", "8", k.upper(), "10", f(x), "20", f(y), "30", "0", "40", f(d / 2)]
    c = [(sx * hx, sy * hy) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for a, b in zip(c, c[1:] + c[:1]): dxf += ["0", "LINE", "8", "LID_EDGE_REFERENCE", "10", f(a[0]), "20", f(a[1]), "30", "0", "11", f(b[0]), "21", f(b[1]), "31", "0"]
    (case / (B["file"] + ".dxf")).write_text("\n".join(dxf + ["0", "ENDSEC", "0", "EOF", ""]))


def bud_template(): box_template(BUD)
def hammond_template(): box_template(HAMMOND)


CSS = """@page{size:letter;margin:17mm 16mm 18mm}body{font:10.8pt/1.45 'Liberation Sans',Arial,sans-serif;color:#1b1f24}
h1{font-size:25pt;margin:0 0 4mm;border-bottom:3px solid #c62828;padding-bottom:3mm}h2{font-size:16pt;margin:8mm 0 2mm;break-after:avoid}h3{font-size:12.5pt;margin:5mm 0 1.5mm;break-after:avoid}
p,ul,ol{margin:0 0 2.6mm}p:has(+ p > img){break-after:avoid}li{margin-bottom:1mm}img{display:block;max-width:100%;max-height:118mm;margin:2mm auto 4mm;break-inside:avoid}table{border-collapse:collapse;margin:1mm 0 4mm;break-inside:avoid;font-size:10pt}
th,td{border:1px solid #b8c0c8;padding:1.4mm 2.6mm;text-align:left;vertical-align:top}th{background:#eef1f4}blockquote{margin:2mm 0 4mm;padding:2.5mm 4mm;border-left:4px solid #c62828;background:#fdf1f1;break-inside:avoid}blockquote p{margin:0}code{font-family:'Liberation Mono',monospace;font-size:.95em}pre{background:#eef1f4;padding:2.5mm 3.5mm;border-radius:2mm;margin:1mm 0 3.5mm;break-inside:avoid;white-space:pre-wrap;overflow-wrap:anywhere}a{color:#1565c0;text-decoration:none}"""


def inline(t, base=""):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", lambda m: f'<img alt="{m[1]}" src="{(ROOT / base / m[2]).resolve().as_uri()}">', t)
    def link(m):
        u = m[2]
        if not re.match(r"https?:|#", u): u = "https://github.com/W5TSU/Remote-Antenna-Switch/blob/main/" + posixpath.normpath(posixpath.join(base, u))
        return f'<a href="{u}">{m[1]}</a>'
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, t)
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)


def md_html(md, base=""):
    """Convert the small part of Markdown that the manuals use."""
    inline = lambda t: globals()["inline"](t, base)
    out = []
    for blk in re.split(r"\n\s*\n", md.strip()):
        L = blk.split("\n")
        if L[0].startswith("```"): out.append("<pre><code>" + html.escape("\n".join(L[1:-1])) + "</code></pre>"); continue
        if m := re.match(r"(#{1,3}) (.*)", L[0]):
            n = len(m[1]); i = re.sub(r"[^\w\- ]", "", m[2].lower()).replace(" ", "-"); out.append(f'<h{n} id="{i}">{inline(m[2])}</h{n}>')
        elif L[0].startswith("|"):
            rows = [[inline(c.strip()) for c in r.strip().strip("|").split("|")] for r in L]
            out.append("<table><tr>" + "".join(f"<th>{c}</th>" for c in rows[0]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows[2:]) + "</table>")
        elif L[0].startswith("> "): out.append("<blockquote><p>" + inline(" ".join(x.lstrip("> ") for x in L)) + "</p></blockquote>")
        elif re.match(r"(- |\d+\. )", L[0]):
            t = "ul" if L[0].startswith("- ") else "ol"; out.append(f"<{t}>" + "".join(f"<li>{inline(re.sub(r'^(- |[0-9]+[.] )', '', x))}</li>" for x in L) + f"</{t}>")
        else: out.append("<p>" + inline(" ".join(L)) + "</p>")
    return "\n".join(out)


def main():
    if not CHROME: raise SystemExit("Google Chrome or Chromium is needed.")
    OUT.mkdir(parents=True, exist_ok=True); BUILD.mkdir(exist_ok=True)
    for f in (fig_map, fig_mount, fig_hookup, fig_controller, fig_path, fig_join, fig_six, fig_two, fig_parts, fig_polarity, fig_place, fig_diodes, fig_leds, fig_wireless, fig_wr_switch, fig_wr_shack, fig_wr_polarity, fig_wr_choke, fig_wr_wiring, bud_template, hammond_template): f()
    for base, title in (("", "Remote Antenna Switch Users Manual"), ("wireless-remote", "Wireless Remote Users Manual")):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "m.html"; p.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{title}</title><style>{CSS}</style>{md_html((ROOT / base / "MANUAL.md").read_text(), base)}</html>')
            chrome("--allow-file-access-from-files", "--no-pdf-header-footer", f"--print-to-pdf={ROOT / base / 'Users-Manual.pdf'}", p.as_uri())

if __name__ == "__main__": main()
