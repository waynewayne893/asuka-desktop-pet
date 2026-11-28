# package/｜明日香·黄裙夏日版 V1.0（`asuka-summer`）Codex Pets v2 安装包（候选，未运行验收）

> 含权利未核实的第三方角色同人素材。仅在工作分支 `variant/asuka-summer-init` 上保存，**不是公开发布**。未合并 `main`、未开 PR、未发布 Release。

| 文件 | 说明 |
| --- | --- |
| `asuka-summer/pet.json` | `id: asuka-summer`，`displayName: 明日香·黄裙夏日版`，`spriteVersionNumber: 2`，`spritesheetPath: spritesheet.webp`（与现有 asuka-school / asuka-work、rei-* 包同格式） |
| `asuka-summer/spritesheet.webp` | 1536×2288 RGBA，无损 WebP（VP8L，exact），8×11 格、每格 192×208 |
| `asuka-summer-codex-pet-v2.zip` | 安装用 ZIP：只含 `asuka-summer/pet.json` 与 `asuka-summer/spritesheet.webp`（确定性打包，时间戳固定） |
| `asuka-summer-spritesheet-extended.png` | 同一图集的 PNG（像素与 WebP 逐字节一致），仅供查看/复核 |
| `T5_ASSEMBLY_REPORT.json` | 装配与 Rei 校验器结果（逐格来源与哈希） |
| `SHA256SUMS.txt` | 本目录文件哈希 |

## 图集布局（Rei v2 协议，`rei_atlas_tools.py` @58e9fe1）

| 行 | 状态 | 帧数 | 时序 (ms) |
| ---: | --- | ---: | --- |
| 0 | idle（+ R0C6 中性格 = idle_00 原样拷贝） | 6 | 280,110,110,140,140,320 |
| 1 | running-right | 8 | 120×7, 220 |
| 2 | running-left | 8 | 120×7, 220 |
| 3 | waving | 4 | 140×3, 280 |
| 4 | jumping | 5 | 140×4, 280 |
| 5 | failed | 8 | 140×7, 240 |
| 6 | waiting | 6 | 150×5, 260 |
| 7 | running（工作/思考） | 6 | 120×5, 220 |
| 8 | review | 6 | 150×5, 280 |
| 9 | 注视 000…157.5°（顺时针，000 朝上，090 朝屏幕右） | 8 | 指针选格 |
| 10 | 注视 180…337.5° | 8 | 指针选格 |

共 74 个有内容格（57 动作 + 16 注视 + R0C6）+ 14 个全透明空格。

## 安装（由用户的 Codex 用内置桌宠机制完成）

与现有明日香包相同：把 `asuka-summer/` 文件夹（`pet.json` + `spritesheet.webp`）放进本机 Codex 宠物目录（Windows 例：`C:\Users\<用户>\.codex\pets\asuka-summer\`），在 Codex 桌面应用“设置 → Pets”点刷新，选择“明日香·黄裙夏日版”，用 `/pet` 或 Show pet 显示。不覆盖 asuka-school / asuka-work / rei-*。官方说明：[Pets](https://learn.chatgpt.com/docs/pets)。

## 状态

- 美术：用户 Cheng Guo 于 2026-11-28 人工验收全部 73 个动作/注视帧（详见 `docs/T5_ASSEMBLY_AND_BATCH3_RECORD.md`）。
- 离线校验：结构检查全部通过；Rei“每格恰好 1 个 alpha≥128 连通域”启发式规则对 8 格报警（1–2 px 发梢由半透明边连接），未改动美术。
- **运行时：未测试，不得标 PASS**。安装待用户的 Codex 执行。权利：未核实。

重建：`python3 tools/t5_assemble.py --root . --rei-tools <rei 仓库 fix/p4d-package-integrity 的 06_共用工具> --out package`（逐字节可复现）。
