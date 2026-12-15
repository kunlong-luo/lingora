"""Advisory anchor visibility preflight for the locked Lingora v1 renderer.

Run next to render_scene.py. This does not establish object identity or change
source files. Review all warnings on the actual raster before acceptance.
"""
import argparse
import json
import math
from pathlib import Path

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from render_scene import X, Y, PW, PH


def audit(scene, font_dir):
    for key in ('labels', 'nums'):
        if key not in scene:
            raise ValueError('Expected an anchored scene, not a prospective draft')
    if len(scene['labels']) != 13 or len(scene['nums']) != 7:
        raise ValueError('Expected 13 labels and seven number markers')
    for name, filename in [('AnchorN', 'NotoSans-Regular.ttf'), ('AnchorB', 'NotoSans-Bold.ttf')]:
        pdfmetrics.registerFont(TTFont(name, str(font_dir / filename)))
    def pt(p):
        if len(p) != 2 or not all(isinstance(x, (int, float)) and math.isfinite(x) for x in p):
            raise ValueError('Invalid coordinate')
        if not (0 <= p[0] <= 1536 and 0 <= p[1] <= 1024):
            raise ValueError('Coordinate outside photo')
        return X + p[0] * PW / 1536, Y + p[1] * PH / 1024
    rows = []
    for word, ipa, a, p in scene['labels']:
        x, y = pt(p)
        w = max(pdfmetrics.stringWidth(word, 'AnchorB', 9.6),
                pdfmetrics.stringWidth(ipa, 'AnchorN', 8.3)) + 8
        h = 24
        x = max(X + 1, min(x, X + PW - w - 1))
        y = max(Y + 1, min(y, Y + PH - h - 1))
        rows.append(dict(word=word, anchor=pt(a), radius=2.4 + .325,
                         box=(x, y, x + w, y + h), kind='label'))
    for word, ipa, a, p in scene['nums']:
        rows.append(dict(word=word, anchor=pt(a), radius=2.15 + .325,
                         marker=pt(p), kind='number'))
    warnings = []
    def warn(kind, row, other=None):
        item = dict(kind=kind, word=row['word'])
        if other is not None:
            item['other'] = other['word']
        warnings.append(item)
    for i, row in enumerate(rows):
        x, y = row['anchor']
        r = row['radius']
        if x-r < X or y-r < Y or x+r > X+PW or y+r > Y+PH:
            warn('anchor_at_photo_edge', row)
        for j, other in enumerate(rows):
            if other['kind'] == 'label':
                l, t, b, u = other['box']
                distance = math.hypot(x-max(l, min(x, b)), y-max(t, min(y, u)))
                if distance < r+.325:
                    warn('anchor_under_label' if l <= x <= b and t <= y <= u else 'anchor_touches_label', row, other)
            else:
                # Number markers are painted after direct anchors. For a numbered
                # anchor, only its own or a later marker can overpaint the dot.
                # A later dot over an earlier marker can still obscure the numeral.
                mx, my = other['marker']
                distance = math.hypot(x-mx, y-my)
                if distance < r+5.6+.325:
                    if i == j:
                        warn('own_marker_near_anchor', row, other)
                    elif j > i:
                        warn('anchor_touches_later_marker', row, other)
                    else:
                        warn('anchor_touches_earlier_marker', row, other)
            if j > i and math.dist(row['anchor'], other['anchor']) < r+other['radius']:
                warn('anchor_dots_touch', row, other)
    return dict(scene=f"EN-{scene['n']:03}", anchors=len(rows), warnings=warnings,
                scope='geometry advisory; actual photo and raster review still required')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('scenes', nargs='+', type=Path)
    p.add_argument('--fonts', type=Path, default=Path('/usr/share/fonts/truetype/noto'))
    args = p.parse_args()
    print(json.dumps([audit(json.loads(s.read_text(encoding='utf-8')), args.fonts)
                      for s in args.scenes], ensure_ascii=False, indent=2))
