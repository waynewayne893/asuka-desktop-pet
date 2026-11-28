# ASUKA_SUMMER_PROJECT_STATUS｜明日香·黄裙夏日版（Asuka Summer Dress V1.0）

- 更新：2026-11-28（America/Tijuana，UTC-8）｜候选 Pet ID：`asuka-summer`｜平台：Codex Desktop Pets｜形态：单形态，全状态保持黄色连衣裙
- 计划位置：Asuka 仓库 `variants/asuka-summer/`（工作分支 `variant/asuka-summer-init`，已推送到 GitHub）
- 本项目是通用技能 **Desktop Pet Developer V1.0** 的首次实际验证案例。可移植技能说明见工程基线仓库 [docs/DESKTOP_PET_DEVELOPER_SKILL.md](https://github.com/waynewayne893/rei-desktop-pet/blob/main/docs/DESKTOP_PET_DEVELOPER_SKILL.md)（通用流程，不含本角色的专用参数）。
- 总状态：**V1.0 已结项并归档（2026-11-28）。** 用户 Cheng Guo 于 2026-11-28 在本机 Codex 桌面版自行完成安装与运行验收，并宣布项目完成、验收通过（「任务结项，圆满完成，验收成果，到此可以进行归档」）。T4 全部 73 帧已获人工美术验收；T5 图集与安装包见 `package/`（1536×2288 无损 WebP、74 格有内容 + 14 空格）。辅助验证：Codex 云端会话在提交 `a34e75f` 上重新下载并核对了 pet.json / spritesheet.webp / ZIP 三个哈希（全部一致），并运行其内置 Pets 校验器，结果 `valid: true`、`errors: []`（WebP，v2，1536×2288，192×208，每行帧数 6/8/8/4/5/8/6/6/6/8/8）；Rei 单连通域启发式规则对 8 格报警（1–2 px 发梢，未改美术）。用户明确授权：合并到 `main`、更新首页展示、发布 GitHub Release `asuka-summer-v1.0`（含安装包）；用户已被告知再分发权利未核实的风险并确认。**权利仍未核实**：这是粉丝作品，角色及相关商标权利归其权利人所有，非官方产品，LICENSE 不变（All Rights Reserved）、仓库可见性不变。**本助手的运行时 PASS 声明仍为：无（运行验收由用户本人在本机完成）。**

## 1. 阶段状态

| 阶段 | 状态 | 说明 / 证据 |
| --- | --- | --- |
| T1 公开展示与安全审计 | **已完成（只读）** | `docs/PUBLIC_SHOWCASE_REPORT.md`；PR #1/#2 均 OPEN、clean、无冲突；未合并、未改任何设置 |
| T2 工程复用初始化 | **已完成（文档）** | `docs/ASUKA_SUMMER_REUSE_MATRIX.md`；Rei v2 协议已实测核验（88 格 = 57+16+1+14） |
| T3 静态母版标准化 | **静态母版已冻结（FROZEN）**：用户于 2026-11-27 批准尺寸（与 Asuka 一致：约 196 px / 脚底 (96,202)）及整体美术（评语：表情很自信，很有那个感觉） | `masters/ASUKA_SUMMER_ART_FREEZE_MANIFEST.json`；原图 SHA-256 `7ab5ddfd…2998`；192×208 单格；明暗背景原生尺寸与 4× 预览见 `qa/` |
| T4 动画资产生产 | **全部已获人工美术验收（2026-11-28）**。批次 1：idle 6 + running-right v7 8（`a188b6d`）。批次 2/3：waving v1、jumping v6、running（思考）v1（`3534f1d`）；running-left v21、failed v2、waiting v1、review v1、注视 16 方向（`4db66b5`）。用户原话「都能过」「running-left v21 也直接过」。外部美术资产输入模式：Codex 生成，本助手只做缩放+平移标准化、QA、预览与装配。已知接受问题（running-left 未换领先腿/腾空浅/单发夹；jumping 约小 13%；注视 090 与 270 不对称、低头几帧像瞪人、条带衔接发丝跳变等）见 `docs/T5_ASSEMBLY_AND_BATCH3_RECORD.md`。**无运行时 PASS。** | `docs/T5_ASSEMBLY_AND_BATCH3_RECORD.md` · `frames/APPROVED_FRAMES_MANIFEST.json` · `qa/T4_BATCH1_V7/` · `qa/T4_BATCH2_3534F1D/` · `qa/T4_RUNNING_LEFT_V21_4DB66B5/` · `qa/T4_BATCH3_4DB66B5/` |
| T5 最终装配与运行验收 | **装配完成；运行验收由用户本人在本机完成并通过（2026-11-28）** | `package/`：`asuka-summer/pet.json`、`asuka-summer/spritesheet.webp`（VP8L 无损，1536×2288，74 格有内容 + 14 空格，R0C6 = idle_00）、`asuka-summer-codex-pet-v2.zip`、扩展 PNG、`T5_ASSEMBLY_REPORT.json`、`SHA256SUMS.txt`；预览 `qa/T5_ATLAS_ASSEMBLY/`。Rei `validate_atlas_image --require-v2`：结构项全部通过，唯一报警为单连通域启发式规则 8 格（见 B5）。本箱未做原生 Windows 校验与实机测试；云端 Codex 内置校验器 `valid: true`；实机安装与运行验收由用户本人完成并通过（本助手未观察，故不代为声明运行逐项结果）。 |
| T6 GitHub 持久化与归档 | **已完成（见下）** | 工作分支 `variant/asuka-summer-init` 已在 GitHub。2026-11-28 经用户明确要求，依次推送首批验收格与 QA、第二批脚手架、第二批 QA；同日用户批准全部美术并同意装配（「可以，但是最后安装可以交给codex来做」），随后推送全部规范化格、批次 3 / running-left v21 QA 记录、T5 图集与安装包。未合并 `main`、未开 PR、未发布、未 force-push、未改写历史、未改 LICENSE/可见性。权利仍未核实。未做独立下载恢复测试；未提出本地清理。 |

## 2. T3 关键事实与待用户决定

1. **母版带真实 alpha 通道（RGBA）**，因此**没有做背景去除**，不存在“不透明图去背”问题。但 alpha 的来源**无法证实是原生生成**（本体 alpha 多为 253 而非 255，透明处 RGB 已被清零，像是后处理蒙版）——文档一律不得称其为“原生 Alpha 生图”。
2. 派生 RGBA 母版 = 原图仅将 alpha<8 的 40,309 个像素清零（其余字节完全一致，已逐像素复核）。边缘无系统性白边（半透明边缘中近白像素仅 173 个）。
3. 192×208 单格检查（Rei `analyze_cell`，196 px / (96,202) 重生成后）：1 个实体连通域、隐藏 RGB 0、边框全透明、包围盒 (41,5)–(153,203)（alpha≥128 的可见体高 196、脚底 y=202），宽约 111。
4. **尺寸决定（已定）**：用户 2026-11-27 确认“跟 Asuka 一致”，采用约 196 px / 脚底 (96,202)（现有 Asuka 标准格高度中位 193、脚底中位 201）。Rei 的 188/(96,195) 版保留在 `qa/_alt_rei188_cell-192x208_PREVIEW_ONLY.png`，仅供对比。该批准只覆盖尺寸，不等于母版美术整体验收。
5. **形象一致性（需用户目视确认）**：与既有 Asuka 基准相比，黄裙母版腿更长、头占比更小、发量更大更长；是否仍满足“约 3.5 头身精致 Q 版”由用户判断。196 px 下项圈、肩带蝴蝶结、手表仍仅约 2–4 px，细节在原生尺寸下较弱。
6. 本体 alpha≈253/255：显示上几乎无影响；若要全不透明可做 `alpha>=250 → 255`（**未执行**，需决定）。
7. **静态母版美术已获用户批准（2026-11-27）**：用户评语为“这个可以，这个表情很自信，很有那个感觉”。状态记为 **FROZEN**。该批准覆盖标准化后的 192×208 单格与已定尺寸，**不包括**任何动作帧。
8. **T4 首批动作帧已获用户批准（2026-11-28）**：Cheng Guo 对 running-right v7 评语「可以过，没问题」，并说「推送并且开始下一批」。idle 与 running-right v7 一并视为本批通过。批准覆盖已入库的 192×208 规范化格（跑步为接触帧对齐），**不包括**运行时验收，也不等于权利核实。已验收帧禁止重复生成。

## 3. 阻塞项（真实）

| # | 阻塞 | 影响 | 需要谁 |
| --- | --- | --- | --- |
| B1 | **T4 新动作帧生成不由本助手执行**：这需要重新绘制受版权保护的角色（明日香）。动作帧须来自用户自有/已授权管线（如 Rei 已验证的 Codex Cloud 美术管线）。本助手可继续做：对用户提供的帧做透明/尺寸/锚点标准化、QA、预览、图集装配、哈希与文档。 | T4 全部 | 用户 / 主控指定生产管线并提供帧 |
| B2 | ~~静态母版待验收~~ **已于 2026-11-27 解除**：尺寸与静态母版美术均已批准并冻结 | 可进入 T4 首批（idle / running-right）；全量动作仍须分批验收 | — |
| B3 | 母版及整个角色的**再分发权利未核实**；Asuka 仓库当前 Public 且其 PUBLIC_RELEASE_CHECKLIST 0/22 | 工作分支已在该公开远端（用户此前已推送交付，并在 2026-11-28 明确要求再推 QA 与验收格）。这**不等于**权利已核实，也**不得**视为可公开发布。未改仓库可见性或 LICENSE。T6 正式发布前仍需先定受控/私有存储或完成权利核实。 | 用户 |
| B4 | 本箱无 Windows 原生 `OpenAI.Codex` 校验器与桌面端 | T5 的原生 `validate_atlas.py --require-v2` 与实机验收只能由用户机器执行 | 用户 |
| B5 | Rei 校验器“每格恰好 1 个 alpha≥128 连通域”的规则对长发多发丝可能过严（对现有 Asuka 图集报 47 条违规；本图集报 8 格，均为 1–2 px 发梢） | 本图集 `validate_atlas_image` 因此返回 ok=false；结构项全部通过；未改美术 | 用户/主控裁定是否为硬门槛（运行时测试可佐证） |

## 4. 待授权事项（未列出者勿自行执行）

1. 合并 PR #1（Asuka）、PR #2（Rei）。
2. 仓库可见性/素材公开处理（Asuka 与 Rei 的 R1/R2）、历史重写、LICENSE 选择。
3. About、Topics、Secret scanning 等仓库设置变更。
4. 将本工作分支合并到 `main`、开 PR、force-push、重写历史，或变更 LICENSE / 仓库可见性。`variant/asuka-summer-init` 已在公开远端；2026-11-28 的推送仅限该分支上的 QA 记录与规范化验收格，且经用户明确要求。权利仍未核实。
5. T4 全部帧已于 2026-11-28 获人工验收；T5 已装配。**安装与运行测试**由用户的 Codex 执行（用户指定）。原记录：~~指定并交付 T4 首批动作帧~~ **已于 2026-11-28 完成并获人工验收**（idle 6 + running-right v7）。~~T4 第二批待 Codex 交付~~ **Codex 已于提交 `3534f1d` 交付 23 帧**；自动化 QA 已记录，**尚未获用户美术验收**，规范化格未写入 `frames/`。建议修订 running-left 后再审。本助手不生成新的角色美术。

## 5. 接续说明（给 T4–T6）

- **只读**：`references/asuka-summer-user-master_original.png`（SHA-256 `7ab5ddfd6075ec6b77cd934748fc9b4f2452599865bcbdf39ee05659fd1c2998`）。不得改动、重生成或覆盖。
- 重算静态母版与预览：`python3 tools/build_static_master.py --source references/asuka-summer-user-master_original.png --asuka-sheet <asuka>/delivery/asuka-v2_20261026/asuka-school/spritesheet.webp --asuka-sheet2 <…>/asuka-work/spritesheet.webp --out-root .`（Python 3.11+、Pillow、numpy；本箱 Pillow 13.0.0）。
- **2026-11-28 更新：全部 73 帧已验收并写入 `frames/`（含 `frames/look/`），T5 已装配到 `package/`；已验收帧禁止重复生成。** 以下为历史记录：T4 首批（idle 6 + running-right v7 8）已于 2026-11-28 获用户验收并入库 `frames/`。第二批已由 Codex 于 `3534f1d` 交付，自动化 QA 见 `qa/T4_BATCH2_3534F1D/`。running-left 建议修订；waving / running / jumping 待用户美术验收。未获验收前，规范化格不得写入 `frames/`。批次 3 为 failed / waiting / review 与 16 个方向注视帧。本助手可做标准化、QA、预览与文档，不生成新的角色美术。
- T5 已完成装配（`tools/t5_assemble.py`，可逐字节复现）；下一步为用户的 Codex 安装与实机验收，然后再定权利/发布。原计划：T5 装配：优先 Rei `fix/p4d-package-integrity` 的 `rei_atlas_tools.py`/`p4d_assemble.py`（参数化为单形态）；R0C6 取已验收 `idle/00`；新 ID `asuka-summer`，不覆盖 asuka-*/rei-*。
- Rei 参考分支：`fix/p4d-package-integrity@58e9fe1aff810dd4e64b4605f4f29b32c6b24b14`；Asuka 参考：`main@1e52fc5c20b947a2570695f94c968990c32fd025`。

## 6. 结项与归档（2026-11-28）

- 项目状态：**COMPLETE / ARCHIVED**。用户验收：2026-11-28（本机 Codex 桌面版安装与运行由用户本人完成）。
- 用户授权（2026-11-28）：将 `variant/asuka-summer-init` 以普通合并（PR + merge commit，无 force push、不改写历史）并入 `main`；更新 `README.md` 首页展示；创建 tag `asuka-summer-v1.0` 与 GitHub Release「明日香·黄裙夏日版 Asuka Summer Dress V1.0」（资产：asuka-summer-codex-pet-v2.zip、spritesheet.webp、pet.json、SHA256SUMS.txt）。变体分支保留，不删除。
- 权利：未核实，未变化。用户已知晓公开发布含素材安装包的下架/侵权风险并确认。LICENSE（All Rights Reserved）与仓库可见性均未更改；公开 Release 不构成对第三方角色素材的授权。
- 归档后不再生成新美术；如需修订，请新开版本并重新走 QA。
