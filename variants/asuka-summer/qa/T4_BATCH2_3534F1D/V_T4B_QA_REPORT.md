# V_T4B_QA_REPORT — Asuka Summer T4-B (batch 2) local intake + QA

Generated 2026-11-28 (America/Tijuana). **Script/visual-inspection results only. No art PASS, no runtime PASS. Art approval is the user's.**
Nothing pushed, nothing modified in the repo; delivery was only read.

## Source
- Repo `waynewayne893/asuka-desktop-pet`, branch `variant/asuka-summer-init`, commit `3534f1d1503baa6e050c199bbab5e42d2f504afa` ("art: deliver asuka summer batch 2 animation strips"), base `44068c2`. Local checkout: `/workspace/eva-pets-work/asuka` (fast-forwarded). The commit only adds files under `variants/asuka-summer/delivery/ASUKA-SUMMER-T4-B/` (65 files); nothing else touched.
- Command: `python3 tools/t4_batch2_qa.py --root . --incoming delivery/ASUKA-SUMMER-T4-B --out /workspace/eva-pets-work/t4b/qa/tool_out --state batch2` (tool selftest also PASS).
- Normalization = tool recipe, scale + translate only (Lanczos, alpha<8 cleared): running-left `contact` s=0.5799; waving `planted` s=0.2941; jumping `contact` s=0.3072; running `planted` s=0.2945.

## Tool results (automated)
| State | Tool verdict | Errors | Warnings |
|---|---|---|---|
| running-left | PASS_AUTOMATED | 0 | 2 (frame 00: 3 small red components in arm zone / red candidates 72 px apart — "possible watch on both wrists, check") |
| waving | PASS_AUTOMATED | 0 | 0 |
| jumping | PASS_AUTOMATED | 0 | 2 (frames 01, 03: 2 opaque components — hair wisps) |
| running | PASS_AUTOMATED | 0 | 1 (frame 04: 2 components — hair wisps) |

## Intake integrity (delivery vs FRAME_SOURCES.json / GENERATION_LOG.md)
- All 4 selected raw files: sha256 matches manifest. All 23 delivered frames: sha256 matches manifest, and **each frame is byte-identical (RGBA) to its manifest crop box of the selected raw strip**. Prompt files for selected versions exist. All frame edge columns/rows have alpha 0 (no clipping).
- Canvas / shared y-origin (all `source_y_origin`=0, full strip height 724): running-left 278×724 ×8; waving 490×724 ×4; jumping 400×724 ×5; running 354×724 ×6. Raw strips 2172×724 RGBA (≈ 0.58× lower source resolution than v7's 4480×544 → running-left is upscaled less aggressively than v7 was downscaled; no visible softness problem at 192×208).
- Raw counts: running-left 12 raw+12 prompts; jumping 6+6; waving 1+1; running 1+1 — matches the claim.
- Alpha: raw strips have large true-transparent area (zero-alpha 50–75%), faint 1–7 alpha dust 5–9% (cleared by normalization); edge semi-alpha colour = hair colour (no white/black halo). Normalized frames: no halo/matte issues seen on light or dark.
- Log vs manifest consistency: running-left v9 soles 549/549/547/493/549/547/545/494 → lifts 56 / 55 px as logged; jumping v6 rows 690/690/607/656/690 → 83 / 34 px, apex 13.9% of 595 px as logged; rejected-version reasons are specific. Log does justify choices, **but running-left v9 is explicitly "selected for manual review" after 12 attempts, i.e. best-of-bad, not a clean pass.**
- Minor discrepancies: (1) `jumping_01` has sole row 690 (same as contact frames 0/4) yet is flagged `is_contact:false, is_airborne:false` (it is a grounded stretch/take-off pose — harmless, but contact list is [0,4] not [0,1,4]); (2) running-left crop boxes overlap horizontally with neighbours (e.g. 270–548 vs 0–278, 521–799 vs 270–548) — no neighbour pixels leak in (edge alpha 0, visually clean); (3) prompt files list "Ref 1" twice (cosmetic); (4) leading-leg labels for running-left are admitted as interpretation (frame 04 depth unclear) in the manifest; (5) the log says v9's retry note told Codex to give frame 5 its own drawing — it did, but see arm-cycle finding below.

## running-left (8 frames) — **NEEDS CODEX REVISION (recommended)**
Checks:
- **Not a mirror of v7**: vs horizontally flipped v7 (normalized cells), silhouette IoU per same-index frame 0.59–0.83 (max over all 64 pairs & best shifts 0.825); mean abs RGB diff in overlap 31–40; a true mirror would be ≈1.0 / ≈0. Visual overlay: `T4B_running-left_mirror_check_vs_flipped-v7_2x.png`. Pose family/timing is similar to v7 (as instructed — timing reference), art is freshly drawn, left-facing profile, eyes left, hair/skirt stream to screen-right ✓.
- Canvas/y-origin ✓. Contact soles 202/202 (frames 0,4); frames 1,2,5,6 at 201/200–201; airborne 3,7 lifted 33/32 px ✓.
- **Watch (visual, 4x crops looked at, every frame)**: exactly one cherry-red watch readable in all 8 frames, always on the NEAR (anatomical LEFT) arm; far/right wrist has no watch band in any frame. **But** faint red creases/tints sit on the far (right) wrist in frames **03 (rear wrist: small red tick, reads as a faint second band at 4x)**, **00 and 05 (forward far wrist: thin red-brown crease)** — matches the tool warning and the log's own "reddish crease at 03". Not a real second watch, but a risk for the "right wrist always bare" rule. See `T4B_running-left_far-wrist_red_creases_14x.png`.
- **Arm cycle is NOT a clean alternation (main problem)**: watch (near) arm position by frame: 0 back, 1 back, 2 back, **3 forward, 4 forward**, **5 back**, 6 back, 7 back. So the near arm is forward in only 2 of 8 frames, and snaps 2→3 and 4→5 (hard pops, like v7's 1→2 / 5→6 but worse in that the second half does not mirror the first). Contacts 0 vs 4 are opposed ✓, but pairs 1/5 and 2/6 have the **same** arm assignment (the "repeats in both halves" defect Codex itself rejected in v1/v11). Prompt asked frame 6 (idx 5) to have the watch arm still forward (opposite of frame 2) — it is back.
- Arm drawing style not consistent: far forward arm is darker-tan shaded in frames 1,2,5,6,7 but pale in frame 0; near arm is a fist-at-belly (hand-on-hip) shape in 1 and 5 vs a swung-back fist in 0,2,3,6,7.
- Legs: pairs 0/4, 1/5, 2/6, 3/7 are not copies (leg-region IoU 0.55–0.71, comparable to v7's 0.62–0.82); lead-leg swap between halves is hard to read in silhouette (depth shading subtle) — consistent with the manifest's own caveat.
- Neighbour-frame silhouette IoU min 0.52 (5→6) — similar to v7 (min 0.51), so no worse numerically than the approved v7.
- On-model: dress/hair/shoe colour medians within a few RGB units of master/idle (dress slightly deeper by ~6 in B channel); two hair clips, choker, shoulder bows, red Mary Janes present; head height 59–62 px (heuristic) vs idle 59 / v7 61–63 ✓ (frame 04 heuristic failed on profile eye/choker; visually normal). Face is pure-profile vs v7's 3/4 — acceptable for left-facing but a noticeable style difference.
- Size: height 191–195 in contact/stand frames (target 196) ✓.

## waving (4 frames) — **looks ready for user review**
- Canvas ✓, planted: height 196 in all 4, sole y=202, foot x=96, spread 0 ✓. One scale (0.2941).
- **Watch**: one red watch on the screen-right wrist (= her anatomical LEFT, front view) in all 4 frames, relaxed arm hanging; the waving screen-left (her right) wrist/hand is bare in all 4 ✓ (crops looked at).
- Wave: 0 forearm across waist (starting), 1 hand raised palm-in, 2 raised/turned out, 3 hand on hip (pose-back). Reads as a wave loop; frame 3 (hand on hip, closed smirk) is a resting frame (280 ms).
- On-model: head/hair/dress/bows/choker/shoes match master (head 58–59 px vs idle 59). Expression in 0–2 is an open-mouth smile vs the master's smirk — flag for user taste, not a defect. Neighbour IoU 0.91–0.97 (smooth).

## jumping (5 frames) — **looks ready for user review, with a size/proportion caveat the user must accept**
- Canvas/y-origin ✓; contact soles 202 at frames 0,1,4 (take-off crouch, stretch, landing crouch); apex frame 2 lift **26 px**, descent frame 3 lift 11 px.
- **Figure height**: tool `effective_standing_height_px` = **170** (target 166–172, no <165 warning) ✓; hop = 26/170 ≈ 15% of body height (log: 13.9% of take-off height) ✓. Per-frame heights 160/183/170/179/159 (crouch frames are shorter by design).
- Watch: one watch on screen-right (her left) wrist in all 5 frames; screen-left wrist bare in all 5 ✓ (crops looked at).
- Caveat (proportion): head height is ≈ 58–63 px — same pixel size as idle (59) while the body is ~7% smaller (stretch frame 183 px vs idle 196) → heads/dress look a bit larger relative to legs than the master (visible in `T4B_jumping_contact_2x_vs_master_idle.png`). Within tolerance of the head-size rule, but user should eyeball it. Whole row is ~13% smaller than idle (as pre-announced in the batch-2 defaults) — needs the user's explicit OK (checklist item 13).
- Loop: 3→4 silhouette IoU 0.51 and 0→1 0.55 (expected: spread-arm descent → landing crouch; crouch → stretch). No props/effects. Expression 2 is an open-mouth grin.

## running (6 frames, thinking/working planted pose) — **looks ready for user review**
- Planted: sole y=202 all frames, foot x 96–96.5, height spread 3 px (194–197), one scale ✓. No props, notebook, pen, bubble or effects ✓.
- Pose: hand-to-chin (screen-left arm) + other forearm across the waist; blink at 03, nod at 04; tiny motion (neighbour IoU 0.87–0.96) — a subtle "thinking" loop; it will read as nearly still.
- Watch: one watch on the across-waist forearm of the screen-right (her left) arm in all 6 frames; chin-hand wrist bare in all 6 ✓ (crops looked at).
- On-model ✓ (head 59–61 px, colours match). Stance is slightly wider than idle (feet ~±34 px).

## Previews (all in `/workspace/eva-pets-work/t4b/qa/previews/`)
- `T4B_batch2_overview.png` — all four states, master + idle_00 reference columns.
- `T4B_<state>_contact_2x_vs_master_idle.png` ×4 (guides at sole y=202 / x=96).
- `T4B_<state>_loop_3x.gif` ×4 at ROW_DURATIONS (running-left 120×7,220; waving 140×3,280; jumping 140×4,280; running 120×5,220 — verified in GIF metadata).
- `T4B_<state>_wrist_crops_4x.png` ×4 (+ `T4B_running-left_far-wrist_red_creases_14x.png`).
- `T4B_running-left_mirror_check_vs_flipped-v7_2x.png` (row1 new, row2 flipped v7, row3 silhouette diff).
- Tool outputs (normalized cells, per-state QA md/json, its own previews incl. light/dark GIF/APNG/WebP): `tool_out/`. Helper scripts: `work/`.

## Human checklist status (T4_BATCH2_QA_TEMPLATE) — script/inspection observations only
| # | running-left | waving | jumping | running |
|---|---|---|---|---|
| 1 watch only on anatomical LEFT, right bare | watch OK; faint red creases on far wrist 00/03/05 (doubt) | ok | ok | ok |
| 2 single watch | ok (creases doubt) | ok | ok | ok |
| 3 consistent arm style | **doubt/fail** (see above) | ok | ok | ok |
| 4 smooth transitions | **doubt** (pops 2→3, 4→5) | ok | ok (big poses by design) | ok |
| 5 leg alternation | partial (lead swap hard to read) | — | — | — |
| 6 left-facing, hair right, not mirror | ok | — | — | — |
| 7 contact line / airborne | ok | — | ok (26 px hop) | — |
| 8 planted | — | ok | — | ok |
| 9 head size | ok | ok | slightly large relative to body | ok |
| 10 on-model | ok (profile) | ok (open-mouth smile) | ok | ok |
| 11 no props | ok | ok | ok | ok |
| 12 no clip/overflow | ok | ok | ok | ok |
| 13 jump size accepted | — | — | **user decision** (≈170 px stand-equivalent) | — |

## Verdicts
- running-left: **needs Codex revision** (arm cycle / far-wrist creases).
- waving: ready for user review.
- jumping: ready for user review (user must OK reduced size; note relatively larger head).
- running: ready for user review.

## Revision note for Codex (running-left) — paste-ready
```
Revise running-left only (waving, jumping, running are fine; keep their files untouched). Keep v9 as the base look (left-facing profile, scale, hair/skirt streaming to screen-right) but fix the arm cycle and the far wrist.

1) Arm cycle: the watch (near, anatomical LEFT) arm must swing as a continuous, evenly paced pendulum over the 8 frames, not stay back for 6 frames. Required near-arm positions by frame (1-based): 1 BACK (contact), 2 back→mid, 3 mid (passing, hand at waist), 4 FORWARD ~70%, 5 FORWARD (contact, fist at chest), 6 forward→mid, 7 mid (passing, hand at waist), 8 BACK ~70%. The far (right) arm is always the exact opposite phase of the near arm. In the current v9 the watch arm is BACK in frames 1,2,3,6,7,8 and FORWARD only in frames 4,5 (abrupt flips 3->4 and 5->6); frames 2/6 and 3/7 currently share the same arm assignment and must not. Adjacent frames should differ by a small step only.
2) Consistent arm drawing: elbow ~90° on both arms in every frame, loosely fisted hands, no fist-on-hip pose in frames 2 and 6, no pale forward far arm in one frame and dark-shaded in the others - far arm always the same slightly darker shade.
3) Far/right wrist: plain skin only. No red crease, tint, shadow band or cuff line on the right wrist in any frame (currently faint red creases at frames 1, 4 and 6 in 1-based numbering). Exactly one red watch (near wrist) per frame.
4) Keep the lead-leg change clear: frames 1-4 left leg leads, 5-8 right leg leads, with the far leg visibly darker/overlapped so the swap reads at 192x208.
Keep all previous rules (transparent background, no props/text, same head size as master, one shared canvas/y-origin, contact soles on the same ground line, keep every raw version and log the attempt). Commit as new versions (v13+) and update FRAME_SOURCES.json / GENERATION_LOG.md.
```
