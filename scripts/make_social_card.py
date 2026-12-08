"""Draw the site's link-preview card (static/img/social-card.png, 1200x630).

This is the picture chat apps and social sites show when someone shares a link
to the course. docusaurus.config.js points themeConfig.image at it.

    python3 scripts/make_social_card.py

Brand colors are the tokens from src/css/custom.css; the robot is the site logo
(static/img/logo.svg) redrawn at card size. Fonts: Inter, because Montserrat
isn't installed where this was first run; swap FONT_DIR if you have it.
Drawn at 2x and scaled down so the edges are smooth.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, S = 1200, 630, 2
STEEL, NAVY, DEEP, RED = (0x22, 0x52, 0x7B), (0x14, 0x2D, 0x50), (0x0F, 0x25, 0x43), (0xD1, 0x18, 0x2C)
WHITE, MUTED = (255, 255, 255), (0xC9, 0xD6, 0xE3)
FONT_DIR = Path('/usr/share/fonts/opentype/inter')
OUT = Path(__file__).resolve().parent.parent / 'static' / 'img' / 'social-card.png'


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size * S)


def main():
    img = Image.new('RGB', (W * S, H * S))
    d = ImageDraw.Draw(img)
    # Lesson-header gradient: steel blue to navy, left to right.
    for x in range(W * S):
        t = x / (W * S - 1)
        c = tuple(round(a + (b - a) * t) for a, b in zip(STEEL, DEEP))
        d.line([(x, 0), (x, H * S)], fill=c)

    def R(x0, y0, x1, y1, r, fill):
        d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, fill=fill)

    def C(cx, cy, r, fill):
        d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=fill)

    # The robot from logo.svg (48x48 viewBox), scaled 6x on a white tile.
    R(80, 175, 360, 455, 36, WHITE)
    k, ox, oy = 5.4, 220 - 24 * 5.4, 315 - 24 * 5.4
    p = lambda v, o: o + v * k
    R(p(9, ox), p(14, oy), p(39, ox), p(36, oy), 5 * k, STEEL)
    for cx in (18, 30):
        C(p(cx, ox), p(24, oy), 3.2 * k, WHITE)
        C(p(cx, ox), p(24, oy), 1.4 * k, STEEL)
    R(p(19, ox), p(30, oy), p(29, ox), p(32.4, oy), 1.2 * k, RED)
    R(p(5, ox), p(19, oy), p(9, ox), p(31, oy), 2 * k, NAVY)
    R(p(39, ox), p(19, oy), p(43, ox), p(31, oy), 2 * k, NAVY)
    d.line([(p(24, ox) * S, p(14, oy) * S), (p(24, ox) * S, p(8, oy) * S)], fill=NAVY, width=round(2 * k * S))
    C(p(24, ox), p(7, oy), 2.4 * k, RED)

    # Words.
    x = 420
    d.text((x * S, 190 * S), 'XRP Python Curriculum', font=font('Inter-Bold.otf', 58), fill=WHITE)
    d.text((x * S, 272 * S), 'Learn Python by programming', font=font('Inter-Medium.otf', 38), fill=WHITE)
    d.text((x * S, 320 * S), 'a real robot', font=font('Inter-Medium.otf', 38), fill=WHITE)
    d.text((x * S, 398 * S), 'Six modules, from a first drive to pathfinding',
           font=font('Inter-Regular.otf', 26), fill=MUTED)
    # Red accent dots, as on the lesson headers, and the address.
    for i in range(3):
        C(x + 7 + i * 22, 498, 6, RED)
    d.text(((x + 80) * S, 484 * S), 'learningpython.bradhouse.com',
           font=font('Inter-SemiBold.otf', 26), fill=WHITE)

    img.resize((W, H), Image.LANCZOS).save(OUT, optimize=True)
    print('wrote', OUT)


if __name__ == '__main__':
    main()
