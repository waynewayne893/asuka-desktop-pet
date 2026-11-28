# frames/｜T4 首批动作帧（仅 idle + running-right）

本目录只接收用户自有或已授权管线产出的动作帧。**禁止**用仿射变形或生图占位冒充动作。冻结母版不得改动。

| 状态 | 帧数 | 验收目录 | 原始投放（可选） |
| --- | ---: | --- | --- |
| `idle` | 6 | `idle/idle_00.png` … `idle_05.png` | `_incoming/idle/` |
| `running-right` | 8 | `running-right/running-right_00.png` … `running-right_07.png` | `_incoming/running-right/` |

其余状态（running-left、waving、jumping、failed、waiting、running、review、注视）**本批不接收**。

标准化与 QA：

```bash
python3 variants/asuka-summer/tools/t4_batch1_qa.py --root variants/asuka-summer
```

详见 [docs/T4_BATCH1_INTAKE.md](../docs/T4_BATCH1_INTAKE.md)。

## 当前入库（2026-11-28）

T4 首批规范化验收格已写入 `idle/`（6）与 `running-right/`（v7，8）。用户（Cheng Guo）于 2026-11-28 批准本批并要求开始下一批。记录见 [qa/T4_BATCH1_V7/](../qa/T4_BATCH1_V7/)。已验收帧不再重做。其余状态本批仍不接收。不是运行时 PASS；权利仍未核实。
