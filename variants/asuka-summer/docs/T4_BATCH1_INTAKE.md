# T4 首批动作交接说明｜idle 6 + running-right 8

> **状态（2026-11-28，America/Tijuana）**：Cheng Guo 对 running-right v7（来源提交 `a188b6d`）评语「可以过，没问题」，随后说「推送并且开始下一批」。按此，**user approved batch 1 and requested next batch**。idle 6 帧与 running-right v7 8 帧已作为规范化 192×208 RGBA 验收格入库 `frames/idle/`、`frames/running-right/`。跑步采用接触帧对齐（接触帧 00/04 脚底线 y=202，统一缩放 s≈0.3976）。QA 与预览见 `qa/T4_BATCH1_V7/`。已验收帧禁止重复生成。已知保留备注：1→2 / 5→6 换臂较硬；腿复用 v4，成对下半身几乎相同。本批准是人工美术验收，**不是运行时 PASS**；权利仍未核实。下一批尚未开始。

静态母版已于 2026-11-27 冻结（196 px，脚底锚点 (96, 202)）。本批 **只收** 这两套动作，不提前扩展到其他状态，也不重做母版。

动作帧必须来自你自己或已授权的生产管线。仓库里的脚本只做标准化、检查和预览，**不会**生成或重绘角色。

## 1. 怎么把 14 帧交给执行器

任选一种即可：

1. **在对话里直接附上 14 张图**，并注明播放顺序（或按下面的文件名命名）。
2. **放到本地投放目录**（大图、未裁切的原图更适合这种方式）：
   - `variants/asuka-summer/frames/_incoming/idle/`（6 张）
   - `variants/asuka-summer/frames/_incoming/running-right/`（8 张）
3. 若你已经切好 192×208 RGBA PNG，也可以直接放到：
   - `variants/asuka-summer/frames/idle/idle_00.png` … `idle_05.png`
   - `variants/asuka-summer/frames/running-right/running-right_00.png` … `running-right_07.png`

`_incoming/` 里的原图默认不进 git。规范化后的 192×208 帧会写进 `frames/<state>/`。

## 2. 命名与格式

| 状态 | 数量 | 文件名 | 最终格式 |
| --- | ---: | --- | --- |
| idle | 6 | `idle_00.png` … `idle_05.png` | 192×208 RGBA PNG |
| running-right | 8 | `running-right_00.png` … `running-right_07.png` | 192×208 RGBA PNG |

- 编号从 `00` 起，按播放顺序。
- 不要用 JPEG。保留真实 alpha；不要把不透明图去背后说成原生透明。
- running-right 必须是向**右**跑。
- 尺度参考冻结母版：可见体高约 196 px，脚底 (96, 202)。若你交的是大尺寸原图，脚本可用与母版相同的 Lanczos 适配把它放入单格（`--normalize fit` 或默认 `auto`）。已经是 192×208 的图默认只清 `alpha<8`，不再缩放（`--normalize auto`）。

时序参考（毫秒，与 Rei / Codex Pets 一致）：

- idle：280, 110, 110, 140, 140, 320
- running-right：120×7 + 220

## 3. 收到帧之后脚本会做什么

在仓库根目录：

```bash
python3 variants/asuka-summer/tools/t4_batch1_qa.py --root variants/asuka-summer --normalize auto
```

若投放的是未裁切原图：

```bash
python3 variants/asuka-summer/tools/t4_batch1_qa.py --root variants/asuka-summer --normalize fit
```

输出：

- `qa/T4_batch1_QA_idle.json` / `.md`
- `qa/T4_batch1_QA_running-right.json` / `.md`
- `qa/t4-batch1/<state>/`：明暗背景的原生尺寸与 4× 联系表、GIF / APNG / 无损 WebP 动画预览

检查内容：真实 alpha、透明像素下的隐藏 RGB、边缘残色/白边、画布边框是否透明、连通域（长发分叉默认只警告）、帧间高度/脚底锚点抖动、相对冻结母版的尺度，以及发色、裙色、红鞋、发饰、项圈、手表的颜色与像素量（阈值见 `tools/t4_batch1_config.json`）。

硬性失败（边框溢色、隐藏 RGB、缺帧、尺度/锚点超出硬阈值、关键色缺失等）会使脚本以非 0 状态退出。自动化 `PASS_AUTOMATED` **不等于** 人工验收通过。

## 4. 验收门槛

1. 14 帧到齐，命名与数量正确。
2. 自动化 QA 无硬性失败，预览已生成。
3. 用户按 `qa/T4_BATCH1_QA_TEMPLATE.md` 完成人工验收（裙摆、长发、红鞋、配饰、比例、越格、锚点、左右语义）。
4. 通过后才补其余标准状态与 16 个方向注视帧；已验收帧不再重做。

## 5. 自检（无真实帧时）

```bash
python3 variants/asuka-summer/tools/t4_batch1_qa.py --root variants/asuka-summer --selftest
```

只在内存里用冻结母版单格做复制与注入故障测试，不向 `frames/` 写入任何假帧。
