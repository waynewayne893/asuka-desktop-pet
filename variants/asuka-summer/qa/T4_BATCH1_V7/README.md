# T4 首批 QA 归档｜idle + running-right v7

2026-11-28（America/Tijuana）。Cheng Guo 对 running-right v7（来源提交 `a188b6d`）评语「可以过，没问题」，随后说「推送并且开始下一批」。按此，**user approved batch 1 and requested next batch**。idle 6 帧与 running-right v7 8 帧一并视为本批美术通过。

本目录是验收证据与人工批准记录，**不是运行时 PASS**。权利仍未核实。

## 本目录

- `V7_QA_REPORT.md` / `V7_QA_REPORT.json`：running-right v7 测量与逐帧观察，并附人工验收说明。
- `v7_normalize_params.json`：跑步统一缩放 s≈0.3976，接触帧 00/04 脚底线 → y=202，仅缩放+平移。
- `idle_normalize_params.json`：idle 统一缩放 s≈0.2943，脚底中位 → (96, 202)。
- `v7_upstream_sha256.json`：`delivery/.../running-right-arm-revision/` 源文件哈希。
- `previews/`：
  - `v4_vs_v7_contact_2x.png`
  - `v7_wrist_watch_crops_4x.png`
  - `v7_running-right_loop_100ms_3x.gif`
  - `v7_strip_vs_master_idle_2x.png`
- `SHA256SUMS.txt`：本目录文件及已入库规范化帧的哈希。

规范化验收格：`frames/idle/idle_00.png`–`idle_05.png`，`frames/running-right/running-right_00.png`–`running-right_07.png`（均为 192×208 RGBA）。

## 未收录（体积较大、与报告重复）

- `v7_arms_upperbody_crops.png`
- `v7_head_proportion_compare_4x.png`
- `v7_legs_pairs_0-4_1-5_2-6_3-7.png`
- `v4_vs_v7_loop_100ms_2x.gif`

## 已知保留备注

- 1→2、5→6 换臂是一帧内硬切换；两段四帧来源的手臂画法不完全统一。
- 腿复用 v4 裁剪，00/04、01/05、02/06、03/07 下半身几乎相同。
