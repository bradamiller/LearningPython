"""Run: python3 scripts/slides/decks/m1/fig/make_m1a_blocks.py <repo root>

Block programs for the 1-1 to 1-4 slides whose numbers the site's block pictures
don't have (Straight -20, Turn 120, Repeat 3). The numbers are repainted on a
temporary copy of the block art, so nothing under static/ changes."""
import json, os, shutil, subprocess, sys, tempfile
REPO = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(REPO, 'scripts/slides'))
sys.path.insert(0, os.path.join(REPO, 'scripts'))
import types
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def _label(mask):
    """scipy.ndimage.label for the one use in relabel_block, when scipy isn't there."""
    lab, n = np.zeros(mask.shape, int), 0
    for y, x in zip(*np.nonzero(mask)):
        if lab[y, x]:
            continue
        n += 1
        todo = [(y, x)]
        while todo:
            r, c = todo.pop()
            if 0 <= r < mask.shape[0] and 0 <= c < mask.shape[1] and mask[r, c] and not lab[r, c]:
                lab[r, c] = n
                todo += [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]
    return lab, n


def _find_objects(lab):
    spots = [np.nonzero(lab == k) for k in range(1, lab.max() + 1)]
    return [(slice(r.min(), r.max() + 1), slice(c.min(), c.max() + 1)) for r, c in spots]


try:
    import scipy  # noqa: F401
except ImportError:
    sys.modules['scipy'] = types.ModuleType('scipy')
    sys.modules['scipy'].ndimage = types.SimpleNamespace(label=_label, find_objects=_find_objects)
import relabel_block, sketchdeck  # noqa: E402

OUT = os.path.join(REPO, 'scripts/slides/decks/m1/fig')
tmp = tempfile.mkdtemp()
BLOCKS = os.path.join(tmp, 'blocks')
shutil.copytree(os.path.join(REPO, 'static/img/blocks'), BLOCKS)
relabel_block.BLOCKS = sketchdeck.BLOCKS = BLOCKS
sketchdeck.CACHE = os.path.join(tmp, 'cache')
geo = json.load(open(sketchdeck._C_GEO))


def number(src, dst, text, extra=0):
    """Block src with its first field set to text, the field `extra` px wider."""
    if extra:
        a = np.array(Image.open(f'{BLOCKS}/{src}.png').convert('RGBA'))
        rgb, alpha = a[..., :3].astype(int), a[..., 3]
        field = relabel_block.find_fields(rgb, alpha)[0]
        cut = relabel_block.paper_area(rgb, alpha, field)[0] + 4    # past the rounded corner
        a = np.concatenate([a[:, :cut], np.repeat(a[:, cut:cut + 1], extra, axis=1), a[:, cut:]], axis=1)
        src = dst + '-wide'
        Image.fromarray(a).save(f'{BLOCKS}/{src}.png')
    relabel_block.relabel(src, dst, 0, text)


number('straight', 'straight_cm-20', '-20', 6)
number('straight', 'straight_cm15', '15')
number('turn', 'turn_120', '120', 8)
number('turn', 'turn_60', '60')
for n in ('3', '6'):
    number('c/repeat-bar', f'c/repeat_{n}-bar', n)
    for part in ('do', 'fill', 'foot'):
        shutil.copy(f'{BLOCKS}/c/repeat-{part}.png', f'{BLOCKS}/c/repeat_{n}-{part}.png')
    geo[f'repeat_{n}'] = geo['repeat']
sketchdeck._C_GEO = os.path.join(tmp, 'cblocks.json')
json.dump(geo, open(sketchdeck._C_GEO, 'w'))


def label_font(size):
    """Patrick Hand, wherever it is installed."""
    path = subprocess.run(['fc-match', '-f', '%{file}', 'Patrick Hand'], capture_output=True, text=True).stdout
    return ImageFont.truetype(path, size)


def side_by_side(name, programs, cols=None):
    """Block programs in rows of `cols`, each with a label above it (or None)."""
    ims = [Image.open(sketchdeck.block_program(b)) for _, b in programs]
    w, h, top = max(i.width for i in ims), max(i.height for i in ims), 90 if programs[0][0] else 0
    cols = cols or len(ims)
    rows = -(-len(ims) // cols)
    row = Image.new('RGB', (cols * (w + 60) - 60, rows * (h + top + 30) - 30), (253, 252, 250))
    pen = ImageDraw.Draw(row)
    font = label_font(60)
    for k, (im, (label, _)) in enumerate(zip(ims, programs)):
        x, y = k % cols * (w + 60), k // cols * (h + top + 30)
        row.paste(im, (x, y + top))
        if label:
            pen.text((x + w / 2, y + 40), label, font=font, fill=(45, 52, 54), anchor='mm')
    row.save(os.path.join(OUT, name))
    print('wrote', name)


def loop(n, straight, turn):
    return [{'name': f'repeat_{n}', 'children': [straight, turn]}]


side_by_side('s1-1-two-programs.png', [
    ('Program A', ['wait_for_button_press', 'straight', 'straight']),
    ('Program B', ['wait_for_button_press', 'straight', 'straight_cm-20'])])
side_by_side('s1-2-repeat-3.png', [(None, ['wait_for_button_press'] + loop(3, 'straight', 'turn'))])
side_by_side('s1-4-three-loops.png', [
    ('Triangle', loop(3, 'straight', 'turn_120')), ('Square', loop(4, 'straight', 'turn')),
    ('Hexagon', loop(6, 'straight_cm15', 'turn_60'))], cols=2)
shutil.rmtree(tmp)
