# PUBLIC_SHOWCASE_REPORT｜EVA Desktop Pets Series 公开展示与安全审计（首轮）

- 审计时间：2026-11-27 22:40–23:00（America/Tijuana，UTC-8）｜执行器：Grok Bot
- 方式：对两仓库做 `git clone --no-single-branch`（浅磁盘占用：Asuka 17 MB、Rei 334 MB，位于 `/workspace/eva-pets-work/{asuka,rei}`）+ GitHub API **只读**查询 + gitleaks 8.30.1 全分支历史扫描。
- **本轮未执行任何写操作**：未合并 PR、未改 About/Topics/License/可见性/分支保护/仓库设置、未改写历史、未向任何远端 push。
- 本报告含对公开仓库的风险描述；如日后随分支推送到公开仓库，请先由用户审阅。

## 1. 远端实证快照

| 项 | Asuka `asuka-desktop-pet` | Rei `rei-desktop-pet` |
| --- | --- | --- |
| 可见性 | **public**（`private=false`） | **public** |
| 默认分支 / HEAD | `main` / `1e52fc5c20b947a2570695f94c968990c32fd025`（2026-10-29，“docs: add private archive rights policy and sanitize local paths”） | `main` / `44624e1572894f340e9b334ab339d958e7fb9ba2`（2026-11-27 09:33 -0800，P4-C 结项） |
| 远端分支 | `main`、`docs/public-showcase`（`abf0c22…`） | `main`、`docs/public-showcase`（`680f6ee…`）、`chore/t1-compat-closeout-main`（`b51100a`）、`cloud-bootstrap/p4-compat-preverify`（`6dc1443`）、`feat/codex-cloud-art-pilot`（`4180566`）、`feat/p4b-review-center-v1`（`6fd635a`）、`feat/p4c-production`（`44624e1`，=main）、`feat/p4d-final-assembly`（`6561fbd`）、`fix/p4d-package-integrity`（`58e9fe1`） |
| 分支保护 | 无（`protected=false`） | 无 |
| About 描述 | `A Asuka desktop pet inside codex`（语法需修正） | **空** |
| Topics / Homepage | 空 / 无 | 空 / 无 |
| License（GitHub 识别） | `Other / NOASSERTION`（根目录 `LICENSE` 为 *All Rights Reserved*） | **无 LICENSE 文件** |
| 权限（当前登录账号） | admin | admin |
| 提交数 / 作者 | 5 / `waynewayne893`（noreply 邮箱） | 13 / `waynewayne893` ×10、`Guo Cheng` ×3（均 noreply 邮箱） |
| forks / stars | 0 / 1（近期 clones：11 次，来源不明） | 0 / 0 |
| 仓库 Secret scanning / Push protection | 均 **disabled** | 均 **disabled** |
| 项目状态（以实物为准） | 校服/白战斗服两套 v2 包（1536×2288）已交付；`delivery` 的 5 个文件 `sha256sum -c` 全 OK。**仓库是资产+文档归档，不是可重建源码工程** | `fix/p4d-package-integrity` 上三形态 P4-D 候选，离线 QA 264/264 通过；**未合入 main，P5 Windows 实机终验与 v1.0.0 均未做** |

## 2. PR 核验与合并预检（只读）

| | PR #1 Asuka | PR #2 Rei |
| --- | --- | --- |
| 标题 / 作者 | docs: public-facing project showcase / waynewayne893 | 同 |
| 状态 | **OPEN**，非 draft | **OPEN**，非 draft |
| head | `docs/public-showcase` = `abf0c2275157646445faadc94df159e5c61b25c9`（与候选一致 ✅） | `680f6eeb7edb364c729d272c36b108632294400d`（与候选一致 ✅） |
| base | `main` = `1e52fc5…`（**即当前 main HEAD**，无并发提交） | `main` = `44624e1…`（**即当前 main HEAD**，无并发提交） |
| 差异 | 1 commit，仅 `README.md`（+64/−54） | 1 commit，仅 `README.md`（+64/−28） |
| GitHub 可合并性 | `mergeable=true`、`mergeable_state=clean` | 同 |
| 本地复核 | `git merge-tree` 无冲突 | 与全部 8 条其他分支（含 `fix/p4d-package-integrity`、`feat/p4c-production`）逐一 `merge-tree`：**0 冲突**；P4-D 分支未改 README |
| 预检结论 | **可合并（快进式）**，不会破坏工程分支 | 同 |

合并动作按用户 Git 规则**待授权，未执行**。

### 2.1 README 内容准确性抽查

已逐项对照仓库实物：
- Asuka：两套 `pet.json` 的 id/名称、图集 1536×2288、9 状态 57 帧 + 16 方向（实测每套 73 个占用格，行帧数 6/8/8/4/5/8/6/6/6/8/8）、混合版“最小任务测试通过、产物未入库”、所列 6 个文档链接全部存在（相对路径均命中，历史 README 的 blob SHA 链接存在） ✅。
- Rei：三形态 57+16、188 px、(96,195)、1536×1872/2288、171+48 帧人工验收、云端像素一致、P4-COMPAT “基础通过/细项未全测”、264 格离线 QA（不等于实机验收）、README 所列 main 文档链接全部存在，P4-D 链接指向 `58e9fe1` 的 `PROJECT_STATUS.md`（存在） ✅。
- 措辞合规：二者均写明非官方、非开源、公开可见≠授权，且**没有新增素材下载入口** ✅。
- 未做：**未用浏览器渲染 GitHub 首页**（本次只做静态核对，Mermaid 为简单 `flowchart LR`，语法无误，但渲染效果未目测）。

### 2.2 PR 未达成的 T1-B 统一项（建议在合并前或合并后以小 PR 补）
1. 两份 README 均**未出现系列名 “EVA Desktop Pets Series”**，也无系列导航区块；Asuka 缺“技术规格”表（Rei 有）。
2. Asuka README 未说明其历史图集**没有 R0C6 中性格**（73 格，而 Rei v2 为 74 格），读者可能把两个仓库的“1536×2288”理解为同一规格。
3. 两份 README 没有“权利明确的真实运行预览入口”——这是正确的（目前没有权利明确的预览素材），不建议为凑展示而加图。
4. 合并 PR #1 会删去原 README 中“Private 不等于取得授权；未获许可不得改为 Public”的段落；而 `LICENSE`、`ASSET_RIGHTS.md`、`PUBLIC_RELEASE_CHECKLIST.md` 的同类声明仍在，**与现实 Public 状态直接矛盾**（见 §3 的 R1）。

## 3. 公开范围与安全审计

### 3.1 风险清单（按严重度）

| # | 严重度 | 发现 | 证据 | 建议（均需授权后才可执行） |
| --- | --- | --- | --- | --- |
| R1 | **高** | **Asuka 仓库已 Public，但其自身规则明确禁止**：`LICENSE` 末段 “private archive…must not be made public unless PUBLIC_RELEASE_CHECKLIST met”；`PUBLIC_RELEASE_CHECKLIST.md` **22 项全部未勾选（0/22）**（权利许可、素材清单、历史清理、强制 push 方案、所有者批准等）；`ASSET_RIGHTS.md` 记录 4 个资产“Third-party fan art; no redistribution permission recorded”。 | 文件原文；API `visibility=public` | 由用户决定：①恢复 Private 直至清单完成；或 ②保持 Public 并承担风险，但**不得**提供下载推广；或 ③移除素材并重建干净仓库。**任何一项都需用户明确授权。** |
| R2 | **高** | **公开仓库可直接下载第三方角色的同人素材**：Asuka 主分支含 2 张母版 PNG + 2 个 spritesheet.webp；Rei 主分支含冻结母版、171 帧、3 个标准图集 PNG、`rei-compat-test.zip`、`rei-review-center…zip`；`fix/p4d-package-integrity` 另含 3 个安装 ZIP + 17 MB 总包。**Git 历史中的素材无法靠删除当前文件移除**（ASSET_RIGHTS 已自述需重写历史或新建仓库）。Rei 无 `ASSET_RIGHTS.md`/`LICENSE`。 | `git ls-tree`；二进制统计（Rei 主树约 156 MB，历史有多版 11–17 MB zip） | 同 R1；另建议 Rei 补一份与 Asuka 同级的 ASSET_RIGHTS 说明（需授权）。**不要把“公开可见”等同于“开源/可再分发”。** |
| R3 | 中 | **文档与现实不一致**：Rei `PROJECT_STATUS.md`、`AGENTS.md`、`REPRODUCIBILITY.md` 等仍写“GitHub 私有仓库/PRIVATE”，且 AGENTS 铁律写“禁止公开仓库”；Asuka `LICENSE`、`ASSET_RIGHTS.md` 同。Rei 当前 README(PR #2) 已正确声明“公开可见但历史规则要求私有”。 | `git grep -i private` 命中 Rei 18 个文件、Asuka 7 个文件 | 合并后另开文档修订 PR 统一口径（需授权）。 |
| R4 | 中 | **个人信息：本机路径/用户名**。尽管 Asuka HEAD 提交说明为“sanitize local paths”，`origin/main` 中仍有 **30 行**、7 个文件含 Windows 用户目录（`C:\Users\<数字账号目录>\.codex\pets\…`、`D:\HuaweiMoveData\Users\…`）：`HANDOFF_P1/P2/P3`、`docs/06`、`docs/07`、`docs/08`、**`delivery/…/使用与切换说明.md`**（用户面向的说明）。Rei `origin/main` 有 **157 行 / 约 36 个文件**含同类路径（冻结清单、各 `source-*-review.json`、QA 报告等）。 | `git grep -E '<账号目录名>|HuaweiMoveData'` | 当前树可由授权的 PR 做占位符替换（注意：改 `delivery/…/使用与切换说明.md` 会使其在 `SHA256SUMS.txt` 中的哈希失效，需同步更新清单）；**历史中仍会保留**，是否重写历史由用户决定（本轮不动）。风险为低-中：暴露的是本机账号目录名，不含密码。 |
| R5 | 低-中 | 提交作者显示 `Guo Cheng`（Rei 3 个提交）与 GitHub 账号名并存，均使用 noreply 邮箱；未发现真实邮箱。GitHub 账号资料中 email/name/location 均为空。 | `git log --all` | 仅提示；不需处理。 |
| R6 | 低 | Asuka `HANDOFF_P1` 等文档**描述**了 `~/.codex/` 下存在 `auth.json`、`installation_id`、sqlite（仅点名位置与“禁止纳入 Git”，**无内容**）。 | 文本 | 可保留；若脱敏路径则一并处理。 |
| R7 | 低 | Rei 历史含多版 11–17 MB 的 zip 大对象（仓库体积 169 MB API size），影响克隆与展示体验，非安全问题。 | `rev-list --objects` | 仅提示；不改历史。 |
| R8 | 信息 | 两仓库 **Secret scanning / Push protection 均关闭**。 | API | 可在设置中开启（属仓库设置变更，需授权）。 |

### 3.2 凭据与历史扫描结果

- **gitleaks 8.30.1，全部远端 refs 历史**：Asuka 5 个提交、Rei 13 个提交（含全部 9 条分支），**均 `no leaks found`**。
- 补充 `rg/git grep` 模式（`ghp_`、`gho_`、`github_pat_`、`sk-…`、`AKIA…`、`BEGIN … PRIVATE KEY`、`Bearer`、`password/secret/token`）：仅命中文档中**描述扫描方法的文字**（如 “命中 token 为字面量 `github_pat_`，其后无凭据串”），无实际凭据。
- 全历史路径名检查（Asuka 30 个、Rei 917 个唯一路径）：无 `.env`、`auth*`、`*.pem/.key`、`id_rsa`、`*.sqlite/.db`、`installation_id`、`.codex/`、`source_refs/`。
- **局限**：gitleaks 不解析二进制内容；未扫描悬空对象/reflog/GitHub 侧 `refs/pull/*`（PR 仅涉及已克隆分支）；PR 描述/评论区文本未审。

### 3.3 图像元数据

- Asuka 4 张图（2 PNG + 2 WebP）、Rei 643 张（555 PNG/84 GIF/3 JPEG/1 WebP）逐一打开检查：**无 EXIF、无 XMP、无 PNG 文本块、无 ICC**；仅 3 张 JPEG 带标准 JFIF 头（无位置/设备信息）。未发现个人信息。（范围：当前检出树 `main` 工作区；`fix/p4d` 分支的新增 WebP/PNG 未逐一检查元数据。）

### 3.4 “公开可见”与“再分发授权”的区分（建议写入系列统一声明）

| 层面 | 当前事实 | 不能据此推出 |
| --- | --- | --- |
| GitHub 可见性 | 两仓库 public | 不等于开源；不等于素材可被他人使用 |
| 仓库 `LICENSE` | Asuka：All Rights Reserved（并自述私有归档）；Rei：无 | 无任何许可证给予第三方角色素材权利；Rei 无许可证 = 默认保留所有权利 |
| 素材权属 | 第三方作品同人；`ASSET_RIGHTS.md`：**无再分发许可记录** | 作者对自己制作的“同人衍生”不享有对原角色的权利 |
| 新增公开入口 | 未核实授权前**不新增**素材下载推广/Release | 本轮 README 草案已遵守 |

## 4. “EVA Desktop Pets Series” 统一展示方案（候选，**未应用**）

### 4.1 命名与简介
- 系列：**EVA Desktop Pets Series ｜ EVA 桌宠系列**（非官方同人）
- Asuka：**Asuka Desktop Pet｜明日香桌面宠物** —— 校服 / 白色战斗服；计划新增 `variants/asuka-summer/`（明日香·黄裙夏日版，**候选，未发布**）
- Rei：**Rei Desktop Pet｜绫波丽桌面宠物** —— 校服 / 白色战斗服 / 黑色战斗服（P4-D 候选，待实机终验）

### 4.2 候选 About / Topics（仅文本，**未写入 GitHub**）

| 仓库 | About（≤350 字符） | Homepage |
| --- | --- | --- |
| Asuka | `EVA Desktop Pets Series · Unofficial fan project: Asuka desktop pet design & sprite-atlas archive for Codex Desktop Pets (school + white plugsuit). Not open source; no redistribution license.` | 留空 |
| Rei | `EVA Desktop Pets Series · Unofficial fan project: Rei desktop pet pipeline for Codex Desktop Pets — frozen masters, 192×208 sprite atlas, reproducible QA. Not open source; no redistribution license.` | 留空 |

Topics（两仓库相同，均符合 GitHub 格式）：`desktop-pet` `codex-pets` `evangelion` `anime` `sprite-animation` `python` `ai-assisted-development`

> 注意：Topics 与 About 会增加搜索曝光，与 R1/R2 的“未核实授权不新增推广”存在张力。建议用户在决定可见性之前**暂不应用**。

### 4.3 统一 README 区块（可贴入两份 README 顶部的候选文本）

```markdown
> **EVA Desktop Pets Series｜EVA 桌宠系列** — unofficial, non-commercial fan project.
> [Asuka Desktop Pet](https://github.com/waynewayne893/asuka-desktop-pet) · [Rei Desktop Pet](https://github.com/waynewayne893/rei-desktop-pet)
>
> 非官方同人项目，与 EVA 权利人及 OpenAI 无关联、未获其认可。公开可见 ≠ 开源 ≠ 素材获得再分发许可；仓库不提供素材下载或正式发行入口。
```

统一的“规格与状态”表（以实证为准，未验证项如实标注）：

| 项 | Asuka | Rei |
| --- | --- | --- |
| 角色版本 | `asuka-school`、`asuka-work`（历史已实机选择/播放）；`asuka-summer` 候选（未发布） | `rei-school`、`rei-white`、`rei-black`（P4-D 候选，离线 QA 通过，实机终验未做） |
| 单格 | 192×208 RGBA | 192×208 RGBA |
| 图集 | 1536×2288，73 占用格（无 R0C6） | 1536×2288，74 占用格（含 R0C6）+ 14 空格 |
| 标准动作 / 方向 | 57 / 16 | 57 / 16 |
| 实机验证 | 选择与播放：用户确认；任务触发：未专项验证 | 基础兼容通过（临时包）；细项与正式三套未验证 |

Mermaid（两仓库共用）：

```mermaid
flowchart LR
    A[Frozen master] --> B[RGBA normalization<br/>192×208 cell]
    B --> C[Animation + gaze frames]
    C --> D[Human art review]
    D --> E[Atlas assembly<br/>1536×2288, 8×11]
    E --> F[Offline QA + hashes]
    F --> G[Desktop validation<br/>user-run only]
```

导航区块：系列首页 ↔ 对方仓库 ↔ 本仓库 `PROJECT_STATUS`/`AGENTS`/权利说明（`ASSET_RIGHTS.md` 或待补的 Rei 同类文件）/复现说明。

### 4.4 建议执行顺序（待授权）
1. 用户先对 R1/R2 做决定（Private / 保持 Public 但移除素材 / 取得许可）。
2. 合并 PR #1、#2（无冲突，可任意顺序）；需要时按 §2.2 追加小 PR 补系列名与规格对齐。
3. 文档口径统一与路径占位符替换（R3、R4）。
4. About/Topics 与 Secret scanning（最后做，且仅在 1 之后）。

## 5. 待用户授权 / 需主控裁定事项

1. 是否合并 PR #1（Asuka）与 PR #2（Rei）。
2. R1/R2：Asuka（及 Rei）是否恢复 Private、或移除素材/重建仓库、或取得权利人许可——**涉及权限与历史重写，单独裁定**。
3. 是否替换当前树中的本机路径（R4）；是否重写历史（不建议在 R1 决定前做）。
4. 是否应用 About/Topics、是否开启 Secret scanning/Push protection。
5. 是否为 Rei 补 `ASSET_RIGHTS.md`/LICENSE 说明（**LICENSE 选择必须由用户决定，本轮不改**）。
