# T4 第二批自动化 QA 归档｜Codex 交付 `3534f1d`

2026-11-28（America/Tijuana）。来源提交 [`3534f1d`](https://github.com/waynewayne893/asuka-desktop-pet/commit/3534f1d1503baa6e050c199bbab5e42d2f504afa)：Codex 向 `delivery/ASUKA-SUMMER-T4-B/` 交付 running-left 8（选用 v9）、waving 4（v1）、jumping 5（v6）、running 6（v1）。

本目录是本地接收与自动化 QA 证据。四个状态均为 **PASS_AUTOMATED**。**脚本通过不等于美术验收，也不等于运行时 PASS。** 本目录不记录任何第二批美术通过。权利仍未核实。规范化格尚未写入 `frames/`。

## 本目录

- `V_T4B_QA_REPORT.md` / `V_T4B_QA_REPORT.json`：逐状态测量、手表与摆臂观察、与翻转 v7 的镜像比对、取舍说明。
- `previews/`：
  - `T4B_batch2_overview.png`（四状态对照母版 / idle）
  - `T4B_running-left_wrist_crops_4x.png`
  - `T4B_running-left_far-wrist_red_creases_14x.png`
  - `T4B_running-left_mirror_check_vs_flipped-v7_2x.png`
  - `T4B_running-left_loop_3x.gif`（120×7, 220 ms）
  - `T4B_jumping_contact_2x_vs_master_idle.png`
  - `T4B_jumping_loop_3x.gif`（140×4, 280 ms）
  - `T4B_waving_loop_3x.gif`（140×3, 280 ms）
  - `T4B_running_loop_3x.gif`（120×5, 220 ms）
- `SHA256SUMS.txt`：本目录文件哈希（不含本文件自身）。

修订 running-left 的可粘贴说明：`delivery/ASUKA-SUMMER-T4-B/prompts/running-left_revision_v13_note.txt`。

## 未收录（体积较大或与报告重复）

- `tool_out/`（工具完整输出，含规范化格、分状态 QA、明暗底 GIF/APNG/WebP）
- 其余 contact / wrist 预览（waving、running 的 contact 与 wrist；running-left contact）

## 自动化结论（待用户审图）

- running-left：**建议让 Codex 再改**。不是镜像；红表在近侧解剖左腕、8 帧可见。摆臂不连续：戴表近臂仅第 4、5 帧在前，2→3 / 4→5 硬翻；远侧右腕第 1、4、6 帧有淡红褶痕。
- waving / running / jumping：脚本通过，**待用户人工美术验收**。待确认：jumping 站立等效高度约 170 px（比 idle 小约 13%），头像素与 idle 接近故相对略大；waving 前 3 帧张嘴笑；思考态动作很轻。
