#!/usr/bin/env python3
"""Work out the projected figures in SPECIFICATIONS.md. Needs only Python 3.

Every input is a datasheet value, a board dimension, or the original designer's
2016 network analyzer readings. When real measurements exist, compare them here.
"""
import math

# The designer's readings, TRX 1 to antenna 11: MHz, SWR, loss in dB.
# That path goes through two relays, the same as every path on this board.
READ = [(1.8, 1.01, .02), (3.7, 1.03, .02), (7.1, 1.05, .03), (14, 1.11, .04), (21, 1.17, .07), (28.4, 1.24, .10), (50.6, 1.50, .27)]
# Fair-Rite 43 material, Feb 2020: MHz, mu', mu''
MU = [(1.683, 910, 150), (2.14, 895, 255), (2.72, 821, 355), (3.459, 708, 418), (4.398, 588, 435), (5.592, 482, 423), (7.11, 394, 394),
      (9.04, 323, 359), (11.495, 266, 322), (14.616, 219, 287), (18.584, 181, 256), (23.63, 147, 228), (30.045, 117, 202), (38.2, 91, 178), (48.574, 68, 155), (62, 50, 132)]
TURNS = 16
L_AIR = 4e-7 * math.pi * .243e-4 / .052      # FT-82 core: area 0.243 cm2, path 5.2 cm
CORE_CM2 = 11.0                              # FT-82 surface
C_BLOCK = 40e-9                              # C1 to C4
C_WIND = 3e-12                               # winding capacitance, estimate


def mu(f):
    for a, b in zip(MU, MU[1:]):
        if a[0] <= f <= b[0]:
            t = math.log(f / a[0]) / math.log(b[0] / a[0])
            return a[1] + t * (b[1] - a[1]), a[2] + t * (b[2] - a[2])
    raise ValueError(f)


def mul(a, b): return [[sum(a[i][k] * b[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
def series(z): return [[1, z], [0, 1]]
def shunt(y): return [[1, 0], [y, 1]]
def coax(deg): t = math.radians(deg); return [[math.cos(t), 50j * math.sin(t)], [1j * math.sin(t) / 50, math.cos(t)]]


def result(parts):
    """SWR at the radio and total loss in dB, into a 50 ohm load."""
    m = [[1, 0], [0, 1]]
    for p in parts: m = mul(m, p)
    z = (m[0][0] * 50 + m[0][1]) / (m[1][0] * 50 + m[1][1])
    g = abs((z - 50) / (z + 50))
    return (1 + g) / (1 - g), -20 * math.log10(abs(2 / (m[0][0] + m[0][1] / 50 + m[1][0] * 50 + m[1][1])))


def switch_l():
    """The one series inductance that explains the designer's SWR readings."""
    out = []
    for f, s, _ in READ[2:]:
        g = (s - 1) / (s + 1)
        out.append(2 * g / math.sqrt(1 - g * g) * 50 / (2 * math.pi * f * 1e6))
    return out


def choke(f):
    w = 2 * math.pi * f * 1e6; a, b = mu(f); k = w * TURNS ** 2 * L_AIR
    return 1 / complex(k * b, k * a) + 1j * w * C_WIND


def main():
    ls = switch_l(); L = sum(ls) / len(ls)
    print('Switch path inductance from the readings, nH:', ' '.join(f'{x * 1e9:.0f}' for x in ls), f'mean {L * 1e9:.0f}')
    print('\n  MHz   switch: model/read   remote pair      whole system     choke ohms   choke heat at 100 W, SWR 1 / 2')
    for f, s, loss in READ:
        w = 2 * math.pi * f * 1e6; y = choke(f); cb = series(1 / (1j * w * C_BLOCK)); sw = series(1j * w * L)
        res = max(0, loss + 10 * math.log10(1 - ((s - 1) / (s + 1)) ** 2)); r = 50 * (10 ** (res / 10) - 1)
        pair = [result([cb, shunt(y), coax(d), shunt(y), cb]) for d in range(0, 180, 3)]
        full = [result([cb, shunt(y), coax(d), shunt(y), cb, series(r), sw]) for d in range(0, 180, 3)]
        p1 = 100 * 50 * y.real
        print(f'{f:5.1f}   {result([sw])[0]:.2f} / {s:.2f}   SWR {max(p[0] for p in pair):.2f}, {max(p[1] for p in pair):.2f} dB   SWR {max(p[0] for p in full):.2f}, {max(p[1] for p in full):.2f} dB   {abs(1 / y):6.0f}   {p1:.2f} W, +{(p1 * 1000 / CORE_CM2) ** .833:.0f} C  /  {2 * p1:.2f} W, +{(2 * p1 * 1000 / CORE_CM2) ** .833:.0f} C')
    print('\nCurrent and peak voltage on the switch')
    for p, s in ((100, 1), (100, 3), (500, 1), (500, 2), (1000, 1), (1500, 1), (1500, 2)):
        print(f'  {p:5d} W at SWR {s}: {math.sqrt(p * s / 50):.1f} A, {math.sqrt(2 * p * s * 50):.0f} V peak')
    rdc = .498e-3 / 2.7; rs = math.sqrt(math.pi * 30e6 * 4e-7 * math.pi * 1.72e-8) / 2.7
    print(f'  2.7 mm trace: {rdc * 1e3:.2f} milliohm/mm DC, about {rs * 1e3:.2f} at 30 MHz. 8 A DC heats it like {8 * math.sqrt(rdc / rs):.1f} A at 30 MHz.')
    print('\nPower')
    for v in (12, 13.8):
        print(f'  switch board at {v} V: relays {2 * v / 360 * 1e3:.0f} mA + light {(v - 2.7) / 1200 * 1e3:.0f} mA')
    typ, worst = 2 * (.05 + .25 + .30), 2 * (.05 + .28 + .60)
    for i, n in ((.18, 'average'), (.42, 'WiFi peak')):
        print(f'  drop in both remotes at {i} A ({n}): {i * typ + .4:.2f} V typical, {i * worst + .45:.2f} V worst, plus {i * .93:.2f} V for each 100 ft of RG-8X')
    for t in (23, 50, 70):
        v = 8.4 * (1 + .00393 * (t - 23)); print(f'  relay pull-in at {t} C: {v:.1f} V at the coil, {v + 1:.1f} V at the remote (driver chip drops up to 1 V)')
    print(f'  regulator: {(13.4 - 3.3) * .1:.1f} W average')


if __name__ == '__main__':
    main()
