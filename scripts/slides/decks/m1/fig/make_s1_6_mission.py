"""Run: python3 scripts/slides/decks/m1/fig/make_s1_6_mission.py

A still of Lesson 1-6's mission figure for the slides: the robot waits at the
crossing, the run captions are gone, and "start / finish" sits clear of the line.
The three-quarter-turn labels are left out because the next slide asks about them."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', '..'))
svg = open(os.path.join(REPO, 'static/img/lesson-06/earth-moon-mission.svg'), encoding='utf-8').read()


def sub(pattern, new, text, count):
    text, n = re.subn(pattern, new, text)
    assert n == count, (pattern, n)
    return text


svg = sub(r'<g><animateMotion .*?/><g transform="rotate\(90\) scale\(0\.36\)">',
          '<g transform="translate(340 150) rotate(-45)"><g transform="rotate(90) scale(0.36)">', svg, 1)
svg = sub(r'\n\s*<g opacity="0"><animate .*', '', svg, 1)
svg = sub(r'\n\s*<text class="part"[^\n]*¾ turn[^\n]*', '', svg, 2)
svg = sub(r'<text class="tag" x="354" y="178">', '<text class="tag" x="340" y="214" text-anchor="middle">', svg, 1)
open(os.path.join(HERE, 's1-6-mission.svg'), 'w', encoding='utf-8').write(svg)
