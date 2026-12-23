#!/usr/bin/env python3
"""Give every part on both boards a 3D model, stored next to the board file.

Copies the footprints and models of the ordered parts out of KiCad's own library
into parts.pretty and parts.3dshapes, then lines each model up with the pads that
are already on the board. Pads, tracks and printing are never touched.
Run with the python that comes with KiCad 9. Safe to run again.
"""
import math
import re
import shutil
from pathlib import Path

import pcbnew

ROOT = Path(__file__).resolve().parent.parent
FP, MD = Path('/usr/share/kicad/footprints'), Path('/usr/share/kicad/3dmodels')
STD = r'\$\{KICAD\d*_3DMODEL_DIR\}/'

# ref list: (KiCad footprint, its pads (a, b), the board's pads (a, b))
SWITCH = {
    'RL1 RL2 RL3 RL4 RL5 RL6': ('Relay_THT/Relay_SPDT_Schrack-RT1-16A-FormC_RM5mm', None, None),
    'K1 K2': ('TerminalBlock_Phoenix/TerminalBlock_Phoenix_PT-1,5-3-5.0-H_1x03_P5.00mm_Horizontal', ('1', '3'), ('3', '1')),                       # wire openings face the board edge
    'D4 D5 D6 D7 D8 D9': ('Diode_THT/D_DO-41_SOD81_P10.16mm_Horizontal', ('1', '2'), ('2', '1')),   # pad 1 is the band end in KiCad, pad 2 on this board
    'C1 C2 C3 C4': ('Capacitor_THT/C_Disc_D5.0mm_W2.5mm_P5.00mm', ('1', '2'), ('1', '2')),
    'V1 V2 V3 V4': ('Varistor/RV_Disc_D7mm_W3.6mm_P5mm', ('1', '2'), ('1', '2')),
    'R1 R2 R3': ('Resistor_THT/R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal', ('1', '2'), ('1', '2')),
    'D1 D2 D3': ('LED_THT/LED_D5.0mm', ('1', '2'), ('2', '1')),                                       # pad 1 is the short lead in KiCad, pad 2 on this board
}


def rel(p): q = p.GetFPRelativePosition(); return q.x / 1e6, -q.y / 1e6            # y up, like the models


def model(name, dx=0.0, dy=0.0, dz=0.0, rx=0.0, rz=0.0):
    m = pcbnew.FP_3DMODEL(); m.m_Filename = '${KIPRJMOD}/parts.3dshapes/' + name
    m.m_Offset.x, m.m_Offset.y, m.m_Offset.z = dx, dy, dz; m.m_Rotation.x, m.m_Rotation.z = rx, rz
    return m


def fetch(lib, hw):
    """Copy one footprint and its models. Returns the model file names."""
    src = FP / (lib.split('/')[0] + '.pretty') / (lib.split('/')[1] + '.kicad_mod'); t = src.read_text(); names = []
    for path in re.findall(r'\(model "' + STD + r'([^"]+)"', t):
        n = path.split('/')[-1]; names.append(n); shutil.copy(MD / path, hw / 'parts.3dshapes' / n)
    (hw / 'parts.pretty' / src.name).write_text(re.sub(STD + r'[^"/]+/', '${KIPRJMOD}/parts.3dshapes/', t))
    return names


def switch():
    hw = ROOT / 'hardware'; p = hw / 'ant-sw.kicad_pcb'; b = pcbnew.LoadBoard(str(p)); err = 0
    for f in b.GetFootprints(): f.Models().clear()
    for refs, (lib, a, c) in SWITCH.items():
        names = fetch(lib, hw); of = pcbnew.FootprintLoad(str(FP / (lib.split('/')[0] + '.pretty')), lib.split('/')[1])
        for ref in refs.split():
            f = b.FindFootprintByReference(ref)
            if a: o = [rel(of.FindPadByNumber(n)) for n in a]; q = [rel(f.FindPadByNumber(n)) for n in c]
            else:                                                                  # relay: coil pin and the far contact pin on the same side
                pads = list(of.Pads()); mine = list(f.Pads())
                o = [rel(x) for x in pads if x.GetNumber() == 'A1'] + [rel(x) for x in pads if x.GetNumber() == '14' and abs(rel(x)[1]) < 1]
                q = [rel(x) for x in mine if x.GetNumber() == '1'] + [rel(x) for x in mine if x.GetNumber() == '7']
            ang = lambda s: math.atan2(s[1][1] - s[0][1], s[1][0] - s[0][0]); th = ang(q) - ang(o); r = lambda v: (v[0] * math.cos(th) - v[1] * math.sin(th), v[0] * math.sin(th) + v[1] * math.cos(th))
            mo = r(((o[0][0] + o[1][0]) / 2, (o[0][1] + o[1][1]) / 2)); d = ((q[0][0] + q[1][0]) / 2 - mo[0], (q[0][1] + q[1][1]) / 2 - mo[1])
            miss = max(math.dist((r(u)[0] + d[0], r(u)[1] + d[1]), v) for u, v in zip(o, q)); err = max(err, miss)
            f.Models().append(model(names[0], d[0], d[1], 0, 0, -math.degrees(th)))
    for ref in ('J1', 'J2', 'J3'): b.FindFootprintByReference(ref).Models().append(model('SO239_083-1R_one_screw.step'))
    print(f'switch board: worst pin to hole error {err:.2f} mm'); pcbnew.SaveBoard(str(p), b)


def remote():
    hw = ROOT / 'wireless-remote/hardware'; p = hw / 'wireless-remote.kicad_pcb'; b = pcbnew.LoadBoard(str(p))
    for f in b.GetFootprints():
        for m in f.Models():                                                       # change the path only
            if re.match(STD, m.m_Filename) and (MD / re.sub(STD, '', m.m_Filename)).exists():
                path = re.sub(STD, '', m.m_Filename); n = path.split('/')[-1]; shutil.copy(MD / path, hw / 'parts.3dshapes' / n); m.m_Filename = '${KIPRJMOD}/parts.3dshapes/' + n
                lib = FP / (path.split('/')[0].replace('.3dshapes', '.pretty')) / (f.GetFPIDAsString().split(':')[1] + '.kicad_mod')
                if lib.exists(): (hw / 'parts.pretty' / lib.name).write_text(re.sub(STD + r'[^"/]+/', '${KIPRJMOD}/parts.3dshapes/', lib.read_text()))
    get = b.FindFootprintByReference
    def only(ref, m): f = get(ref); [f.Models().pop() for _ in range(len(f.Models()))]; f.Models().append(m)
    for ref in ('J1', 'J2'): only(ref, model('SO239_083-1R_four_screws.step', dz=-1.6, rx=180))
    only('L1', model('Choke_FT82_16turns.step')); only('F1', model('PTC_MF-R075.step')); only('J4', model('USB_B_61729-0010BLF.step'))
    u2 = get('U2'); keep = [m for m in u2.Models() if 'Heatsink' not in m.m_Filename]; only('U2', keep[0]); u2.Models().append(model('Heatsink_507302B00000G.step'))
    green = 'LED_D5.0mm_Green.step'; shutil.copy(MD / 'LED_THT.3dshapes' / green, hw / 'parts.3dshapes' / green); only('D3', model(green))
    pcbnew.SaveBoard(str(p), b)


if __name__ == '__main__': switch(); remote()
