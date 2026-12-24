"""Run: python3 scripts/slides/decks/m1/fig/make_s1_5_cases.py

Lesson 1-5's four wheel cases in one row: at the start (s1-5-cases-predict.png)
and mid-drive (s1-5-cases-drive.png), from the lesson page's own animations."""
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'scripts/slides'))
import cairosvg  # noqa: E402
import sketchdeck  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

# name, moment shown on the answer slide, middle of the crop, left side, right side
CASES = [('straight', 0.6, 0.50, 'forward', 'forward, same speed'),
         ('curve', 0.6, 0.443, 'forward, fast', 'forward, slow'),
         ('pivot', 0.5, 0.51, 'stopped', 'forward'),
         ('spin', 0.5, 0.505, 'backward', 'forward')]
W, CROP, HEAD, GAP = 1500, 0.46, 260, 44


def font(name, size):
    for f in sorted(os.listdir(os.path.expanduser('~/.fonts'))):
        ft = ImageFont.truetype(os.path.expanduser('~/.fonts/' + f), size)
        if name in ft.getname()[0]:
            if hasattr(ft, 'get_variation_names'):
                try:
                    ft.set_variation_by_axes([700])
                except OSError:
                    pass
            return ft
    raise SystemExit('no font ' + name)


title, body = font('Caveat', 96), font('Patrick', 66)
for out in ('predict', 'drive'):
    panels = []
    for n, (case, at, mid, left, right) in enumerate(CASES, 1):
        svg = open(os.path.join(REPO, f'static/img/lesson-06/motors-{case}-drive.svg'), 'rb').read()
        svg = sketchdeck.freeze_svg(svg, 0.0 if out == 'predict' else at)
        svg = re.sub(rb'<text[^>]*>(Blue: |no turning|it never)[^<]*</text>', b'', svg)
        im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg, output_width=W))).convert('RGBA')
        x0 = int((mid - CROP / 2) * W)
        im = im.crop((x0, int(0.205 * im.height), x0 + int(CROP * W), int(0.965 * im.height)))
        p = Image.new('RGBA', (im.width, im.height + HEAD), (0, 0, 0, 0))
        mask = Image.new('L', im.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 24, fill=255)
        p.paste(im, (0, HEAD), mask)
        d = ImageDraw.Draw(p)
        d.rounded_rectangle((0, HEAD, p.width - 1, p.height - 1), 24, outline=(206, 212, 218, 255), width=3)
        d.text((8, 78), f'Case {n}', font=title, fill=(91, 143, 168, 255), anchor='ls')
        d.text((8, 158), f'Left: {left}', font=body, fill=(45, 52, 54, 255), anchor='ls')
        d.text((8, 234), f'Right: {right}', font=body, fill=(45, 52, 54, 255), anchor='ls')
        panels.append(p)
    w, h = panels[0].size
    sheet = Image.new('RGBA', (4 * w + 3 * GAP, h), (0, 0, 0, 0))
    for i, p in enumerate(panels):
        sheet.alpha_composite(p, (i * (w + GAP), 0))
    sheet.save(os.path.join(HERE, f's1-5-cases-{out}.png'), optimize=True)
