# ASUKA_SUMMER_REUSE_MATRIX｜明日香·黄裙夏日版 工程复用矩阵

- 变体：`asuka-summer`｜中文名 明日香·黄裙夏日版｜英文名 Asuka Summer Dress｜目标 V1.0｜计划目录 `variants/asuka-summer/`（Asuka 仓库内，不新建仓库、不重构 Asuka）
- 生成日期：2026-11-27（America/Tijuana，UTC-8）｜执行器：Grok Bot（只读审阅 + 本地初始化）
- 证据基线（全部为本次从 GitHub 远端实际拉取，非沿用历史报告）：
  - Asuka `main` = `1e52fc5c20b947a2570695f94c968990c32fd025`
  - Rei `main` = `44624e1572894f340e9b334ab339d958e7fb9ba2`
  - Rei 最新有效交付分支 = `fix/p4d-package-integrity` = `58e9fe1aff810dd4e64b4605f4f29b32c6b24b14`（取代 `feat/p4d-final-assembly` `6561fbd`；尚未合入 main）
- 分类：**A** 直接复用｜**B** 参数化适配｜**C** 黄裙版独立设计｜**D** 禁止迁移

## 0. 实际读到了什么（以及没有读到什么）

| 任务书列出的来源 | 实际情况 |
| --- | --- |
| Asuka `docs/02-美术规格书.md` | 存在，已读。规格：精致 Q 版约 3.5 头身；橙红长发、蓝眼、双侧红发饰、自信傲娇气质；校服/白战斗服两形态；母版见下行。 |
| Asuka `references/approved_baselines/` | 存在：2 张 PNG（1536×1024 RGBA）。**没有黄裙母版**；黄裙是本项目新增。 |
| Asuka `delivery/asuka-v2_20261026/` | 存在：school / work 的 `pet.json` + `spritesheet.webp`（1536×2288 RGBA）+ `SHA256SUMS.txt`（5 项 `sha256sum -c` 全部 OK）+ 使用说明。 |
| Asuka `AGENTS.md` | 存在，已读（保护母版原文件、不重新设计角色、不覆盖旧宠物等）。 |
| Rei `01_设计规范/ASUKA_REUSE_MATRIX.md` | 存在，已读；它是本矩阵的上游模板。 |
| Rei `02_标准化母版/` | 存在：`build_static_masters.py`、P3-FIX、QA 报告与清单。 |
| Rei `06_共用工具/` | main 上有 5 个 py；`fix/p4d-package-integrity` 另增 `p4d_assemble.py`（1116 行）。 |
| Rei `07_QA验收/` | 存在，含 P4-A/B/C/COMPAT/Review-Center；`P4-D/` 仅在 `fix/p4d-package-integrity` 分支。 |
| Rei `REPRODUCIBILITY.md` / `CLOUD_REPRODUCIBILITY_REPORT.md` / `PROJECT_STATUS.md` | 均存在已读。**注意：其中仍写“PRIVATE 仓库”，与当前实际 Public 不符。** |
| Rei 最新有效交付分支装配工具及验证记录 | 已读 `fix/p4d-package-integrity`：`p4d_assemble.py`、`P4D_OFFLINE_QA.json`（`OFFLINE_V2_QA_PASS`，264/264 格）、`P4D_PACKAGE_INTEGRITY_TEST.json`（10 项完整性测试）、`WINDOWS_P5_ACCEPTANCE_GUIDE.md`。**Windows 原生 validate_atlas 与 Codex Desktop 实机在 P4-D 中均未执行**（QA JSON 明写 `windows_native_validate_atlas_executed=false`、`windows_codex_desktop_runtime_executed=false`）。 |

## 1. 图集协议核验（Rei v2）

| 协议项 | 本次是否有实证 | 证据 |
| --- | --- | --- |
| 单格 192×208 RGBA | **已验证** | 实际打开 `fix/p4d-package-integrity:08_正式交付/P4-D-candidate/rei-school/spritesheet.webp`：1536×2288 RGBA = 8 列 × 11 行 × (192×208) |
| 标准图集 1536×1872（8×9） | **仅文档/代码证据** | `rei_atlas_tools.py` 常量 `STD_SIZE=(1536,1872)`；main 上有 3 个 `spritesheet-standard.png`（本次未逐一打开重算；Rei 云端复算报告称像素一致） |
| 扩展图集 1536×2288（8×11） | **已验证** | 同上实测 |
| 57 标准动作帧（行帧数 6/8/8/4/5/8/6/6/6） | **已验证** | 对 rei-school 图集逐格查 alpha：行 0–8 占用 6(+1 中性)/8/8/4/5/8/6/6/6 |
| 16 方向帧（行 9、10 各 8） | **已验证** | 行 9、10 各 8 格占用 |
| R0C6 中性参考格 | **已验证** | 行 0 占用 7 格（6 idle + R0C6）；生产来源为已验收 `idle/00.png`（`p4d_assemble.py` L340–343） |
| 14 个全透明格 | **已验证** | 实测空格 14 个：(0,7)、(3,4–7)、(4,5–7)、(6,6–7)、(7,6–7)、(8,6–7) |
| 总计 88 = 57+16+1+14 | **已验证**（74 占用 + 14 空） | 本次运行 `python3 rei_atlas_tools.py validate-atlas --require-v2` 于 rei-school：`ok=true, active_cells=74, blank_cells=14, errors=[]` |
| 原生 Codex `validate_atlas.py --require-v2` | **未验证（本机无）** | 仅 Rei 在 P4-COMPAT 的 Windows 实测中通过（临时 compat 包），P4-D 正式三套未跑 |
| 实机：选择/播放/重启/状态触发/注视 | **未验证** | Rei 自述仅 `BASE_RUNTIME_COMPATIBILITY_PASS`，细项（方向逐项、R0C6 显示行为、重启持久化、任务触发动画）明确“未标通过” |

**重要发现（影响黄裙版 T5）**
1. 现有 **Asuka 两套图集是 73 格、没有 R0C6 中性格**（本次实测 `(0,6)` 为空）。用 Rei 的 `--require-v2` 校验 Asuka school 会失败（含 `idle (0,6): foreground too sparse`），Rei 兼容性文档也记载 Asuka 副本“均只因这格透明而失败”。**黄裙版必须按 Rei v2（74 占用格）装配，不能照搬 Asuka 旧图集结构。**
2. Rei 自研校验器要求每格“恰好 1 个 alpha≥128 连通域”。同一校验器对 Asuka school 报 47 条“多连通域”错误（长发飘丝/分离发束）。黄裙母版发量大、发丝长，**动作帧很可能触发该规则**；需在 T4 首批帧尽早实测，并向主控确认该规则是 Rei 自定的严格规则还是官方要求（官方校验器本机不可得）。
3. 黄裙静态格已通过该校验器的单格检查（见 `masters/ASUKA_SUMMER_ART_FREEZE_MANIFEST.json`：1 连通域、隐藏 RGB 0、边框透明）。

## 2. 复用矩阵

| 类 | 复用项（来源与证据） | 黄裙版落地方式 |
| --- | --- | --- |
| **A** | **网格与状态协议**：192×208、8 列、9 标准行 + 2 方向行、行帧数 6/8/8/4/5/8/6/6/6、16 方向顺时针（000 朝上、090 朝右）、R0C6 中性格、`spriteVersionNumber: 2`。来源 Rei `rei_atlas_tools.py` 常量 + `09_项目文档/CODEX_PETS_COMPATIBILITY.md`；已对 rei-school 实测。 | 直接沿用，不改常量。 |
| **A** | **`06_共用工具/rei_atlas_tools.py`**（1058 行，仅标准库 + Pillow，自述不含 OpenAI 受限代码）：`validate-atlas [--require-v2]`、`analyze_cell`。本次已实跑。 | T4 单格自检、T5 终检直接调用；落地时建议复制该脚本（带哈希）进 `variants/asuka-summer/tools/` 或以子模块式引用，不修改其校验逻辑。 |
| **A** | **动画时序** `ROW_DURATIONS`（idle 280/110/110/140/140/320 等）。 | 预览 GIF 直接用。 |
| **A** | **QA 分层方法**：结构 → 透明边缘/裁切 → 逐行运动 → 方向 → 盲检 → 编码 → 本机运行；`row-evidence.json` / `attempt-qa.json` 证据格式；人工验收台账 `ACCEPTANCE_LEDGER.json` 的“资产哈希绑定”做法。 | 沿用流程与 JSON 结构。 |
| **A** | **`pet.json` 模板**：`id / displayName / description / spriteVersionNumber=2 / spritesheetPath`。 | 新 ID `asuka-summer`；安装前确认目标目录不存在，不覆盖 asuka-*/rei-*。 |
| **B** | **静态母版适配** `02_标准化母版/build_static_masters.py` 的 `sample()`：Lanczos、统一浮点源框、脚底轴取最低 26 行 alpha≥128 的中点、alpha<8 清零。该脚本内 `HEIGHT=180`（P3 初版），P3-FIX 比较 180/188/194 后**冻结为 188 px**；脚本依赖 scipy、写死 `C:/Windows/Fonts`。 | 已抽成参数化 `tools/build_static_master.py`（高度/锚点可传参、仅 Pillow+numpy、无盘符）。**黄裙母版自带 alpha，无需去背**，只做 alpha<8 清零。 |
| **B** | **尺寸/锚点取值**：Rei 188 px、(96,195)（实测 rei-school 标准格高度中位 188、底边中位 195）。现有 Asuka 实显更大：school 标准格高度中位 193（idle 首格 198）、底边中位 201（idle 首格 203）；work 同为 193/201。 | **已定（用户 2026-11-27 批准）：采用贴近 Asuka 的 196 px / 脚底 (96,202)**；Rei 188/(96,195) 仅作预览备选。全部帧共用。 |
| **B** | **装配/打包** `p4d_assemble.py`（1116 行）：88 格装配、R0C6 取 idle/00、264 格离线 QA、确定性 ZIP、两层完整性（外层 SHA256SUMS + 内层 PAYLOAD_MANIFEST）、10 项完整性测试。当前硬编码 3 个 Rei 形态与目录名。 | T5 参数化为单形态 `asuka-summer`；保留两层完整性与幂等打包逻辑。 |
| **B** | **云端可复现流程**（`REPRODUCIBILITY.md`、`CLOUD_RUNTIME_LOCK.txt`：Ubuntu 24.04 / Python 3.12 / Pillow 13.0.0 / libwebp 1.6.0）。本箱 Pillow 13.0.0，一致。 | 新增 `variants/asuka-summer` 的运行锁与恢复说明；干净克隆复算测试放 T6。 |
| **B** | **人工验收中心** `build_review_center.py` + Review-Center 静态页（离线可开）。 | 可选：为黄裙首批 idle/running-right 生成评审页。 |
| **B** | **Asuka `AGENTS.md` 规则**（保护母版原文件、不重做已验收动画、alpha 判断以合成到明暗背景为准）。 | 在 `variants/asuka-summer/` 增补独立 AGENTS 片段；补充“黄裙母版只读”。 |
| **C** | 黄裙版独立设计/生产：全状态动作与表情（单形态、全程黄裙）；**裙摆**自然摆动；**长发**连续性（该母版发量远大于 Asuka 校服/战斗服）；**红色玛丽珍鞋**、双侧红发饰、蓝紫项圈、肩带蝴蝶结、红色手表（含所在手腕）跨帧一致；左右跑语义；16 方向注视机制；自信略傲娇表情。 | 以冻结黄裙母版为唯一视觉来源。**新动作帧的图像生产本助手不执行（见 PROJECT_STATUS）；须来自用户自有/已授权管线。** |
| **D** | Rei 角色的任何图像、帧、提示词、ID、`rei-*` 包与哈希；Asuka 校服/战斗服帧作为黄裙“素材”（只可作比例参照，不可拼贴/换色冒充）。 | 保留原路径供审计，不迁入。 |
| **D** | Asuka 的 `mix_rows_test.py` 整行换装方案与“按状态换装”设想。 | 黄裙版是单形态，不需要。 |
| **D** | Windows `OpenAI.Codex` MSIX 内置 `hatch-pet` 脚本及受限组件。 | 不复制、不再分发（与 Rei AGENTS 一致）；仅用 Rei 洁净工具，原生校验仅在用户 Windows 机上运行。 |
| **D** | 本机私有数据与路径：`~/.codex/` 下 `auth.json`、sqlite、已有宠物目录、本机用户名绝对路径（`C:\Users\…`、`D:\HuaweiMoveData\…`）。 | 不进入变体目录；新文档统一用占位符。 |
| **D** | 对不透明生图“去背”后冒充原生 Alpha。Rei 实测过一个本地生图工具为 `NATIVE_ALPHA_BLOCKED`。 | 任何去背结果必须标注“cutout of opaque image, not native alpha”。 |
| **D** | Rei 的 `PRIVATE` 治理文案、云端 Antigravity 专用流程、`rei-compat-test` 临时包（非正式产物）。 | 不迁移；黄裙版重新记录自己的公开范围与权利状态。 |

## 3. 缺口与风险

1. **生图/动画生产**：Rei 以 Codex Cloud 美术管线（`CODEX_CLOUD_ART_PIPELINE_QUALIFIED`，校服 waiting 六帧与黑服四方向）产帧；本助手不负责新角色动作帧的生成（T4），也无原生 Alpha 生图证据。
2. **连通域规则**：见第 1 节发现 2。
3. **尺寸一致性**：见 B 行，已定为约 196 px（用户 2026-11-27 批准）；188 为备选。
4. **形象一致性**：黄裙母版相对既有 Asuka 基准，腿更长、头占比更小、发量更大（目测，未量化），是否仍满足“约 3.5 头身精致 Q 版”需用户判断。
5. **权利**：角色为第三方作品同人；黄裙母版权利未核实，不得入公开仓库（见 PUBLIC_SHOWCASE_REPORT.md）。
