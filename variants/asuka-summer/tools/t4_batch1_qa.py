#!/usr/bin/env python3
"""T4 batch-1 QA for asuka-summer (idle 6 + running-right 8 only).

Normalizes user-supplied frames, checks transparent edges and inter-frame
consistency, and writes native/4x previews plus QA records.

This script does NOT generate or redraw character artwork. Frames must come
from the user's own or authorized pipeline. The frozen master is read-only.

Cell / edge checks adapt the public geometry and analyze_cell rules from
rei-desktop-pet 06_共用工具/rei_atlas_tools.py (stdlib + Pillow; no hatch-pet
code). Placement follows tools/build_static_master.py (Lanczos, 196 px,
foot anchor (96, 202), alpha<8 cleared).

Usage:
  python3 tools/t4_batch1_qa.py --root variants/asuka-summer
  python3 tools/t4_batch1_qa.py --root variants/asuka-summer --selftest
  python3 tools/t4_batch1_qa.py --root variants/asuka-summer --state idle --normalize auto
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tempfile
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

CELL = (192, 208)
LIGHT, DARK = "#f0f3f9", "#263242"
STATES_DEFAULT = ("idle", "running-right")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def load_config(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def bbox_a(arr_or_im, thr: int = 128):
    if isinstance(arr_or_im, Image.Image):
        a = np.asarray(arr_or_im.getchannel("A"))
    else:
        a = arr_or_im if arr_or_im.ndim == 2 else arr_or_im[..., 3]
    ys, xs = np.nonzero(a >= thr)
    if len(xs) == 0:
        return None
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def clear_low_alpha(im: Image.Image, below: int = 8) -> tuple[Image.Image, int]:
    arr = np.array(im.convert("RGBA"))
    low = arr[..., 3] < below
    n = int(np.count_nonzero(low & (arr[..., 3] > 0)))
    arr[low] = 0
    return Image.fromarray(arr), n


def foot_metrics(im: Image.Image, thr: int = 128) -> dict:
    bb = bbox_a(im, thr)
    if bb is None:
        return {"bbox": None, "height": 0, "width": 0, "foot_x": None, "foot_y": None}
    l, t, r, b = bb
    a = np.asarray(im.getchannel("A"))
    band = a[b - min(26, b - t) : b, :]
    _, cols = np.nonzero(band >= thr)
    foot_x = (int(cols.min()) + int(cols.max()) + 1) / 2.0 if len(cols) else (l + r) / 2.0
    return {
        "bbox": [l, t, r, b],
        "height": b - t,
        "width": r - l,
        "foot_x": foot_x,
        "foot_y": b,
    }


def fit_cell(im: Image.Image, height: int, anchor: tuple[int, int], thr: int = 128, clear_below: int = 8) -> tuple[Image.Image, dict]:
    """Place a source image into a 192x208 cell (same method as build_static_master.py)."""
    im, n_cleared = clear_low_alpha(im, clear_below)
    metrics = foot_metrics(im, thr)
    if metrics["bbox"] is None:
        raise ValueError("no visible pixels (alpha>=128) to fit")
    l, t, r, b = metrics["bbox"]
    foot_x = metrics["foot_x"]
    scale = height / (b - t)
    pad = max(im.size)
    padded = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad))
    padded.paste(im, (pad, pad))
    x0 = pad + foot_x - anchor[0] / scale
    y0 = pad + b - anchor[1] / scale
    box = (x0, y0, x0 + CELL[0] / scale, y0 + CELL[1] / scale)
    cell = padded.resize(CELL, Image.Resampling.LANCZOS, box=box)
    cell, n2 = clear_low_alpha(cell, clear_below)
    out = foot_metrics(cell, thr)
    out.update({
        "source_bbox": [l, t, r, b],
        "source_foot_x": foot_x,
        "scale": scale,
        "alpha_cleared_px": n_cleared + n2,
        "filter": "Pillow RGBA Lanczos, uniform float box, alpha<8 cleared",
    })
    return cell, out


def count_8_connected(mask: np.ndarray) -> int:
    """8-connected component count on a boolean 2D mask (adapted from rei_atlas_tools)."""
    h, w = mask.shape
    seen = np.zeros(mask.shape, dtype=bool)
    n = 0
    for y in range(h):
        for x in range(w):
            if not mask[y, x] or seen[y, x]:
                continue
            n += 1
            q = deque([(x, y)])
            seen[y, x] = True
            while q:
                cx, cy = q.popleft()
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        if dx == 0 and dy == 0:
                            continue
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < w and 0 <= ny < h and mask[ny, nx] and not seen[ny, nx]:
                            seen[ny, nx] = True
                            q.append((nx, ny))
    return n


def hsv_arrays(rgb: np.ndarray):
    r, g, b = rgb[..., 0] / 255.0, rgb[..., 1] / 255.0, rgb[..., 2] / 255.0
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    df = mx - mn + 1e-9
    h = np.zeros_like(mx)
    h = np.where((mx == r) & (df > 1e-9), (g - b) / df % 6, h)
    h = np.where((mx == g) & (df > 1e-9), (b - r) / df + 2, h)
    h = np.where((mx == b) & (df > 1e-9), (r - g) / df + 4, h)
    H = h / 6.0
    S = np.where(mx == 0, 0, df / (mx + 1e-9))
    return H, S, mx


def color_mask(rgb, al, spec, vis_thr=128):
    H, S, V = hsv_arrays(rgb)
    yy, xx = np.indices(al.shape)
    vis = al >= vis_thr
    y0, y1 = spec["y_range"]
    x0, x1 = spec["x_range"]
    geo = vis & (yy >= y0) & (yy <= y1) & (xx >= x0) & (xx <= x1) & (S >= spec["s_min"]) & (V >= spec["v_min"])
    if "h_range" in spec:
        lo, hi = spec["h_range"]
        hue = (H >= lo) & (H <= hi)
    else:
        lo, hi = spec["h_range_wrap"]
        hue = (H <= lo) | (H >= hi)
    return geo & hue


def rgb_delta(a, b) -> float:
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    return float(np.sqrt(np.sum((a - b) ** 2)))


def analyze_edge(im: Image.Image, cfg: dict) -> dict:
    """Transparent-edge + structure check. Hard errors listed in 'errors'."""
    errors, warnings = [], []
    if im.mode != "RGBA" or im.size != tuple(cfg["cell"]):
        return {
            "errors": [f"expected RGBA {tuple(cfg['cell'])}, got {im.mode} {im.size}"],
            "warnings": [],
        }
    arr = np.array(im)
    rgb, al = arr[..., :3], arr[..., 3]
    hidden = int(np.count_nonzero((al == 0) & rgb.any(-1)))
    border = int(
        (al[0] > 0).sum() + (al[-1] > 0).sum() + (al[1:-1, 0] > 0).sum() + (al[1:-1, -1] > 0).sum()
    )
    solid = al >= cfg["alpha_visible"]
    partial = (al > 0) & (al < 255)
    n_solid = int(solid.sum())
    n_partial = int(partial.sum())
    comps = count_8_connected(solid) if n_solid else 0
    if hidden:
        errors.append(f"non-zero RGB hidden in transparent pixels ({hidden} px)")
    if border:
        errors.append(f"non-transparent pixel on cell border ({border} px)")
    if n_solid < 100:
        errors.append(f"foreground too sparse ({n_solid} solid pixels)")
    if comps != 1:
        msg = f"expected 1 opaque connected component, got {comps}"
        if cfg.get("hard_fail_on_multi_component"):
            errors.append(msg)
        else:
            warnings.append(msg + " (warning only; long hair wisps often split components)")

    # fringe / halo: semi-transparent band near solid
    dil = solid.copy()
    # 3px binary dilation without scipy
    for _ in range(3):
        pad = np.pad(dil, 1, mode="constant")
        dil = False
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                dil = dil | pad[1 + dy : 1 + dy + solid.shape[0], 1 + dx : 1 + dx + solid.shape[1]]
    semi = (al >= cfg["alpha_clear_below"]) & (al < 250) & dil & ~solid
    near_white = int((semi & (rgb.min(-1) > 225)).sum())
    halo_warn = cfg["tolerances"]["near_white_halo_warn"]
    halo_hard = cfg["tolerances"]["near_white_halo_hard"]
    if near_white >= halo_hard:
        errors.append(f"near-white halo {near_white} px exceeds hard limit {halo_hard}")
    elif near_white >= halo_warn:
        warnings.append(f"near-white halo {near_white} px exceeds warn limit {halo_warn}")

    metrics = foot_metrics(im, cfg["alpha_visible"])
    return {
        "sha256": sha256_bytes(im.tobytes()),
        "hidden_rgb_px": hidden,
        "border_non_transparent_px": border,
        "solid_px": n_solid,
        "partial_alpha_px": n_partial,
        "solid_components": comps,
        "near_white_halo_px": near_white,
        "metrics": metrics,
        "errors": errors,
        "warnings": warnings,
    }


def color_checks(im: Image.Image, cfg: dict) -> dict:
    arr = np.array(im.convert("RGBA"))
    rgb, al = arr[..., :3], arr[..., 3]
    out = {}
    errors, warnings = [], []
    for name, spec in cfg["colors"].items():
        mask = color_mask(rgb, al, spec, cfg["alpha_visible"])
        n = int(mask.sum())
        mean = [round(float(x), 2) for x in (rgb[mask].mean(0) if n else [0, 0, 0])]
        delta = rgb_delta(mean, spec["master_mean_rgb"]) if n else None
        item = {"pixels": n, "mean_rgb": mean, "delta_vs_master": delta, "min_pixels": spec["min_pixels"]}
        if n < spec["min_pixels"]:
            errors.append(f"{name}: only {n} px (min {spec['min_pixels']})")
        elif delta is not None and delta >= spec["hard_delta"]:
            errors.append(f"{name}: colour delta {delta:.1f} exceeds hard {spec['hard_delta']}")
        elif delta is not None and delta >= spec["warn_delta"]:
            warnings.append(f"{name}: colour delta {delta:.1f} exceeds warn {spec['warn_delta']}")
        out[name] = item
    out["errors"] = errors
    out["warnings"] = warnings
    return out


def consistency(frames: list[dict], state: str, cfg: dict) -> dict:
    tol = cfg["tolerances"][state]
    heights = [f["edge"]["metrics"]["height"] for f in frames]
    foot_x = [f["edge"]["metrics"]["foot_x"] for f in frames]
    foot_y = [f["edge"]["metrics"]["foot_y"] for f in frames]
    med_h = float(np.median(heights))
    med_x = float(np.median(foot_x))
    med_y = float(np.median(foot_y))
    errors, warnings, per = [], [], []
    master_h = cfg["visible_height_px"]
    master_x, master_y = cfg["foot_anchor_xy"]

    def flag(label, value, warn, hard, errors=errors, warnings=warnings):
        if value >= hard:
            errors.append(f"{label}: {value:.2f} >= hard {hard}")
        elif value >= warn:
            warnings.append(f"{label}: {value:.2f} >= warn {warn}")

    for i, f in enumerate(frames):
        dh = abs(f["edge"]["metrics"]["height"] - med_h)
        dx = abs(f["edge"]["metrics"]["foot_x"] - med_x)
        dy = abs(f["edge"]["metrics"]["foot_y"] - med_y)
        vs_h = abs(f["edge"]["metrics"]["height"] - master_h)
        rec = {"index": i, "d_height_vs_median": dh, "d_foot_x_vs_median": dx, "d_foot_y_vs_median": dy, "d_height_vs_master": vs_h}
        per.append(rec)
        flag(f"frame {i:02d} height drift vs median", dh, tol["height_warn_px"], tol["height_hard_px"])
        flag(f"frame {i:02d} foot_x jitter vs median", dx, tol["foot_x_warn_px"], tol["foot_x_hard_px"])
        flag(f"frame {i:02d} foot_y jitter vs median", dy, tol["foot_y_warn_px"], tol["foot_y_hard_px"])
        flag(f"frame {i:02d} height vs frozen master {master_h}px", vs_h, tol["vs_master_height_warn_px"], tol["vs_master_height_hard_px"])
    return {
        "median_height": med_h,
        "median_foot_x": med_x,
        "median_foot_y": med_y,
        "master_height": master_h,
        "master_foot_anchor": [master_x, master_y],
        "per_frame": per,
        "errors": errors,
        "warnings": warnings,
    }


def over(im: Image.Image, color) -> Image.Image:
    bg = Image.new("RGBA", im.size, color)
    bg.alpha_composite(im)
    return bg


def up4(im: Image.Image) -> Image.Image:
    return im.resize((im.width * 4, im.height * 4), Image.Resampling.NEAREST)


def font(sz: int):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        try:
            return ImageFont.truetype(p, sz)
        except OSError:
            pass
    return ImageFont.load_default()


def save_animation(frames: list[Image.Image], durations: list[int], path: Path, bg, scale: int = 1):
    path.parent.mkdir(parents=True, exist_ok=True)
    seq = []
    for im in frames:
        tile = over(im, bg).convert("RGBA")
        if scale > 1:
            tile = up4(tile)
        seq.append(tile.convert("RGB"))
    # durations are ms
    ext = path.suffix.lower()
    if ext == ".gif":
        seq[0].save(path, save_all=True, append_images=seq[1:], duration=durations, loop=0, disposal=2, optimize=False)
    elif ext == ".webp":
        seq[0].save(path, save_all=True, append_images=seq[1:], duration=durations, loop=0, lossless=True, method=0)
    elif ext == ".png":
        # APNG
        seq[0].save(path, save_all=True, append_images=seq[1:], duration=durations, loop=0, format="PNG")
    else:
        raise ValueError(f"unsupported animation format: {path}")


def contact_sheet(frames: list[Image.Image], labels: list[str], bg, scale: int, anchor) -> Image.Image:
    fnt = font(11)
    tw, th = CELL[0] * scale, CELL[1] * scale
    pad = 8
    header = 28
    out = Image.new("RGBA", (len(frames) * (tw + pad) + pad, th + 2 * pad + header), bg)
    d = ImageDraw.Draw(out)
    txt = (255, 255, 255, 255) if bg == DARK else (20, 20, 20, 255)
    ax, ay = anchor
    for i, (im, lab) in enumerate(zip(frames, labels)):
        x = pad + i * (tw + pad)
        tile = over(im, bg)
        if scale > 1:
            tile = up4(tile)
        draw = ImageDraw.Draw(tile)
        draw.line([(0, ay * scale), (tile.width, ay * scale)], fill=(255, 0, 80, 255), width=1)
        draw.line([(ax * scale, ay * scale - 6 * scale), (ax * scale, ay * scale + 6 * scale)], fill=(255, 0, 80, 255), width=1)
        draw.rectangle([0, 0, tile.width - 1, tile.height - 1], outline=(0, 160, 255, 255))
        out.paste(tile, (x, pad + header))
        d.text((x, 6), lab, fill=txt, font=fnt)
    return out


def expected_names(state: str, cfg: dict) -> list[str]:
    spec = cfg["states"][state]
    return [f"{spec['prefix']}_{i:02d}.png" for i in range(spec["count"])]


def find_incoming(incoming_dir: Path, state: str, cfg: dict) -> list[Path] | None:
    if not incoming_dir.is_dir():
        return None
    files = sorted(
        p for p in incoming_dir.iterdir()
        if p.is_file() and p.suffix.lower() in {".png", ".webp"} and not p.name.startswith(".")
    )
    if not files:
        return None
    wanted = expected_names(state, cfg)
    by_name = {p.name: p for p in files}
    if all(n in by_name for n in wanted):
        return [by_name[n] for n in wanted]
    if len(files) == cfg["states"][state]["count"]:
        return files  # sorted order as playback order
    return files  # caller will error on count


def load_or_normalize(path: Path, mode: str, cfg: dict) -> tuple[Image.Image, dict]:
    im = Image.open(path).convert("RGBA")
    info = {"source": str(path), "source_size": list(im.size), "source_mode": Image.open(path).mode, "normalize": mode}
    already = im.size == tuple(cfg["cell"])
    if mode == "none" or (mode == "auto" and already):
        im, n = clear_low_alpha(im, cfg["alpha_clear_below"])
        if im.size != tuple(cfg["cell"]):
            raise ValueError(f"{path.name}: --normalize {mode} requires {tuple(cfg['cell'])}, got {im.size}")
        info["applied"] = "keep-sized, alpha<8 cleared"
        info["alpha_cleared_px"] = n
        info["metrics"] = foot_metrics(im, cfg["alpha_visible"])
        return im, info
    # fit
    cell, meta = fit_cell(
        im,
        cfg["visible_height_px"],
        tuple(cfg["foot_anchor_xy"]),
        cfg["alpha_visible"],
        cfg["alpha_clear_below"],
    )
    info["applied"] = "fit_cell"
    info.update(meta)
    return cell, info


def write_previews(state: str, frames: list[Image.Image], out_dir: Path, cfg: dict) -> list[str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    durs = cfg["states"][state]["durations_ms"]
    written = []
    anchor = tuple(cfg["foot_anchor_xy"])
    labels = [f"{state}_{i:02d}" for i in range(len(frames))]
    for bg_name, bg in (("light", LIGHT), ("dark", DARK)):
        for scale, tag in ((1, "native"), (4, "4x")):
            sheet = contact_sheet(frames, labels, bg, scale, anchor)
            p = out_dir / f"{state}_{tag}_contact_{bg_name}.png"
            sheet.convert("RGB").save(p)
            written.append(str(p))
            for ext in (".gif", ".webp", ".png"):
                kind = {".gif": "gif", ".webp": "webp", ".png": "apng"}[ext]
                p = out_dir / f"{state}_{tag}_{kind}_{bg_name}{ext}"
                save_animation(frames, durs, p, bg, scale)
                written.append(str(p))
    return written


def write_qa_markdown(state: str, report: dict, path: Path, cfg: dict):
    lines = [
        f"# T4 batch-1 QA record — `{state}`",
        "",
        f"- Status: **{report['verdict']}**",
        f"- Frames: {report['frame_count']} / {cfg['states'][state]['count']}",
        f"- Hard errors: {len(report['errors'])}",
        f"- Warnings: {len(report['warnings'])}",
        f"- Normalize: `{report.get('normalize')}`",
        "",
        "## Automated checks",
        "",
        "### Per-frame edge / structure",
        "",
        "| # | file | hidden RGB | border | components | halo (near-white) | height | foot (x,y) | errors |",
        "| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |",
    ]
    for f in report["frames"]:
        m = f["edge"]["metrics"]
        lines.append(
            f"| {f['index']:02d} | `{f['name']}` | {f['edge']['hidden_rgb_px']} | {f['edge']['border_non_transparent_px']} | "
            f"{f['edge']['solid_components']} | {f['edge']['near_white_halo_px']} | {m.get('height')} | "
            f"({m.get('foot_x'):.1f},{m.get('foot_y')}) | {'; '.join(f['edge']['errors']) or '—'} |"
        )
    cons = report["consistency"]
    lines += [
        "",
        "### Inter-frame consistency",
        "",
        f"- Median height / foot: {cons['median_height']} px / ({cons['median_foot_x']:.2f}, {cons['median_foot_y']:.2f})",
        f"- Frozen master: {cons['master_height']} px / {cons['master_foot_anchor']}",
        "",
    ]
    if cons["errors"] or cons["warnings"]:
        for e in cons["errors"]:
            lines.append(f"- HARD: {e}")
        for w in cons["warnings"]:
            lines.append(f"- WARN: {w}")
    else:
        lines.append("- No automated consistency errors or warnings.")
    lines += [
        "",
        "### Key colours vs frozen master",
        "",
        "| Frame | feature | pixels | mean RGB | Δ vs master |",
        "| ---: | --- | ---: | --- | ---: |",
    ]
    for f in report["frames"]:
        for name, item in f["colors"].items():
            if name in {"errors", "warnings"}:
                continue
            lines.append(
                f"| {f['index']:02d} | {name} | {item['pixels']} | {item['mean_rgb']} | "
                f"{item['delta_vs_master'] if item['delta_vs_master'] is not None else '—'} |"
            )
    lines += [
        "",
        "## Manual review",
        "",
        "Copy rows from `qa/T4_BATCH1_QA_TEMPLATE.md`. Automated PASS is not a substitute for user art sign-off.",
        "",
        "### Errors / warnings (full list)",
        "",
    ]
    if report["errors"]:
        for e in report["errors"]:
            lines.append(f"- HARD: {e}")
    else:
        lines.append("- (no hard errors)")
    for w in report["warnings"]:
        lines.append(f"- WARN: {w}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def qa_state(root: Path, state: str, cfg: dict, normalize: str, write_normalized: bool, preview_dir: Path) -> dict:
    dest = root / "frames" / state
    incoming = root / "frames" / "_incoming" / state
    names = expected_names(state, cfg)
    n_exp = cfg["states"][state]["count"]
    errors, warnings = [], []
    sources = []

    dest_present = [dest / n for n in names if (dest / n).is_file()]
    inc = find_incoming(incoming, state, cfg)

    if len(dest_present) == n_exp and (inc is None or normalize == "none"):
        paths = [dest / n for n in names]
        origin = "frames/<state> (already named)"
    elif inc is not None:
        if len(inc) != n_exp:
            return {
                "state": state,
                "verdict": "FAIL",
                "frame_count": len(inc),
                "errors": [f"{state}: incoming has {len(inc)} image(s), expected {n_exp}"],
                "warnings": [],
                "frames": [],
                "normalize": normalize,
            }
        paths = inc
        origin = "frames/_incoming/<state>"
    elif dest_present:
        return {
            "state": state,
            "verdict": "FAIL",
            "frame_count": len(dest_present),
            "errors": [f"{state}: found {len(dest_present)} of {n_exp} expected files in frames/{state}/: "
                       + ", ".join(n for n in names if (dest / n).is_file())],
            "warnings": [],
            "frames": [],
            "normalize": normalize,
        }
    else:
        return {
            "state": state,
            "verdict": "AWAITING_FRAMES",
            "frame_count": 0,
            "errors": [],
            "warnings": [f"{state}: no frames yet (expected {n_exp} in frames/{state}/ or frames/_incoming/{state}/)"],
            "frames": [],
            "normalize": normalize,
        }

    images = []
    frame_reports = []
    for i, path in enumerate(paths):
        try:
            im, norm = load_or_normalize(path, normalize, cfg)
        except Exception as exc:
            errors.append(f"{state} frame {i:02d} ({path.name}): {exc}")
            continue
        if write_normalized:
            dest.mkdir(parents=True, exist_ok=True)
            out_path = dest / names[i]
            im.save(out_path, format="PNG")
            stored = str(out_path.relative_to(root))
        else:
            stored = None
        edge = analyze_edge(im, cfg)
        colors = color_checks(im, cfg)
        errors.extend(f"{state} {names[i]}: {e}" for e in edge["errors"] + colors["errors"])
        warnings.extend(f"{state} {names[i]}: {w}" for w in edge["warnings"] + colors["warnings"])
        images.append(im)
        frame_reports.append({
            "index": i,
            "name": names[i],
            "source": str(path),
            "stored": stored,
            "normalize": norm,
            "edge": edge,
            "colors": colors,
        })

    cons = {"errors": [], "warnings": [], "per_frame": []}
    written = []
    if len(images) == n_exp:
        cons = consistency(frame_reports, state, cfg)
        errors.extend(f"{state}: {e}" for e in cons["errors"])
        warnings.extend(f"{state}: {w}" for w in cons["warnings"])
        written = write_previews(state, images, preview_dir / state, cfg)

    verdict = "FAIL" if errors else "PASS_AUTOMATED"
    return {
        "state": state,
        "verdict": verdict,
        "frame_count": len(images),
        "expected": n_exp,
        "origin": origin if images else None,
        "normalize": normalize,
        "frames": frame_reports,
        "consistency": cons,
        "previews": written,
        "errors": errors,
        "warnings": warnings,
    }


def run_selftest(root: Path, cfg: dict) -> int:
    """In-memory only. Uses the frozen master cell; writes nothing under frames/."""
    master_path = root / cfg["master_cell"]
    if not master_path.is_file():
        print("SELFTEST FAIL: frozen master cell missing:", master_path, file=sys.stderr)
        return 2
    master, _ = clear_low_alpha(Image.open(master_path).convert("RGBA"), cfg["alpha_clear_below"])
    print(f"selftest: loaded master {master_path} {master.size} {master.mode}")

    # 1) edge check on the real frozen cell
    edge = analyze_edge(master, cfg)
    colors = color_checks(master, cfg)
    if edge["errors"] or colors["errors"]:
        print("SELFTEST FAIL: frozen master itself failed checks:", edge["errors"], colors["errors"])
        return 2
    print(f"  master edge OK (hidden={edge['hidden_rgb_px']} border={edge['border_non_transparent_px']} "
          f"comps={edge['solid_components']} halo={edge['near_white_halo_px']})")
    print(f"  master colours OK: " + ", ".join(
        f"{k}={v['pixels']}px Δ={v['delta_vs_master']:.1f}" for k, v in colors.items() if k not in {"errors", "warnings"}
    ))

    # 2) six identical copies as idle — must PASS
    idle_frames = []
    for i in range(cfg["states"]["idle"]["count"]):
        idle_frames.append({
            "index": i,
            "name": f"idle_{i:02d}.png",
            "edge": analyze_edge(master.copy(), cfg),
            "colors": color_checks(master.copy(), cfg),
        })
    cons = consistency(idle_frames, "idle", cfg)
    if cons["errors"] or any(f["edge"]["errors"] for f in idle_frames):
        print("SELFTEST FAIL: identical copies should be consistent", cons["errors"])
        return 2
    print("  identical-idle consistency PASS")

    # 3) previews to a temp dir (not committed, not under frames/)
    with tempfile.TemporaryDirectory(prefix="t4-selftest-") as tmp:
        written = write_previews("idle", [master.copy() for _ in range(6)], Path(tmp) / "idle", cfg)
        if len(written) < 8:
            print("SELFTEST FAIL: expected preview files, got", len(written))
            return 2
        print(f"  previews written in temp ({len(written)} files) and discarded")

    # 4) injected hard failures must be detected
    bad_border = master.copy()
    px = bad_border.load()
    px[0, 0] = (255, 0, 0, 255)
    r = analyze_edge(bad_border, cfg)
    if not any("border" in e for e in r["errors"]):
        print("SELFTEST FAIL: border overflow not detected", r)
        return 2
    print("  injected border overflow detected")

    bad_hidden = master.copy()
    arr = np.array(bad_hidden)
    arr[10, 10] = (12, 34, 56, 0)
    r = analyze_edge(Image.fromarray(arr), cfg)
    if not any("hidden" in e for e in r["errors"]):
        print("SELFTEST FAIL: hidden RGB not detected", r)
        return 2
    print("  injected hidden RGB detected")

    shifted = Image.new("RGBA", CELL, (0, 0, 0, 0))
    shifted.paste(master, (0, -10))
    # build 5 good + 1 shifted
    mixed = []
    for i in range(5):
        mixed.append({"index": i, "name": f"idle_{i:02d}.png", "edge": analyze_edge(master.copy(), cfg), "colors": {}})
    mixed.append({"index": 5, "name": "idle_05.png", "edge": analyze_edge(shifted, cfg), "colors": {}})
    cons = consistency(mixed, "idle", cfg)
    if not cons["errors"]:
        print("SELFTEST FAIL: height/anchor drift not detected", cons)
        return 2
    print("  injected height/anchor drift detected:", cons["errors"][0])

    print("SELFTEST PASS")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="T4 batch-1 QA (idle + running-right) for asuka-summer")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--config", type=Path)
    ap.add_argument("--state", choices=["idle", "running-right", "all"], default="all")
    ap.add_argument("--normalize", choices=["auto", "fit", "none"], default="auto",
                    help="auto: keep 192x208 as-is (alpha cleared); fit: always resample to 196px/(96,202); none: require 192x208")
    ap.add_argument("--no-write-normalized", action="store_true",
                    help="Do not copy/write 192x208 PNG into frames/<state>/")
    ap.add_argument("--selftest", action="store_true",
                    help="Run in-memory tests on the frozen master cell; write nothing under frames/")
    args = ap.parse_args()
    root = args.root.resolve()
    cfg_path = args.config or (root / "tools" / "t4_batch1_config.json")
    cfg = load_config(cfg_path)

    if args.selftest:
        return run_selftest(root, cfg)

    states = STATES_DEFAULT if args.state == "all" else (args.state,)
    preview_dir = root / "qa" / "t4-batch1"
    reports = []
    overall_errors = []
    awaiting = []
    for state in states:
        rep = qa_state(
            root, state, cfg, args.normalize,
            write_normalized=not args.no_write_normalized,
            preview_dir=preview_dir,
        )
        reports.append(rep)
        qa_json = root / "qa" / f"T4_batch1_QA_{state}.json"
        qa_md = root / "qa" / f"T4_batch1_QA_{state}.md"
        if rep["verdict"] != "AWAITING_FRAMES":
            qa_json.write_text(json.dumps(rep, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            write_qa_markdown(state, rep, qa_md, cfg)
            print(f"{state}: {rep['verdict']}  errors={len(rep['errors'])} warnings={len(rep['warnings'])}  -> {qa_json.name}")
        else:
            awaiting.append(state)
            print(f"{state}: AWAITING_FRAMES ({cfg['states'][state]['count']} frames)")
        overall_errors.extend(rep["errors"])

    if awaiting and not any(r["verdict"] == "FAIL" for r in reports) and not any(r["verdict"] == "PASS_AUTOMATED" for r in reports):
        print("T4 batch-1 intake is ready; waiting for frames.")
        return 0
    if overall_errors:
        print(f"FAILED with {len(overall_errors)} hard error(s).", file=sys.stderr)
        for e in overall_errors:
            print(" -", e, file=sys.stderr)
        return 1
    print("T4 batch-1 automated QA passed (user art sign-off still required).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
