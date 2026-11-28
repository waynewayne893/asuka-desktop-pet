# ASUKA-SUMMER T4-A running-right v7 QA（证据 + 人工验收记录）

> **人工验收（2026-11-28，America/Tijuana）**：Cheng Guo 对 running-right v7（来源提交 `a188b6d`）评语「可以过，没问题」，随后说「推送并且开始下一批」。按此，T4 首批（idle 6 帧 + running-right v7 8 帧）视为用户已批准，并要求开始下一批。本文件上半的测量仍是验收前的证据，**不是运行时 PASS**。跑步锚点采用接触帧对齐（接触帧脚底线 y=202，统一缩放 s=0.3976）。已知保留备注：1→2 / 5→6 换臂较硬；腿复用 v4，00/04、01/05、02/06、03/07 下半身几乎相同。权利仍未核实。


- 分支 `variant/asuka-summer-init` HEAD **a188b6d** (Codex, 2026-11-28 00:45:35 -0800)；上一交付 04d40b8；状态提交 18ac38d
- 新提交：1 个 (a188b6d, 26 文件)。只新增 `delivery/ASUKA-SUMMER-T4-A/running-right-arm-revision/` + GENERATION_LOG 2 行指针。`frames/running-right/`、`raw/`、`prompts/`、`previews/`、`FRAME_SOURCES.json` 与 04d40b8 一致（仍是 v4）。没有 `prompts/running-right-v7.txt`，提示词在 `running-right-arm-revision/raw/*-prompt.txt`。
- 来源：8 帧 560×544 RGBA，Codex 用 forward-four(00,01,06,07)+reverse-four-elbow(02–05) 拼；腿取自 v4 裁剪，手臂新生成。
- 归一化：同一缩放 s=0.3976，接触帧 00/04 → y=202（共同偏移，无逐帧吸附，无向上平移），X0=91.83；仅缩放+平移 (Lanczos)，alpha<8 清零；边框像素 0。

## Alpha 质量（如实）
- 不是原生 alpha。生成器 RGBA 经 Codex 裁剪/缩放/配准，再经我们 Lanczos；内部(腐蚀后 a≥250)中位数 **253/255**，几乎没有 255 像素（与 v4 同）；每格可见边缘半透明像素约 9.6–10.5k。
- 交付帧与我们的格子：alpha=0 下隐藏 RGB = 0。原始生成 PNG 含隐藏 RGB(约3.2–3.5k px)和大量 alpha 1–7 像素(7.5万–21万)，被 Codex 清掉。

## 逐帧
| 帧 | 腿相位(Codex) | 手臂 | 手表 | 双腕红带 | 右腕 | 臂-腿 |
|---|---|---|---|---|---|---|
| 00 | right contact | far/left arm (watch) forward at chest/chin height, near/right arm bare fist back behind torso at waist | 左/远腕，forward (screen right)，1 个红色块(134px) | 无 | 裸 | opposed (near arm back, near/front leg forward) |
| 01 | right absorption | far/left arm (watch) forward at chest/chin height, near/right arm bare fist back behind torso at waist | 左/远腕，forward (screen right)，1 个红色块(137px) | 无 | 裸 | opposed |
| 02 | right push-off | near/right arm forward (bare fist, ~horizontal), far/left arm (darker, watch) back behind torso, forearm hanging down | 左/远腕，behind torso (screen left)，1 个红色块(129px) | 无 | 裸 | same-side likely: near arm forward, near knee forward |
| 03 | airborne -> left contact | near/right arm forward (bare fist, ~horizontal), far/left arm (darker, watch) back behind torso, forearm hanging down | 左/远腕，behind torso (screen left)，1 个红色块(121px) | 无 | 裸 | same-side likely (leg near/far ambiguous) |
| 04 | left contact | near/right arm forward (bare fist, ~horizontal), far/left arm (darker, watch) back behind torso, forearm hanging down | 左/远腕，behind torso (screen left)，1 个红色块(135px) | 无 | 裸 | same-side likely: near arm forward, near leg forward (legs identical to 00) |
| 05 | left absorption | near/right arm forward (bare fist, ~horizontal), far/left arm (darker, watch) back behind torso, forearm hanging down | 左/远腕，behind torso (screen left)，1 个红色块(137px) | 无 | 裸 | same-side likely |
| 06 | left push-off | far/left arm (watch) forward at chest/chin height, near/right arm bare fist back behind torso at waist | 左/远腕，forward (screen right)，1 个红色块(131px) | 无 | 裸 | opposed (near arm back, near knee forward) |
| 07 | airborne -> right contact | far/left arm (watch) forward at chest/chin height, near/right arm bare fist back behind torso at waist | 左/远腕，forward (screen right)，1 个红色块(129px) | 无 | 裸 | opposed (leg ownership ambiguous) |

## 其它检查
- 8 帧；朝右；双鞋均可见（每帧 2 个鞋红色块、2 个发夹）；无溢出（最小边距 L/T/R/B：13/6/12/3 px）；头发/裙摆向左飘（hair−dress cx −1.4…−8.3，02 为 +1.5，裙摆 hem−waist −5…−14）。
- 头部比例：v7 明显小于 v4，更接近母版/idle_00（见 head 对比图）；未做像素级精确比例。
- 循环 7→0：手臂状态连续（均为带表远臂在前）；IoU 0.514（8 个过渡中最低，1→2 为 0.536）。最大跳变在 1→2、5→6 的一帧硬换臂。

## 遗留问题
- Arm swing is now opposed in all 8 frames, and watch is on far/left wrist only in all 8 frames (1 red component each, no double band incl. frame 02, right wrist bare).
- Arm swap is a one-frame hard flip at 1->2 and 5->6; the two arm styles differ (00/01/06/07 bent fist at chin/chest height vs 02-05 near arm extended ~horizontal, fist forward) so the loop will likely 'pop' there.
- Legs: lower-body silhouettes/shading of 00 and 04, 01 and 05, 02 and 06, 03 and 07 are nearly the same pose (legs from v4 crop), so near/far leg alternation is not visually expressed. Visually the near/front leg leads in both 00 and 04, but arms flip -> arm/leg opposition looks right for 00,01,06,07 and likely same-side for 02-05. Cannot be confirmed from art (dress hides hip join).
- Contact-frame soles differ by 4 source px (519 vs 515 -> out rows 202/200 last-solid-row); frame 02 toe goes ~2 px below the contact line (bottom row 204).
- Red watch is clearly readable in all 8 wrist crops; frame 07 forward-wrist watch is partly turned toward camera, still red.
- Source alpha is generator alpha (interior 253), not native/binary; hidden RGB only exists in raw PNGs, not delivered frames.

## 预览（本目录已收录）
- `previews/v4_vs_v7_contact_2x.png`
- `previews/v7_wrist_watch_crops_4x.png`
- `previews/v7_running-right_loop_100ms_3x.gif`
- `previews/v7_strip_vs_master_idle_2x.png`

为控制体积未收录：上半身腕部总览、头部比例 4× 对比、腿部成对裁图、v4/v7 并排循环 GIF。

规范化验收格已写入 `variants/asuka-summer/frames/idle/` 与 `frames/running-right/`。本记录不构成运行时 PASS。