# ASUKA-SUMMER T4-C batch-3 QA (failed / waiting / review / gaze)

Commit under test: 4db66b5bca51109a092463c9744057f77168d26e (== origin/variant/asuka-summer-init; re-fetched at end, no new commits).
Scope: QA only. Nothing pushed. This is NOT art acceptance, NOT runtime acceptance, NOT a rights review (rights unverified).
Script PASS != art PASS != runtime PASS.

## Verdicts (for the user's art review)
| state | frames / row / durations | verdict |
|---|---|---|
| failed (v2) | 8 / row 5 / 140x7,240 | READY FOR USER REVIEW (read is face-only and subtle) |
| waiting (v1) | 6 / row 6 / 150x5,260 | READY FOR USER REVIEW |
| review (v1) | 6 / row 8 / 150x5,280 | READY FOR USER REVIEW (very subtle vs idle) |
| gaze 16 dir (a0,a1,b0,b1) | 16 / rows 9-10 | READY FOR USER REVIEW, blind direction check still required; 3 minor flags |
No state needs a mandatory revision. Optional gaze note exists (see bottom).

## Integrity (all four states)
FRAME_SOURCES.json: raw/source/frame sha256 match, crop == frame bytes, borders clear, 0 problems. Canvases: failed 273x724, waiting 341x724, review 359x724, gaze 385/374/366/369 x 724 (a0/a1/b0/b1), y0=0 everywhere.
Order: gaze files gaze_000..gaze_337.5 follow rei_atlas_tools.py LOOK_DIRECTIONS (row 9 = 000..157.5, row 10 = 180..337.5; 000 up, 090 screen-right, 180 down, 270 screen-left). Row/duration specs match ROW_SPECS/ROW_DURATIONS.

## Normalization (scale + translate only, Lanczos, alpha<8 cleared)
- failed scale 0.3433, waiting 0.2947, review 0.2917: planted, sole y=202, foot-band x=96. One scale per state.
- gaze: ONE scale 0.28426 across all 16 (196/median source height 689.5; identical to Codex preview scale); per-strip sole row -> y202 (src 705/700/701/702), foot-band centre x=96.
- Tool (tools/t4_batch2_qa.py, unmodified) PASS_AUTOMATED for failed/waiting/review; gaze handled by work/gaze_norm.py.

## Height (target 196)
- failed 196,196,195,195,196x4 ; waiting 196x6 ; review 196,195,196,195,196,196 (spread <=1; idle approved at 196).
- gaze 194-198 (a0 198/198/198/197, a1 195/195/194/194, b0 197x4, b1 195x4). Strip-to-strip max step 3-4 px at hair tops (source strips differ ~1.6% in drawn figure height; scale was not per-strip adjusted). Sole y 201-202. No border pixels.

## Watch / wrists (visual 3x/8x crops on every frame + red-pixel check)
failed 0-7, waiting 0-5, review 0-5, gaze x16: exactly one red watch on the screen-RIGHT wrist (anatomical LEFT) in every frame; screen-left wrist bare in every frame; waiting frames 01-04 the bare screen-left hand leaves the hip and extends, still bare. Watch is tiny (~4-10 px red at this res), same as master.

## On-model vs frozen master / approved idle
- Colours: dress/hair/shoe medians within a few RGB of idle in all states (failed dress 249,226,165 hair 215,106,66; waiting slightly darker dress 240,214,155 and hair 216,112,67 - mild, within tolerance; review 248,225,161; gaze 250,226,161 hair 217,108,69). Master dress 251,234,166 / hair 223,109,61.
- Head height heuristic: failed 58-60, waiting 59, review 59-60 vs idle 59 / master 64 (same as approved idle). Gaze 55-62 (55 on the head-down frames, expected pitch effect).
- Two red hair clips, choker, bows, shoes present in all frames (visual). No props, text, effects or ground shadows seen in any state.

## failed (v2)
Pose class is planted; body change vs idle small (silhouette IoU vs idle 0.83-0.87, body vs frame 00 0.90-0.94). Read is face-driven: head slightly lowered, eyes narrowed, flat/frown mouth, closed-eye open-mouth sigh at frame 04, recovery over 05-07. Reads as sulky/deflated-but-quiet, matches prompt, not a big collapse. No shoulder drop/slump - user should judge whether that is dejected enough.
Loop: neighbour IoU 0.926-0.972; 07->00 is 0.88 (frame 00 hair spread wider, Codex also noted) - mild hair pop at wrap, softened by the 240 ms hold on 07.
Tool warnings: frames 00/06/07 hair-wisp 2 components (benign).

## waiting (v1)
Clean: height spread 0, loop neighbour IoU 0.975-0.992 (wrap 05->00 0.975). Bare hand lifts from hip, open-palm "well?" gesture 02-03 with blink at 03, hand returns to hip by 05. Reads as waiting/impatient. Watch hand stays on hip. Best-looking of the four for motion.

## review (v1)
Height spread 1; loop IoU 0.932-0.971. Eye/head glance right, centre, blink (03), left, return. Body stays on the idle pose (IoU vs idle 0.92-0.945) so the motion is only gaze+blink+slight head: reads as "looking over / checking" but is close to idle. Codex flagged this too. User decides if it is distinct enough.
Tool warning frame 02 hair wisp (benign).

## gaze (16 directions)
- Order/labels correct. Pitch measured by iris y: 000 y~38 (top) -> 090 ~50 -> 135 ~60 -> 157.5/180/202.5 ~62/61/59 (lowest) -> 247.5 ~53 -> 270 ~49 -> 337.5 ~41: monotonic, consistent with clock order. Yaw visually: 022.5-112.5 right, 247.5-315 left, 337.5 nearly front with slight left/up, 000 up.
- Body stable: shoes within +-1.5 px in x across all 16, feet separation 55 px (master 52), hand-on-hip pose unchanged, leg-region IoU vs median 0.81-0.97 (lowest 292.5).
- Flags (minor, for the user's blind check):
  1. 090 is a hard right turn with the far eye reduced to a sliver behind hair; prompt asked both eyes visible. 270 keeps both eyes, so the left/right extremes are asymmetric.
  2. 135-202.5 (looking down) read as heavy-lidded glare/scowl more than a plain downward look; 180 vs 202.5 are close (head silhouette diff 0.035) - Codex flagged this pair.
  3. Strip joins have hair-silhouette pops: 067.5->090 0.17, 157.5->180 0.166, 247.5->270 0.167 (vs 0.04-0.13 inside strips). May show as hair flicker when the pointer sweeps across those boundaries at runtime.
  Other Codex-flagged pairs: 022.5/045 head diff 0.107, 315/337.5 0.124 - distinguishable.
- Runtime/pointer behaviour untested.

## Previews (previews/)
T4C_overview_native_1x.png, T4C_{failed,waiting,review}_contact_sheet_2x_vs_master_idle.png, T4C_{failed,waiting,review}_loop_3x.gif (row durations), T4C_gaze_sweep_16dir_3x.gif (200 ms, review aid only), T4C_{failed,waiting,review,gaze}_wrist_crops_3x.png, T4C_gaze_head_grid_4x4_clock_order.png, T4C_gaze_fullbody_4x4_2x.png.
Data: work/metrics.json, work/watch_counts.json, work/gaze_norm.json, work/gaze_stab.json, tool_out/qa/*.

## Optional conditional note (only if the user wants gaze changed after the blind check)
See final message to parent.
