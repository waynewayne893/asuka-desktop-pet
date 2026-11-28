#!/usr/bin/env python3
"""Asuka Summer Dress (asuka-summer) — T3 static master standardization.

ONLY rescales/places the user-provided master into a 192x208 cell. It draws,
repaints or redesigns nothing. Method follows Rei's frozen `sample()` in
rei-desktop-pet 02_标准化母版/build_static_masters.py (Pillow RGBA Lanczos,
uniform float source box, alpha<8 cleared), but with the target height and
anchor passed as parameters.

Usage:
  python3 tools/build_static_master.py --source references/asuka-summer-user-master_original.png \
      --asuka-sheet <path>/delivery/asuka-v2_20261026/asuka-school/spritesheet.webp \
      --asuka-sheet2 <path>/delivery/asuka-v2_20261026/asuka-work/spritesheet.webp \
      --out-root .
Requires: Python 3.11+, Pillow, numpy.
"""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

CELL = (192, 208)
LIGHT, DARK = '#f0f3f9', '#263242'
ALPHA_CLEAR_BELOW = 8      # same rule as Rei P3
ALPHA_VISIBLE = 128        # threshold for "visible body" bbox, same as Rei


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def bbox_a(im, thr=ALPHA_VISIBLE):
    a = np.asarray(im.getchannel('A'))
    ys, xs = np.nonzero(a >= thr)
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def derive_rgba(src):
    """Derived RGBA master: alpha<8 cleared with RGB zeroed. Nothing else changes."""
    arr = np.array(src.convert('RGBA'))
    low = arr[..., 3] < ALPHA_CLEAR_BELOW
    n_changed = int(np.count_nonzero(low & (arr[..., 3] > 0)))   # alpha 1..7 pixels cleared
    arr[low] = 0
    return Image.fromarray(arr), n_changed


def fit_cell(im, height, anchor):
    l, t, r, b = bbox_a(im)
    a = np.asarray(im.getchannel('A'))[b - min(26, b - t):b, :]
    _, cols = np.nonzero(a >= ALPHA_VISIBLE)
    foot_x = (int(cols.min()) + int(cols.max()) + 1) / 2
    scale = height / (b - t)
    pad = max(im.size)
    padded = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad))
    padded.paste(im, (pad, pad))
    x0 = pad + foot_x - anchor[0] / scale
    y0 = pad + b - anchor[1] / scale
    box = (x0, y0, x0 + CELL[0] / scale, y0 + CELL[1] / scale)
    cell = padded.resize(CELL, Image.Resampling.LANCZOS, box=box)
    raw = np.array(cell)
    raw[raw[..., 3] < ALPHA_CLEAR_BELOW] = 0
    cell = Image.fromarray(raw)
    return cell, {
        'source_alpha128_bbox': [l, t, r, b], 'source_foot_axis_x': foot_x, 'scale': scale,
        'target_visible_height_px': height, 'foot_anchor_xy': list(anchor),
        'filter': 'Pillow RGBA Lanczos (premultiplied), uniform float source box, alpha<8 cleared',
        'output_alpha128_bbox': list(bbox_a(cell)),
        'output_nonzero_alpha_bbox': list(cell.getbbox()),
    }


def over(im, color):
    bg = Image.new('RGBA', im.size, color)
    bg.alpha_composite(im)
    return bg


def up4(im):
    return im.resize((im.width * 4, im.height * 4), Image.Resampling.NEAREST)


def asuka_cell(sheet, r=0, c=0):
    s = Image.open(sheet).convert('RGBA')
    return s.crop((c * 192, r * 208, (c + 1) * 192, (r + 1) * 208))


def font(sz):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',):
        try:
            return ImageFont.truetype(p, sz)
        except OSError:
            pass
    return ImageFont.load_default()


def guides(im, anchor, scale=1):
    d = ImageDraw.Draw(im)
    w, h = im.size
    ay = anchor[1] * scale
    d.line([(0, ay), (w, ay)], fill=(255, 0, 80, 255), width=1)
    d.line([(anchor[0] * scale, ay - 6 * scale), (anchor[0] * scale, ay + 6 * scale)], fill=(255, 0, 80, 255), width=1)
    d.rectangle([0, 0, w - 1, h - 1], outline=(0, 160, 255, 255))
    return im


def sheet(tiles, labels, bgcolor, scale, anchor=(96, 195)):
    f = font(12)
    tw, th = CELL[0] * scale, CELL[1] * scale
    pad = 8
    out = Image.new('RGBA', (len(tiles) * (tw + pad) + pad, th + 2 * pad + 40), bgcolor)
    d = ImageDraw.Draw(out)
    txt = (255, 255, 255, 255) if bgcolor == DARK else (20, 20, 20, 255)
    for i, (t, lab) in enumerate(zip(tiles, labels)):
        x = pad + i * (tw + pad)
        tile = over(t, bgcolor)
        if scale > 1:
            tile = up4(tile)
        tile = guides(tile, anchor, scale)
        out.paste(tile, (x, pad + 40))
        for k, line in enumerate(lab.split('\n')):
            d.text((x, pad + k * 14), line, fill=txt, font=f)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', required=True)
    ap.add_argument('--asuka-sheet')
    ap.add_argument('--asuka-sheet2')
    ap.add_argument('--out-root', default='.')
    ap.add_argument('--height', type=int, default=196)
    ap.add_argument('--anchor', type=int, nargs=2, default=(96, 202))
    ap.add_argument('--alt-height', type=int, default=188)
    ap.add_argument('--alt-anchor-y', type=int, default=195)
    a = ap.parse_args()
    root = Path(a.out_root)
    (root / 'masters').mkdir(exist_ok=True); (root / 'qa').mkdir(exist_ok=True)
    src = Image.open(a.source)
    derived, _ = derive_rgba(src)
    derived.save(root / 'masters/asuka-summer-derived-rgba_master.png', optimize=False)
    cell, info = fit_cell(derived, a.height, tuple(a.anchor))
    cell.save(root / 'masters/asuka-summer-cell-192x208.png')
    alt, alt_info = fit_cell(derived, a.alt_height, (96, a.alt_anchor_y))
    alt.save(root / 'qa/_alt_rei188_cell-192x208_PREVIEW_ONLY.png')
    # previews
    for name, color in (('light', LIGHT), ('dark', DARK)):
        over(cell, color).convert('RGB').save(root / f'qa/summer_native_192x208_{name}.png')
        up4(over(cell, color)).convert('RGB').save(root / f'qa/summer_4x_nearest_{name}.png')
    if a.asuka_sheet:
        tiles = [cell, alt, asuka_cell(a.asuka_sheet)]
        labels = [f'asuka-summer (approved size)\n{a.height}px / anchor {tuple(a.anchor)}', f'summer ALT Rei 188 (preview)\n{a.alt_height}px / y={a.alt_anchor_y}', 'asuka-school idle R0C0\n(existing delivery)']
        if a.asuka_sheet2:
            tiles.append(asuka_cell(a.asuka_sheet2)); labels.append('asuka-work idle R0C0\n(existing delivery)')
        for name, color in (('light', LIGHT), ('dark', DARK)):
            sheet(tiles, labels, color, 1, tuple(a.anchor)).convert('RGB').save(root / f'qa/compare_vs_asuka_native_{name}.png')
            sheet(tiles, labels, color, 4, tuple(a.anchor)).convert('RGB').save(root / f'qa/compare_vs_asuka_4x_nearest_{name}.png')
    json.dump({'primary': info, 'alt_preview_only': alt_info}, open(root / 'qa/fit_params.json', 'w'), indent=2)
    print(json.dumps({'primary': info, 'alt': alt_info}, indent=1))


if __name__ == '__main__':
    main()
