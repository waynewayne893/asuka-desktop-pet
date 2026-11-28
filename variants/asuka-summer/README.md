# variants/asuka-summer｜明日香·黄裙夏日版（Asuka Summer Dress V1.0）— 初始化（未发布）

> **本目录含权利未核实的第三方角色同人素材（用户提供的黄裙母版）。仅限本地分支 `variant/asuka-summer-init`；不得 push 到公开远端，不得提供下载推广。**

当前阶段：首轮（T1–T3）。状态 `pending user art approval`；T4–T6 未开始。详见：

- [docs/ASUKA_SUMMER_PROJECT_STATUS.md](docs/ASUKA_SUMMER_PROJECT_STATUS.md)
- [docs/ASUKA_SUMMER_REUSE_MATRIX.md](docs/ASUKA_SUMMER_REUSE_MATRIX.md)
- [docs/PUBLIC_SHOWCASE_REPORT.md](docs/PUBLIC_SHOWCASE_REPORT.md)
- [masters/ASUKA_SUMMER_ART_FREEZE_MANIFEST.json](masters/ASUKA_SUMMER_ART_FREEZE_MANIFEST.json)

目录：`references/`（只读原始母版）· `masters/`（派生 RGBA 母版、192×208 单格、冻结清单）· `qa/`（明暗背景原生/4× 预览、与现有 Asuka 对比、拟合参数）· `tools/`（`build_static_master.py`）· `docs/`。`frames/`、`delivery/` 待 T4/T5。

## T4 首批（等待帧）

接收与验收说明见 [docs/T4_BATCH1_INTAKE.md](docs/T4_BATCH1_INTAKE.md)。目录：`frames/idle/`、`frames/running-right/`；原图可放 `frames/_incoming/`。运行 `python3 tools/t4_batch1_qa.py --root .`（无帧时退出码 0 并提示等待；`--selftest` 仅用冻结母版做内存自检）。
