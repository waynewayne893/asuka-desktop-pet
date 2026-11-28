# frames/｜T4 动作帧与注视帧（全部 73 帧已验收，2026-11-28）

本目录只接收用户自有或已授权管线产出的动作帧。**禁止**用仿射变形或生图占位冒充动作。冻结母版不得改动。

| 状态 | 帧数 | 验收目录 | 原始投放（可选） |
| --- | ---: | --- | --- |
| `idle` | 6 | `idle/idle_00.png` … `idle_05.png` | `_incoming/idle/` |
| `running-right` | 8 | `running-right/running-right_00.png` … `running-right_07.png` | `_incoming/running-right/` |

已验收状态之外，第二批只先开放投放目录，规范化格要等 Codex 交付并验收后再写入：

| 状态 | 帧数 | 批次 | 原始投放 / 交付目录 |
| --- | ---: | :---: | --- |
| `running-left` | 8 | 2 | `_incoming/running-left/` 或 `delivery/ASUKA-SUMMER-T4-B/running-left/` |
| `waving` | 4 | 2 | `_incoming/waving/` 或 `delivery/ASUKA-SUMMER-T4-B/waving/` |
| `jumping` | 5 | 2 | `_incoming/jumping/` 或 `delivery/ASUKA-SUMMER-T4-B/jumping/` |
| `running` | 6 | 2 | `_incoming/running/` 或 `delivery/ASUKA-SUMMER-T4-B/running/`（工作/专注姿态，不是跑步） |

`failed`、`waiting`、`review` 与 16 个方向注视帧属批次 3，本批仍不接收。`running-left` 必须重新生成，不得镜像 `running-right`。

标准化与 QA：

```bash
# 第一批（已验收，一般不必再跑）
python3 variants/asuka-summer/tools/t4_batch1_qa.py --root variants/asuka-summer
# 第二批
python3 variants/asuka-summer/tools/t4_batch2_qa.py --root variants/asuka-summer --incoming variants/asuka-summer/delivery/ASUKA-SUMMER-T4-B --state batch2
```

详见 [docs/T4_BATCH1_INTAKE.md](../docs/T4_BATCH1_INTAKE.md) 与 [docs/T4_BATCH2_INTAKE.md](../docs/T4_BATCH2_INTAKE.md)。

## 当前入库（2026-11-28）

T4 首批规范化验收格已写入 `idle/`（6）与 `running-right/`（v7，8）。用户（Cheng Guo）于 2026-11-28 批准本批并要求开始下一批。记录见 [qa/T4_BATCH1_V7/](../qa/T4_BATCH1_V7/)。已验收帧不再重做。第二批投放目录已建好，尚无规范化格。不是运行时 PASS；权利仍未核实。

## 当前入库（2026-11-28，全部验收后）

用户 Cheng Guo 于 2026-11-28 验收其余全部状态（「都能过」「running-left v21 也直接过」）。本目录现含全部 73 个 192×208 RGBA 验收格：`idle/` 6、`running-right/` 8、`running-left/` 8（v21）、`waving/` 4、`jumping/` 5、`failed/` 8、`waiting/` 6、`running/` 6、`review/` 6、`look/look_<角度>.png` 16（000…337.5，顺时针，090 朝屏幕右）。逐帧来源、版本、缩放参数与 SHA-256 见 [APPROVED_FRAMES_MANIFEST.json](APPROVED_FRAMES_MANIFEST.json)，验收与已知问题见 [docs/T5_ASSEMBLY_AND_BATCH3_RECORD.md](../docs/T5_ASSEMBLY_AND_BATCH3_RECORD.md)。上方“第二批尚无规范化格”“批次 3 不接收”等为历史说明。不是运行时 PASS；权利仍未核实。
