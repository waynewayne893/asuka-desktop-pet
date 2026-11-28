# ASUKA-SUMMER-T4-B｜T4 第二批 Codex 交付目录

本目录只接收 Codex（create-pet / ImageGen，透明背景）产出的动作条带与逐帧裁切。仓库工具只做标准化（缩放+平移）、QA 与预览，不生成或重绘角色。

提示词（可直接粘贴）在 `prompts/`：`running-left.txt`、`waving.txt`、`jumping.txt`、`running.txt`，以及交给 Codex 的交接说明 `_delivery_message_for_codex.txt`。完整文本亦见 [docs/T4_BATCH2_CODEX_PROMPTS.md](../../docs/T4_BATCH2_CODEX_PROMPTS.md)。接收说明见 [docs/T4_BATCH2_INTAKE.md](../../docs/T4_BATCH2_INTAKE.md)。

交付约定（每个状态一套）：

```
<state>/raw/<state>-vN.png          生成器原始条带（含未选用版本）
<state>/prompts/<state>-vN.txt      实际提交的完整提示词与参考图清单
<state>/frames/<state>_00.png …     同一画布尺寸、同一 y 坐标系的逐帧裁切
FRAME_SOURCES.json
GENERATION_LOG.md
```

本批状态：`running-left`（8）、`waving`（4）、`jumping`（5）、`running`（6，工作/专注姿态，不是跑步）。`running-left` 必须重新生成，不得镜像已验收的 running-right（镜像会把红表翻到解剖右腕）。
