# V_T4B_R2_QA_REPORT — running-left revision (v21) after Codex commit `4db66b5`

Generated 2026-11-28 (America/Tijuana). **Script/visual-inspection results only. No art PASS, no runtime PASS.** Nothing pushed.

## Source
- Repo `waynewayne893/asuka-desktop-pet`, branch `variant/asuka-summer-init`.
- Fast-forwarded `/workspace/eva-pets-work/asuka` from `0bd9e6089feff5d9dd2c4ffdcbbdcd10e046fc0d` (our QA archive) to **`4db66b5bca51109a092463c9744057f77168d26e`** (`4db66b5`, "art: deliver summer batch 3 and left run revision candidates", author Codex, 2026-11-28 04:10:27 -0800).
- Single new commit since `0bd9e60`. **T4-B was not modified** (waving / jumping / running / the v9 running-left delivery under `delivery/ASUKA-SUMMER-T4-B/` are byte-identical). Approved batch-1 `frames/`, docs, and `qa/T4_BATCH2_3534F1D/` were also untouched.
- All new files live under `variants/asuka-summer/delivery/ASUKA-SUMMER-T4-C/`.

## What changed (since `0bd9e60`)
Codex delivered more than the requested running-left revision.

1. **running-left revision candidates v13–v22** (10 raw strips + prompts). Selected: **v21**. 8 frames at 269×724, shared y origin 0, cropped from `raw/running-left-v21.png` (2172×724). Codex’s own status: “返修候选 v21。摆臂节奏与单表较明确，接触腿换侧未通过目检，待返修后验收。” v22 was kept only as a rejected attempt (lead-leg still failed; contact soles 3 px apart).
2. **Unexpected batch-3 candidates** in the same commit (not requested by the running-left revision note; not QA’d in this pass beyond an inventory):
   - `failed` 8 frames, selected v2 (v1 rejected), canvas 273×724, y=0, all 8 sha256 match.
   - `waiting` 6, v1, 341×724, y=0, hashes match.
   - `review` 6, v1, 359×724, y=0, hashes match.
   - `gaze` 16 directions from four strips (a0/a1/b0/b1; cardinals and an earlier 8-frame strip rejected), canvases 366–385×724 (per-strip widths differ), y=0, all 16 hashes match. Codex asks for a native-size direction blind check.
   - Plus `HANDOFF.md`, `GENERATION_LOG.md`, `FRAME_SOURCES.json`, `SHA256SUMS.txt`, and Codex-made previews.

This report covers **running-left v21 only**. Batch 3 is inventoried, not art-reviewed.

## Intake integrity (v21)
- Raw sha256 `e4b9bf672fd64e009be40b34dca86e3c5a773b633f9902920933bcbf0e1a184b` matches `FRAME_SOURCES.json` and `raw_attempts`.
- All 8 frames: sha256 matches, and each is **byte-identical** to its manifest crop of the v21 strip. Shared canvas 269×724, `source_y_origin`=0.
- Frame edges have alpha 0 (no clipping). Neighbour crop boxes overlap 0–13 px but do not leak visible pixels.
- Command: `python3 tools/t4_batch2_qa.py --root . --incoming <staging of T4-C frames/running-left> --out /workspace/eva-pets-work/t4b/qa_r2/tool_out --state running-left`.
- Tool: **PASS_AUTOMATED**, errors=0, warnings=0. Normalization: `contact`, **scale 0.5255** (scale+translate only). Contact soles y=202 / 203 (`contact_bottom_diff_px`=1). Stand-frame heights 196–198 (target 196). Airborne lift **12.5 / 10.5 px** (frames 3 / 7). Neighbour-frame silhouette IoU 0.72–0.86 (smoother than v9’s 0.52–0.61).

## Arm phase vs required pendulum
Required near (watch, anatomical LEFT) arm, 0-based: 0 BACK, 1 back→mid, 2 mid, 3 FWD~70%, 4 FWD, 5 fwd→mid, 6 mid, 7 BACK~70%; far arm opposite.

| Frame | Required near arm | Observed (v21) | Far arm | vs v9 |
| ---: | --- | --- | --- | --- |
| 0 | BACK | BACK (watch at hip) | forward, bare | same assignment, cleaner |
| 1 | back→mid | back→mid (watch still rear, fist closer) | still forward, slightly lower | v9 was still fully back |
| 2 | mid | mid (watch at waist) | mid/low, also near waist (a bit bunched) | v9 was still back |
| 3 | FWD ~70% | FWD (watch clearly forward) | back, mostly hidden | v9 was already forward (abrupt) |
| 4 | FWD (contact) | FWD (peak, fist at chest) | back, pale fist at hip | same assignment |
| 5 | fwd→mid | fwd→mid (still in front, lower than 4) | tucked at waist, hidden | **fixed** (v9 had this arm back) |
| 6 | mid | mid (watch at waist) | forward | **fixed** (v9 had watch arm back) |
| 7 | BACK ~70% | BACK (watch at hip) | forward, bare | **fixed** (v9 had watch arm back) |

**Arm cycle is substantially fixed.** No hard 2→3 / 4→5 flip. Far-hand drawing is weaker in frames 1, 2 and 4 (small or stumpy fists) but the phase is readable.

## Watch (4x and 14x crops, looked at)
- Exactly **one** cherry-red watch on the **near anatomical LEFT** wrist in all 8 frames, with a visible case.
- Visible far (RIGHT) wrists in frames 0, 1, 2, 4, 6, 7 are **plain skin** — no second band, no v9-style red crease. Frames 3 and 5 have the far wrist occluded (behind the torso / skirt); no second band is visible around the occlusion.
- This was the other v9 defect; it looks resolved.

## Not a mirror of v7
- vs horizontally flipped approved v7: unshifted IoU 0.47–0.59, best-shift max **0.65** (v9 was as high as 0.83). Mean abs RGB diff in overlap 37–47. Fresh left-facing drawing; hair/skirt stream to screen-right; eyes left.

## Remaining issues
1. **Lead-leg swap not done (main remaining defect).** Required: frames 0–3 left/near leg leads, frames 4–7 right/far (darker) leg leads. In v21 the **light near leg leads in both halves**. Pairs 0/4, 1/5, 2/6, 3/7 are near-copies (leg-region IoU 0.82 / 0.86 / 0.75 / 0.68; whole-body 0.89 / 0.92 / 0.88 / 0.85 — closer than v9’s 0.55–0.71). Codex logged the same finding and said v21 is not an accepted replacement. v22 tried to swap depth and also failed.
2. **Hop is much smaller than v9:** airborne lift 10.5–12.5 px after normalize (~5–6% of body height) vs v9’s 32–33 px. Still off the ground, but a shallow skip rather than a clear running bounce. Source contact soles 566/568, flight 544/549.
3. **On-model notes:** only **one** red hair clip is visible in all 8 frames (the crown/rear one). The near, camera-facing clip is missing; Codex noted the far accessory is often hidden in profile, but the near clip should still read. Head heuristic (top → lowest blue) is **69 px** vs idle 59 / v9 59–62 / master 64 — the profile face looks slightly large next to the master. Dress/hair colour medians are close (dress a bit deeper, similar to v9). Choker, near shoulder bow, and red Mary Janes are present.
4. Contact sole lines differ by 1 px (202 vs 203). Minor.

## Verdict
**Needs another Codex revision**, focused on the **lead-leg swap** (and, if touching the strip, the low hop and the missing near-side hair clip).

The two defects that blocked v9 — the arm pendulum and the far-wrist red creases — look fixed in v21 and are worth the user looking at. This is not an art PASS. Codex already flagged the legs. A user who wants to accept the shallow hop / single clip / slightly larger profile head can say so and limit the next prompt to legs only.

## Previews
All under `/workspace/eva-pets-work/t4b/qa_r2/previews/`:
- `T4B_r2_v9_vs_v21_contact_2x.png` — best overview of the arm-cycle fix and the reused legs
- `T4B_r2_v21_wrist_crops_4x.png` — watch on near left, far wrists bare, pendulum
- `T4B_r2_v21_loop_3x.gif` — 120×7, 220 ms
- `T4B_r2_v21_legs_pairs_3x.png` — frames 0–3 vs 4–7, lead leg not swapped
- also: `T4B_r2_v21_far-wrist_14x.png`, `T4B_r2_v21_contact_2x_vs_master_idle.png`, `T4B_r2_v21_mirror_check_vs_flipped-v7_2x.png`

Normalized cells and the tool report: `/workspace/eva-pets-work/t4b/qa_r2/tool_out/`.

## Revision note for Codex (paste-ready)
```
Revise running-left only, starting from the current v21 candidate in delivery/ASUKA-SUMMER-T4-C/. Keep v21's arm cycle, watch placement, left-facing profile, scale, and hair/skirt streaming to screen-right. Do not touch waving, jumping, running, or the batch-3 failed/waiting/review/gaze files.

The v21 arm pendulum and the single near-wrist watch are acceptable. The far (anatomical RIGHT) wrist must stay plain skin in every frame, with no red crease or second band (v21 already does this — do not regress).

Fix these remaining problems:

1) Lead-leg swap (required, and the reason v21 is not accepted). Frames 1-4 (1-based): the LEFT / NEAR (lighter) leg leads. Frames 5-8: the RIGHT / FAR (slightly darker, overlapped) leg leads. In v21 the light near leg still leads in both halves; pairs 1/5, 2/6, 3/7, 4/8 are nearly the same leg drawing. Frame 5 must be a new drawing in which the darker far leg is the contacting front leg and the near leg trails. Keep that depth readable at 192x208. v22 already tried this and still failed — do not reuse those legs.

2) Airborne lift: frames 4 and 8 should be clearly off the ground, about 12-15% of body height (v21 is only ~11-12 px after normalize, vs ~32 px in the approved rightward run). Keep contact frames 1 and 5 on the same ground line (within 1 px).

3) Two red hair clips: the near, camera-facing clip must be visible in this left profile, in addition to the rear/crown clip. v21 shows only one clip.

Keep all previous rules (transparent background, no props/text, head size matching the master, one shared canvas and y origin, keep every raw version and log every attempt, no retouch/rescale). Commit as new versions (v23+) under delivery/ASUKA-SUMMER-T4-C/, update FRAME_SOURCES.json and GENERATION_LOG.md, push to variant/asuka-summer-init and report the commit SHA.
```
