# T4 第二批动作交接说明｜running-left 8 + waving 4 + jumping 5 + running 6（共 23 帧）

状态：**Codex 已于提交 [`3534f1d`](https://github.com/waynewayne893/asuka-desktop-pet/commit/3534f1d1503baa6e050c199bbab5e42d2f504afa) 交付本批 23 帧**（2026-11-28）。批次 1（idle 6 + running-right 8，v7，提交 `a188b6d`）已由用户验收，不再重做。冻结母版 196 px、脚底锚点 (96, 202) 不变。动作帧只来自用户的 Codex 生产管线；本仓库工具只做标准化（缩放+平移）、QA、预览、装配。自动化 QA（`qa/T4_BATCH2_3534F1D/`）：四个状态均为 PASS_AUTOMATED，**不等于美术验收**。建议修订 running-left（摆臂节奏 + 远侧右腕淡红褶痕）；waving / running / jumping 待用户审图（jumping 整行约比 idle 小 13%、头相对略大；waving 张嘴笑；思考态动作很轻）。修订提示词：`delivery/ASUKA-SUMMER-T4-B/prompts/running-left_revision_v13_note.txt`。规范化格尚未写入 `frames/`。

## 1. 状态表（来源：Rei v2 `rei_atlas_tools.py` ROW_SPECS / ROW_DURATIONS @ `fix/p4d-package-integrity` 58e9fe1；`CODEX_PETS_COMPATIBILITY.md`）

| 行 | 状态 | 帧数 | 时序 (ms) | 批次 | 姿态类 | 能否镜像生成 |
| ---: | --- | ---: | --- | :---: | --- | --- |
| 0 | idle | 6 (+R0C6 中性格) | 280,110,110,140,140,320 | 1 已验收 | planted | — |
| 1 | running-right | 8 | 120×7, 220 | 1 已验收 | locomotion | — |
| 2 | running-left | 8 | 120×7, 220 | **2** | locomotion | **否，需重新生成**（见 §2） |
| 3 | waving | 4 | 140×3, 280 | **2** | planted | 不适用 |
| 4 | jumping | 5 | 140×4, 280 | **2** | jump | 不适用 |
| 5 | failed | 8 | 140×7, 240 | 3 | planted | 不适用 |
| 6 | waiting | 6 | 150×5, 260 | 3 | planted | 不适用 |
| 7 | running | 6 | 120×5, 220 | **2** | planted（“工作/专注”语义，不是跑步） | 不适用 |
| 8 | review | 6 | 150×5, 280 | 3 | planted | 不适用 |
| 9–10 | 16 个方向注视帧 | 8+8 | 指针选格 | 3 | planted | 不适用 |
| R0C6 | 中性格 | 1 | — | 由已验收 idle_00 装配，不生成 | — | — |

剩余 7 个标准状态共 41 帧，加 16 个注视帧；整图 = 57 + 16 + R0C6 = 74 个有内容格 + 14 空格（8×11，1536×2288）。

## 2. running-left 为什么不能直接镜像 running-right

镜像会把近侧/远侧肢体对调：v7 里红表在远侧左臂（身后时被躯干挡住），镜像后表会出现在解剖学**右**手腕上，违反“一块红表、只在解剖左腕、右腕裸露”。正确的向左跑中，解剖左臂是**近侧臂**，红表应在 8 帧里都清楚可见。结论：让 Codex 重新生成向左跑；翻转后的 v7 条带只可作节奏参考（`refs/…FLIPPED…`），不得当交付。

## 3. 批次计划

- **批次 2（本批，23 帧）**：running-left 8、waving 4、jumping 5、running 6。理由：向左跑沿用已验证的跑步管线和经验；waving/jumping 帧数少、可见度高；running 是 Codex 里最常显示的任务状态。
- **批次 3（余下 20 帧 + 16 注视帧）**：failed 8、waiting 6、review 6，然后 16 个方向帧（000…337.5，顺时针，090 朝屏幕右）；R0C6 取已验收 idle_00。
- 之后：T5 整图装配（`pet.json`：`spriteVersionNumber: 2`）与 Rei 校验器 `--require-v2`。

## 4. 交付与接收

Codex 交付目录：`variants/asuka-summer/delivery/ASUKA-SUMMER-T4-B/`

```
ASUKA-SUMMER-T4-B/
  <state>/frames/<state>_00.png …   同一画布尺寸、同一 y 坐标系（从同一条带裁出，不要逐帧重新裁高度），RGBA 原生透明
  <state>/raw/<state>-vN.png        生成器原始条带（每次尝试保留，含未选用版本）
  <state>/prompts/<state>-vN.txt    实际提交的完整提示词 + 参考图清单
  FRAME_SOURCES.json                每帧的原图映射、哈希、选用版本、接触帧编号、哪条腿领先
  GENERATION_LOG.md                 每次尝试及取舍
```

接收（本地）：

```bash
python3 tools/t4_batch2_qa.py --root . --incoming <ASUKA-SUMMER-T4-B 路径> --out <输出目录> --state batch2
python3 tools/t4_batch2_qa.py --root . --selftest
```

姿态类决定标准化与检查：`planted`（一个缩放，中位脚底行→y202，脚带中心→x96）；`locomotion`/`jump`（v7 配方：接触帧→y202，一个缩放 =196/最大升起，裙摆质心定 x）。tool 对 running-left 用 v7 源帧回放，逐字节复现 v7 标准化结果。

## 5. jumping 的尺寸提示

208 px 高的格里，196 px 的人没有起跳空间。标准化会按“最高点不超格”统一缩小整行：站立等效高度 ≈ 196 − 最高抬升 px。提示词要求抬升只有身高的 12–15%（约 24–30 px），整行约缩到 166–172 px，比 idle 小约 12%。QA 会报告该数值（<165 px 警告）。需要用户知情并认可。

## 6. 人工验收

见 `qa/T4_BATCH2_QA_TEMPLATE.md`。自动化 `PASS_AUTOMATED` 不等于验收。

## 7. 本批交付与自动化 QA（2026-11-28）

- 来源提交：[`3534f1d`](https://github.com/waynewayne893/asuka-desktop-pet/commit/3534f1d1503baa6e050c199bbab5e42d2f504afa)（`delivery/ASUKA-SUMMER-T4-B/`：running-left 选用 v9，12 版中选；jumping 选用 v6，6 版中选；waving / running 各 v1）。
- 接收命令：`python3 tools/t4_batch2_qa.py --root . --incoming delivery/ASUKA-SUMMER-T4-B --out <dir> --state batch2`。四个状态均为 **PASS_AUTOMATED**（0 错误）。脚本通过 ≠ 美术验收。
- running-left：**建议让 Codex 再改**（戴表近臂仅第 4、5 帧在前，2→3 / 4→5 硬翻；远侧右腕第 1、4、6 帧有淡红褶痕）。可粘贴修订说明：`delivery/ASUKA-SUMMER-T4-B/prompts/running-left_revision_v13_note.txt`。
- waving / running / jumping：**待用户人工验收**。待确认：jumping 站立等效高度约 170 px（目标 166–172，比 idle 小约 13%），头像素与 idle 接近故相对略大；waving 前 3 帧张嘴笑；思考态动作很轻。
- 证据：`qa/T4_BATCH2_3534F1D/`。未将规范化格写入 `frames/`。

## 8. 用户验收与入库（2026-11-28 更新）

- waving v1、jumping v6、running（思考）v1：用户「都能过」，已验收。running-left：未采用 T4-B v9，改用 T4-C 的 **v21**（提交 `4db66b5`），用户「running-left v21 也直接过」（接受领先腿未换侧、腾空浅、单发夹等已知问题）。
- 批次 3（failed v2、waiting v1、review v1、16 个注视方向，均在 `delivery/ASUKA-SUMMER-T4-C/`）同时获验收。
- 规范化格已写入 `frames/`；T5 已装配。记录：[T5_ASSEMBLY_AND_BATCH3_RECORD.md](T5_ASSEMBLY_AND_BATCH3_RECORD.md)。上文“待验收”“未写入 frames/”为历史状态。
