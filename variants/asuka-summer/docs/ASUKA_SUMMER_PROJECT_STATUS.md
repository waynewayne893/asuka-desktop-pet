# ASUKA_SUMMER_PROJECT_STATUS｜明日香·黄裙夏日版（Asuka Summer Dress V1.0）

- 更新：2026-11-27（America/Tijuana，UTC-8）｜候选 Pet ID：`asuka-summer`｜平台：Codex Desktop Pets｜形态：单形态，全状态保持黄色连衣裙
- 计划位置：Asuka 仓库 `variants/asuka-summer/`（工作分支 `variant/asuka-summer-init`，已推送到 GitHub）
- 本项目是通用技能 **Desktop Pet Developer V1.0** 的首次实际验证案例。可移植技能说明见工程基线仓库 [docs/DESKTOP_PET_DEVELOPER_SKILL.md](https://github.com/waynewayne893/rei-desktop-pet/blob/main/docs/DESKTOP_PET_DEVELOPER_SKILL.md)（通用流程，不含本角色的专用参数）。
- 总状态：**T3 静态母版已冻结。T4 采用外部美术资产输入模式（Codex 负责真实动作帧生成；接收环境自 `dbd669b` 起已就绪），等待 idle 6 帧 + running-right 8 帧；其余状态与 T5–T6 未开始。**

## 1. 阶段状态

| 阶段 | 状态 | 说明 / 证据 |
| --- | --- | --- |
| T1 公开展示与安全审计 | **已完成（只读）** | `docs/PUBLIC_SHOWCASE_REPORT.md`；PR #1/#2 均 OPEN、clean、无冲突；未合并、未改任何设置 |
| T2 工程复用初始化 | **已完成（文档）** | `docs/ASUKA_SUMMER_REUSE_MATRIX.md`；Rei v2 协议已实测核验（88 格 = 57+16+1+14） |
| T3 静态母版标准化 | **静态母版已冻结（FROZEN）**：用户于 2026-11-27 批准尺寸（与 Asuka 一致：约 196 px / 脚底 (96,202)）及整体美术（评语：表情很自信，很有那个感觉） | `masters/ASUKA_SUMMER_ART_FREEZE_MANIFEST.json`；原图 SHA-256 `7ab5ddfd…2998`；192×208 单格；明暗背景原生尺寸与 4× 预览见 `qa/` |
| T4 动画资产生产 | **采用外部美术资产输入模式**（正式技能模式，非临时例外）：Codex 负责真实动作帧生成；本助手负责接收、标准化、QA、动画/原生预览、图集装配与 GitHub 持久化。接收环境自 `dbd669b` 起已就绪。等待 idle 6 帧 + running-right 8 帧。 | `docs/T4_BATCH1_INTAKE.md` · `tools/t4_batch1_qa.py` · `qa/T4_BATCH1_QA_TEMPLATE.md` |
| T5 最终装配与运行验收 | **未开始** | 无 spritesheet.webp / pet.json / ZIP / SHA256SUMS；无任何实机测试，**不得标 PASS** |
| T6 GitHub 持久化与归档 | **未开始**（仅建立了目录骨架并本地提交） | 未 push；未做独立下载恢复测试；未提出任何本地清理 |

## 2. T3 关键事实与待用户决定

1. **母版带真实 alpha 通道（RGBA）**，因此**没有做背景去除**，不存在“不透明图去背”问题。但 alpha 的来源**无法证实是原生生成**（本体 alpha 多为 253 而非 255，透明处 RGB 已被清零，像是后处理蒙版）——文档一律不得称其为“原生 Alpha 生图”。
2. 派生 RGBA 母版 = 原图仅将 alpha<8 的 40,309 个像素清零（其余字节完全一致，已逐像素复核）。边缘无系统性白边（半透明边缘中近白像素仅 173 个）。
3. 192×208 单格检查（Rei `analyze_cell`，196 px / (96,202) 重生成后）：1 个实体连通域、隐藏 RGB 0、边框全透明、包围盒 (41,5)–(153,203)（alpha≥128 的可见体高 196、脚底 y=202），宽约 111。
4. **尺寸决定（已定）**：用户 2026-11-27 确认“跟 Asuka 一致”，采用约 196 px / 脚底 (96,202)（现有 Asuka 标准格高度中位 193、脚底中位 201）。Rei 的 188/(96,195) 版保留在 `qa/_alt_rei188_cell-192x208_PREVIEW_ONLY.png`，仅供对比。该批准只覆盖尺寸，不等于母版美术整体验收。
5. **形象一致性（需用户目视确认）**：与既有 Asuka 基准相比，黄裙母版腿更长、头占比更小、发量更大更长；是否仍满足“约 3.5 头身精致 Q 版”由用户判断。196 px 下项圈、肩带蝴蝶结、手表仍仅约 2–4 px，细节在原生尺寸下较弱。
6. 本体 alpha≈253/255：显示上几乎无影响；若要全不透明可做 `alpha>=250 → 255`（**未执行**，需决定）。
7. **静态母版美术已获用户批准（2026-11-27）**：用户评语为“这个可以，这个表情很自信，很有那个感觉”。状态记为 **FROZEN**。该批准覆盖标准化后的 192×208 单格与已定尺寸，**不包括**任何动作帧。

## 3. 阻塞项（真实）

| # | 阻塞 | 影响 | 需要谁 |
| --- | --- | --- | --- |
| B1 | **T4 新动作帧生成不由本助手执行**：这需要重新绘制受版权保护的角色（明日香）。动作帧须来自用户自有/已授权管线（如 Rei 已验证的 Codex Cloud 美术管线）。本助手可继续做：对用户提供的帧做透明/尺寸/锚点标准化、QA、预览、图集装配、哈希与文档。 | T4 全部 | 用户 / 主控指定生产管线并提供帧 |
| B2 | ~~静态母版待验收~~ **已于 2026-11-27 解除**：尺寸与静态母版美术均已批准并冻结 | 可进入 T4 首批（idle / running-right）；全量动作仍须分批验收 | — |
| B3 | 母版及整个角色的**再分发权利未核实**；Asuka 仓库当前 Public 且其 PUBLIC_RELEASE_CHECKLIST 0/22 | 黄裙素材**不得**推送到公开远端；T6 需先定受控/私有存储 | 用户 |
| B4 | 本箱无 Windows 原生 `OpenAI.Codex` 校验器与桌面端 | T5 的原生 `validate_atlas.py --require-v2` 与实机验收只能由用户机器执行 | 用户 |
| B5 | Rei 校验器“每格恰好 1 个 alpha≥128 连通域”的规则对长发多发丝可能过严（对现有 Asuka 图集报 47 条违规） | 可能影响 T4 帧通过判定 | 主控裁定该规则是否为硬门槛 |

## 4. 待授权事项（均未执行）

1. 合并 PR #1（Asuka）、PR #2（Rei）。
2. 仓库可见性/素材公开处理（Asuka 与 Rei 的 R1/R2）、历史重写、LICENSE 选择。
3. About、Topics、Secret scanning 等仓库设置变更。
4. 将 `variant/asuka-summer-init` push 到任何远端（建议**不要** push 到公开的 Asuka 仓库，因其含权利未核实的黄裙母版）。
5. 指定并交付 T4 首批动作帧（idle 6 + running-right 8）。尺寸已定（196 px / y=202），静态母版已冻结。本助手不生成新的角色美术。

## 5. 接续说明（给 T4–T6）

- **只读**：`references/asuka-summer-user-master_original.png`（SHA-256 `7ab5ddfd6075ec6b77cd934748fc9b4f2452599865bcbdf39ee05659fd1c2998`）。不得改动、重生成或覆盖。
- 重算静态母版与预览：`python3 tools/build_static_master.py --source references/asuka-summer-user-master_original.png --asuka-sheet <asuka>/delivery/asuka-v2_20261026/asuka-school/spritesheet.webp --asuka-sheet2 <…>/asuka-work/spritesheet.webp --out-root .`（Python 3.11+、Pillow、numpy；本箱 Pillow 13.0.0）。
- T4 首批仅 idle 6 帧 + running-right 8 帧（静态母版已冻结，可开始）。帧须来自用户自有/已授权管线；经用户验收前不做其余标准状态与方向帧；已验收帧禁止重复生成。本助手可做标准化、QA、预览与文档，不生成新的角色美术。
- T5 装配：优先 Rei `fix/p4d-package-integrity` 的 `rei_atlas_tools.py`/`p4d_assemble.py`（参数化为单形态）；R0C6 取已验收 `idle/00`；新 ID `asuka-summer`，不覆盖 asuka-*/rei-*。
- Rei 参考分支：`fix/p4d-package-integrity@58e9fe1aff810dd4e64b4605f4f29b32c6b24b14`；Asuka 参考：`main@1e52fc5c20b947a2570695f94c968990c32fd025`。
