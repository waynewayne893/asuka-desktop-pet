#!/usr/bin/env python3
"""Normalize the 16 approved asuka-summer gaze frames (T4-C delivery) into 192x208 look cells.

Scale + translate only (Lanczos, alpha<8 cleared). ONE scale for all 16 frames:
scale = 196 / median(solid alpha>=128 source height) (= 0.28426 for the T4-C gaze set).
Per source strip, the median sole row maps to y=202; per frame the foot-band centre
(solid pixels in the lowest 14 source rows) maps to x=96.
Output: <out>/look_<angle>.png, angle order = rei_atlas_tools.LOOK_DIRECTIONS (000 .. 337.5).

usage: python3 tools/t5_gaze_normalize.py --root variants/asuka-summer \
         --delivery delivery/ASUKA-SUMMER-T4-C --out frames/look
"""
import argparse, json
from pathlib import Path
import numpy as np
from PIL import Image

ORDER = ['000', '022.5', '045', '067.5', '090', '112.5', '135', '157.5',
         '180', '202.5', '225', '247.5', '270', '292.5', '315', '337.5']
CW, CH, TARGET_H, FOOT = 192, 208, 196, (96, 202)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', type=Path, required=True)
    ap.add_argument('--delivery', default='delivery/ASUKA-SUMMER-T4-C')
    ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args()
    dl = a.root / a.delivery
    frames = json.loads((dl / 'FRAME_SOURCES.json').read_text(encoding='utf-8'))['states']['gaze']['frames']
    by = {f['requested_label']: f for f in frames}
    assert sorted(by) == sorted(ORDER), sorted(by)
    recs = []
    for lab in ORDER:
        f = by[lab]
        A = np.array(Image.open(dl / f['file']).convert('RGBA'))[..., 3]
        ys, xs = np.where(A >= 128)
        bot = ys.max()
        recs.append(dict(label=lab, file=f['file'], src=f['source_file'], h=int(bot - ys.min() + 1), bot=int(bot),
                         fx=float(xs[ys > bot - 14].mean())))
    scale = TARGET_H / float(np.median([r['h'] for r in recs]))
    ground = {}
    for r in recs:
        ground.setdefault(r['src'], []).append(r['bot'])
    ground = {k: float(np.median(v)) for k, v in ground.items()}
    a.out.mkdir(parents=True, exist_ok=True)
    log = []
    for r in recs:
        im = Image.open(dl / r['file']).convert('RGBA')
        sm = im.resize((round(im.size[0] * scale), round(im.size[1] * scale)), Image.LANCZOS)
        arr = np.array(sm); arr[arr[..., 3] < 8] = 0; sm = Image.fromarray(arr)
        ox = round(FOOT[0] - r['fx'] * scale); oy = round(FOOT[1] - ground[r['src']] * scale)
        cell = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
        cell.paste(sm, (ox, oy))  # plain copy (no mask): exact translate
        c = np.array(cell); c[c[..., 3] == 0] = 0  # zero hidden RGB
        Image.fromarray(c).save(a.out / f"look_{r['label']}.png")
        log.append(dict(label=r['label'], source=r['file'], offset=[ox, oy]))
    print(json.dumps(dict(scale=scale, ground_rows=ground, frames=log), indent=1))


if __name__ == '__main__':
    main()
