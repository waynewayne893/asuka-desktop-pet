# running-right｜向右跑（T4 首批，8 帧）

- **数量**：恰好 8 帧，按播放顺序编号 `00`–`07`。
- **文件名**：`running-right_00.png` … `running-right_07.png`。
- **格式**：最终验收格为 **192×208 RGBA PNG**。透明背景；不要用 JPEG。
- **尚未标准化的原图**：放到 `../_incoming/running-right/`，再运行 `t4_batch1_qa.py --normalize fit`（或 `auto`）。
- **尺度与锚点**（已冻结，与现有 Asuka 一致）：可见体高参考 **196 px**，脚底锚点 **(96, 202)**。跑动允许脚底有小幅位移，但不得越格、裁切或整体比例漂移。
- **语义**：必须是向**右**跑（角色面向或移动方向为画面右侧）。不要提交向左跑或镜像未验证的帧。
- **来源**：必须来自用户自有或已授权的生产管线。本仓库脚本不做角色生图，也不提交假帧。

时序参考（Rei / Codex Pets running-right，毫秒）：120×7 + 220。

## 当前入库（2026-11-28）

已存放 running-right **v7** 规范化 192×208 RGBA 验收格 `running-right_00.png`–`running-right_07.png`。来源提交 `a188b6d`（`delivery/ASUKA-SUMMER-T4-A/running-right-arm-revision/`）。统一缩放 s≈0.3976，接触帧 00/04 脚底线 → y=202，无逐帧吸附。Cheng Guo 于 2026-11-28 评语「可以过，没问题」，并批准首批、要求开始下一批。已验收帧不再重做。QA 见 `qa/T4_BATCH1_V7/`。已知备注：1→2 / 5→6 换臂较硬；腿复用 v4，成对下半身几乎相同。本目录不是运行时 PASS。
