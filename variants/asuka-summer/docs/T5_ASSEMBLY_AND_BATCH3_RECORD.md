# T4 批次 2/3 美术验收记录 + T5 图集装配记录（2026-11-28）

时间均为 America/Tijuana（UTC-8）。本文件只记录事实；**不是运行时验收，不是权利核实，不是发布**。

## 1. 用户人工美术验收（Cheng Guo，2026-11-28）

- 用户原话：「都能过」（针对 waving、running（思考）、jumping、failed、waiting、review 与 16 个注视方向），随后对 running-left 选择「running-left v21 也直接过」。再前一轮（批次 1）：「可以过，没问题」「推送并且开始下一批」。
- 至此 73 个帧全部通过人工美术验收：

| 状态 | 帧 | 来源（交付 / 版本 / 提交） | 标准化 |
| --- | ---: | --- | --- |
| idle | 6 | T4-A idle-v1（批次 1） | planted，s≈0.2943 |
| running-right | 8 | T4-A v7，`a188b6d`（批次 1） | contact，s≈0.3976 |
| running-left | 8 | T4-C **v21**，`4db66b5` | contact，s=0.5255 |
| waving | 4 | T4-B v1，`3534f1d` | planted，s=0.2941 |
| jumping | 5 | T4-B v6，`3534f1d` | contact（保留真实腾空），s=0.3072 |
| running（思考） | 6 | T4-B v1，`3534f1d` | planted，s=0.2945 |
| failed | 8 | T4-C v2，`4db66b5` | planted，s=0.3433 |
| waiting | 6 | T4-C v1，`4db66b5` | planted，s=0.2947 |
| review | 6 | T4-C v1，`4db66b5` | planted，s=0.2917 |
| 注视 16 方向 | 16 | T4-C gaze-a0/a1/b0/b1 v1，`4db66b5` | 全部 16 帧一个缩放 s=0.28426；每条源条带中位脚底行→y202，脚带中心→x96 |

- 规则：只做缩放+平移（Lanczos），alpha<8 清零，每状态一个缩放；没有任何重绘、调色或修图。逐帧哈希、参数见 `frames/APPROVED_FRAMES_MANIFEST.json`。
- 复现性：用 `tools/t4_batch2_qa.py`（未改动）重新标准化 running-left v21 / waving / jumping / running / failed / waiting / review，51 个输出与 QA 时审阅的格逐字节一致；注视帧由新脚本 `tools/t5_gaze_normalize.py` 生成，与 QA 审阅格的可见像素（alpha 与 RGBA）完全一致（仅将 alpha=0 处隐藏 RGB 置零），两次运行逐字节一致。
- 用户知情接受的已知问题（不要求返修）：
  - running-left v21：前后两半领先腿没有换侧（1/5、2/6、3/7、4/8 腿部几乎相同）；腾空只有约 11–12 px（v7 约 32）；侧脸只露出一个红发夹；头比 idle 略大；第 2、3、5 帧远侧手略短粗。摆臂与单表（近侧左腕）已修好，远侧右腕干净。
  - jumping：整行比 idle 小约 13%（站立等效约 170 px），头像素与 idle 接近故显得略大。
  - waving：前 3 帧张嘴笑（非母版坏笑）。running（思考）：动作很轻。
  - failed：只有表情变化（低头、眯眼、叹气），无肩膀下垂；07→00 循环处发丝轻跳。
  - review：与 idle 很接近，只有视线/眨眼。
  - 注视：090 转得过侧（远侧眼几乎不可见），与 270 不对称；135–202.5 低头几帧更像瞪人；条带衔接 067.5/090、157.5/180、247.5/270 处发丝轮廓跳变；除上下左右外未逐一盲测方向。
- QA 证据：`qa/T4_BATCH2_3534F1D/`（批次 2）、`qa/T4_RUNNING_LEFT_V21_4DB66B5/`（running-left v21）、`qa/T4_BATCH3_4DB66B5/`（批次 3 + 注视）。这些报告写于用户验收之前，其中“needs revision / 待审”的结论为当时状态；最终决定以本节为准。

## 2. T5 图集装配

- 协议：Rei `fix/p4d-package-integrity` @`58e9fe1` 的 `06_共用工具/rei_atlas_tools.py`（ROW_SPECS / ROW_DURATIONS / LOOK_DIRECTIONS / `validate_atlas_image`）与 `p4d_assemble.py` 的打包约定（R0C6 = idle_00 原样拷贝；无损 WebP `lossless=True, quality=100, method=6, exact=True`；`<id>/pet.json` + `<id>/spritesheet.webp`；确定性 ZIP）。
- 命令：`python3 tools/t5_assemble.py --root . --rei-tools <rei>/06_共用工具 --out package`（两次运行全部产物逐字节一致）。
- 产物：`package/`（见 `package/README.md`），预览：`qa/T5_ATLAS_ASSEMBLY/`。
- 校验结果（`package/T5_ASSEMBLY_REPORT.json`）：
  - 1536×2288 RGBA，单帧，74 个有内容格 + 14 个全零空格；透明像素隐藏 RGB 残留 0；无边框像素；行内无重复帧。
  - WebP 为 VP8L 无损；PNG 与 WebP 解码像素逐字节一致；每格与来源格逐字节一致；R0C6 与 idle_00 逐字节一致。
  - pet.json 字段检查通过；ZIP 自检通过（2 个条目，内容与磁盘一致）。
  - Rei `validate_atlas_image(require_v2=True)` 返回 `ok=false`，**唯一原因**是“每格恰好 1 个 alpha≥128 连通域”启发式规则对 8 格报警：jumping (4,1)(4,3)、failed (5,0)(5,6)(5,7)、running (7,4)、review (8,2)、注视 202.5° (10,1)。每处多出的连通域均为 1–2 px 的发梢像素，经 alpha<128 的半透明边与本体相连（review_02 另有 1 个、202.5° 另有 7 个单像素淡 alpha 点）。该规则在本项目早已登记为可能过严（`ASUKA_SUMMER_PROJECT_STATUS.md` B5：现有已上线 Asuka 图集被报 47 条）。为遵守“只缩放+平移”，**未删像素、未改美术**。其余结构检查全部通过。
  - 本箱无 Windows 原生 Codex 校验器；原生 `validate_atlas.py --require-v2` 未运行。

## 3. 未完成 / 不得声称

- **运行时测试：未进行，不得标 PASS。** 安装与本机显示验收将由用户的 Codex 用内置桌宠机制执行。
- 权利：未核实。未合并 `main`、未开 PR、未发布、未 force-push、未改 LICENSE/可见性。
