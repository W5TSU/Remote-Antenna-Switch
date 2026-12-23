#!/usr/bin/env python3
"""Make the 3D pictures of both boards, in OSH Park purple and gold. Needs KiCad 9 and pillow."""
import re
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
STACK = '''(stackup (layer "F.SilkS" (type "Top Silk Screen") (color "White")) (layer "F.Paste" (type "Top Solder Paste"))
 (layer "F.Mask" (type "Top Solder Mask") (color "Purple") (thickness 0.01)) (layer "F.Cu" (type "copper") (thickness 0.035))
 (layer "dielectric 1" (type "core") (thickness 1.51) (material "FR4") (epsilon_r 4.5) (loss_tangent 0.02))
 (layer "B.Cu" (type "copper") (thickness 0.035)) (layer "B.Mask" (type "Bottom Solder Mask") (color "Purple") (thickness 0.01))
 (layer "B.Paste" (type "Bottom Solder Paste")) (layer "B.SilkS" (type "Bottom Silk Screen") (color "White")) (copper_finish "ENIG") (dielectric_constraints no))'''
SHOTS = (('top', '-38,0,20'), ('bottom', '-38,0,20'))

for board, out in (('hardware/ant-sw.kicad_pcb', 'images'), ('wireless-remote/hardware/wireless-remote.kicad_pcb', 'wireless-remote/images')):
    src = ROOT / board
    with tempfile.TemporaryDirectory() as d:                    # color a copy, not the real board
        d = Path(d); t = src.read_text().replace('${KIPRJMOD}', str(src.parent))
        assert '(stackup' not in t
        (d / 'b.kicad_pcb').write_text(re.sub(r'\(setup\b', lambda m: m[0] + '\n' + STACK, t, count=1))
        for side, rot in SHOTS:
            subprocess.run(['kicad-cli', 'pcb', 'render', '--side', side, '--perspective', '--rotate', rot, '--zoom', '0.66', '--quality', 'high', '-w', '2400', '--height', '1900',
                            '-o', str(d / 'o.png'), str(d / 'b.kicad_pcb')], check=True, stdout=subprocess.DEVNULL)
            im = Image.open(d / 'o.png').convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.getchannel('A'))
            x0, y0, x1, y1 = ImageChops.difference(bg, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > 12 else 0).getbbox()
            bg = bg.crop((max(0, x0 - 30), max(0, y0 - 30), min(im.width, x1 + 30), min(im.height, y1 + 30))); bg.thumbnail((1500, 1500))
            bg.quantize(256).save(ROOT / out / f'3d-{side}.png', optimize=True); print(out, side, bg.size, 'touches edge' if min(x0, y0) < 2 or x1 > im.width - 2 or y1 > im.height - 2 else '')
