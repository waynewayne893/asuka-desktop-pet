#!/usr/bin/env python3
"""T5: assemble the asuka-summer Codex Pets v2 extended atlas + package.

Protocol: rei-desktop-pet fix/p4d-package-integrity @58e9fe1, 06_共用工具/rei_atlas_tools.py
(ROW_SPECS / LOOK_DIRECTIONS / validate_atlas_image) and the p4d_assemble.py packaging
conventions (lossless exact WebP, R0C6 = exact copy of idle_00, <id>/pet.json +
<id>/spritesheet.webp, deterministic ZIP). Cells are pasted byte-for-byte (after zeroing
hidden RGB under alpha=0); no art is altered here.

usage:
  python3 tools/t5_assemble.py --root variants/asuka-summer \
      --rei-tools /path/to/rei/06_共用工具 --out variants/asuka-summer/package
"""
import argparse, hashlib, json, struct, sys, zipfile
from pathlib import Path
from PIL import Image, features
import PIL

PET = {
    "id": "asuka-summer",
    "displayName": "明日香·黄裙夏日版",
    "description": "明日香·黄裙夏日版 V1.0（Asuka Summer Dress）：沿用冻结黄裙母版，包含九种标准动画状态与十六个顺时针注视方向（Codex Pets v2）。",
    "spriteVersionNumber": 2,
    "spritesheetPath": "spritesheet.webp",
}
ZIP_DATE = (2026, 11, 28, 0, 0, 0)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def webp_header(path):
    d = Path(path).read_bytes()
    ok = d[:4] == b"RIFF" and d[8:12] == b"WEBP"
    chunks, pos = [], 12
    while pos + 8 <= len(d):
        t = d[pos:pos + 4].decode("ascii", "replace"); n = struct.unpack("<I", d[pos + 4:pos + 8])[0]
        chunks.append(t); pos += 8 + n + (n & 1)
    return {"ok": ok and "VP8L" in chunks and "VP8 " not in chunks, "chunks": chunks, "vp8l": "VP8L" in chunks}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--rei-tools", type=Path, required=True, help="dir containing rei_atlas_tools.py (rei @58e9fe1)")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    sys.path.insert(0, str(a.rei_tools)); import rei_atlas_tools as T

    fr = a.root / "frames"
    canvas = Image.new("RGBA", T.EXT_SIZE, (0, 0, 0, 0))
    expected = {}
    cells = []
    for state, row, n in T.ROW_SPECS:
        for c in range(n):
            p = fr / state / f"{state}_{c:02d}.png"
            im = Image.open(p); assert im.mode == "RGBA" and im.size == (T.CELL_W, T.CELL_H), (p, im.mode, im.size)
            cell = T.clear_transparent_rgb(im)
            canvas.paste(cell, (c * T.CELL_W, row * T.CELL_H)); expected[(row, c)] = cell.tobytes()
            cells.append({"row": row, "col": c, "state": state, "source": str(p.relative_to(a.root)), "source_sha256": sha(p),
                          "duration_ms": T.ROW_DURATIONS[state][c]})
    idle0 = T.clear_transparent_rgb(Image.open(fr / "idle" / "idle_00.png"))
    r0, c0 = T.EXT_NEUTRAL_CELL
    canvas.paste(idle0, (c0 * T.CELL_W, r0 * T.CELL_H)); expected[(r0, c0)] = idle0.tobytes()
    cells.append({"row": r0, "col": c0, "state": "neutral-ref", "source": "frames/idle/idle_00.png", "source_sha256": sha(fr / "idle" / "idle_00.png"),
                  "note": "exact unaltered copy of idle_00 (rei p4d convention)"})
    for spec in T.LOOK_DIRECTIONS:
        lab = spec["deg_label"].rstrip("°")
        p = fr / "look" / f"look_{lab}.png"
        im = Image.open(p); assert im.mode == "RGBA" and im.size == (T.CELL_W, T.CELL_H)
        cell = T.clear_transparent_rgb(im)
        canvas.paste(cell, (spec["col"] * T.CELL_W, spec["row"] * T.CELL_H)); expected[(spec["row"], spec["col"])] = cell.tobytes()
        cells.append({"row": spec["row"], "col": spec["col"], "state": "look", "deg": spec["deg_label"], "compass": spec["compass"],
                      "source": str(p.relative_to(a.root)), "source_sha256": sha(p)})
    canvas = T.clear_transparent_rgb(canvas)

    pid = PET["id"]; pkg = a.out / pid; pkg.mkdir(parents=True, exist_ok=True)
    png = a.out / f"{pid}-spritesheet-extended.png"; webp = pkg / "spritesheet.webp"; pj = pkg / "pet.json"
    canvas.save(png, format="PNG", optimize=True)
    canvas.save(webp, format="WEBP", lossless=True, quality=100, method=6, exact=True)
    pj.write_text(json.dumps(PET, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    val_png = T.validate_atlas_image(png, require_v2=True)
    val_webp = T.validate_atlas_image(webp, require_v2=True)
    hdr = webp_header(webp)
    with Image.open(png) as ip, Image.open(webp) as iw:
        ip.load(); iw.load()
        identical = ip.tobytes() == iw.tobytes() == canvas.tobytes()
        cell_exact = all(iw.crop((c * T.CELL_W, r * T.CELL_H, (c + 1) * T.CELL_W, (r + 1) * T.CELL_H)).tobytes() == b
                         for (r, c), b in expected.items())
        decoded_sha = hashlib.sha256(iw.tobytes()).hexdigest()

    zp = a.out / f"{pid}-codex-pet-v2.zip"
    entries = [(f"{pid}/pet.json", pj), (f"{pid}/spritesheet.webp", webp)]
    with zipfile.ZipFile(zp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for arc, src in entries:
            zi = zipfile.ZipInfo(arc, date_time=ZIP_DATE); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
            z.writestr(zi, src.read_bytes())
    with zipfile.ZipFile(zp) as z:
        zip_ok = z.testzip() is None and all(z.read(arc) == src.read_bytes() for arc, src in entries) and len(z.namelist()) == 2
    parsed = json.loads(pj.read_text(encoding="utf-8"))
    pet_checks = {"id": parsed.get("id") == pid, "spriteVersionNumber_2": parsed.get("spriteVersionNumber") == 2,
                  "spritesheetPath_webp": parsed.get("spritesheetPath") == "spritesheet.webp",
                  "required_keys": all(k in parsed for k in PET)}
    used = [c for c in val_webp["cells"] if c["used"]]
    structural_errors = [e for e in val_webp["errors"] if "opaque connected component" not in e]
    component_findings = [e for e in val_webp["errors"] if "opaque connected component" in e]
    report = {
        "pet_id": pid, "version": "1.0", "protocol": "rei-desktop-pet fix/p4d-package-integrity @58e9fe1 rei_atlas_tools.py",
        "python": sys.version.split()[0], "pillow": PIL.__version__, "libwebp": features.version("webp"),
        "webp_encoding": {"lossless": True, "quality": 100, "method": 6, "exact": True},
        "atlas_size": val_webp["size"], "active_cells": val_webp["active_cells"], "blank_cells": val_webp["blank_cells"],
        "rei_validate_png_ok": val_png["ok"], "rei_validate_webp_ok": val_webp["ok"],
        "rei_validate_errors": val_webp["errors"],
        "structural_errors_excluding_component_heuristic": structural_errors,
        "single_solid_component_findings": component_findings,
        "transparent_rgb_residue_pixels": val_webp["transparent_rgb_residue_pixels"],
        "webp_header": hdr, "png_webp_pixel_identical": identical, "every_cell_exact_copy_of_source": cell_exact,
        "r0c6_exact_copy_of_idle_00": expected[(r0, c0)] == Image.open(webp).crop((c0 * T.CELL_W, r0 * T.CELL_H, (c0 + 1) * T.CELL_W, (r0 + 1) * T.CELL_H)).tobytes(),
        "decoded_rgba_sha256": decoded_sha, "pet_json_checks": pet_checks, "zip_ok": zip_ok,
        "files": {str(p.relative_to(a.out)): {"bytes": p.stat().st_size, "sha256": sha(p)} for p in (png, webp, pj, zp)},
        "cells": cells, "validator_cells": val_webp["cells"],
    }
    (a.out / "T5_ASSEMBLY_REPORT.json").write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    summary = {k: report[k] for k in ("atlas_size", "active_cells", "blank_cells", "rei_validate_webp_ok", "structural_errors_excluding_component_heuristic",
                                      "single_solid_component_findings", "transparent_rgb_residue_pixels", "png_webp_pixel_identical",
                                      "every_cell_exact_copy_of_source", "r0c6_exact_copy_of_idle_00", "pet_json_checks", "zip_ok", "files")}
    summary["webp_vp8l"] = hdr
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    ok = not structural_errors and identical and cell_exact and zip_ok and all(pet_checks.values()) and hdr["ok"]
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
