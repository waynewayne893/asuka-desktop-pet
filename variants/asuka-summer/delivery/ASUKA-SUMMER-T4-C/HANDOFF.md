# ASUKA-SUMMER-T4-C｜GrokBot 交付清单

来源为 `variant/asuka-summer-init@0bd9e6089feff5d9dd2c4ffdcbbdcd10e046fc0d`。角色参考使用冻结原图和 192×208 冻结单格。原图 SHA-256 为 `7ab5ddfd6075ec6b77cd934748fc9b4f2452599865bcbdf39ee05659fd1c2998`，单格 SHA-256 为 `57d25f5f290c5e9ebb80ad88671055a23dd7158d0f76525c9ccc17501df53b71`。

| 候选 | 帧数 | 预览 | 待验收 |
| --- | ---: | --- | --- |
| 向左跑返修 | 8 | [明背景帧览](previews/running-left-light.png) · [暗背景循环](previews/running-left-dark.apng) | 重点复看戴表近臂的连续过渡、远侧右腕、两半周期的接触腿与明暗区分。 |
| `failed` | 8 | [明背景帧览](previews/failed-light.png) · [暗背景循环](previews/failed-dark.apng) | 下沉、皱眉、短叹及恢复是否够易读。 |
| `waiting` | 6 | [明背景帧览](previews/waiting-light.png) · [暗背景循环](previews/waiting-dark.apng) | 询问手势是否自然，右手张掌帧的手指形态。 |
| `review` | 6 | [明背景帧览](previews/review-light.png) · [暗背景循环](previews/review-dark.apng) | 审视动作幅度较轻，确认与 idle 和 working 的读感差异。 |
| 注视 | 16 | [明背景帧览](previews/gaze-light.png) · [暗背景顺时针预览](previews/gaze-dark.apng) | 原生尺寸逐方向盲检，重点比较 022.5°／045°、180°／202.5° 和 315°／337.5°。 |

`raw/` 留存各次 ImageGen 输出，`prompts/` 留存实际提示词和参考图清单。候选 `frames/` 是源分辨率 RGBA 裁切，保持源条带的纵坐标。每帧裁切坐标、完整哈希、角色观察和预览定位参数见 [FRAME_SOURCES.json](FRAME_SOURCES.json)。各次取舍见 [GENERATION_LOG.md](GENERATION_LOG.md)。

预览使用 192×208 单格、196 px 目标可见体高与 (96,202) 目标锚点，由 Asuka 接收脚本的站立或接触帧配方处理。16 个方向共享一套缩放，按各源条带的脚底中线对齐，依 Rei `58e9fe1` 的 R9/R10 顺序显示。源裁切与预览各自用途见帧来源清单。预览内的透明边缘以明暗合成检查，PNG 是否在 ImageGen 内部经由蒙版生成未知。

本包为受控工作区内的美术候选。由 GrokBot 根据候选帧和原图重新执行工程接收，验收结论由用户确认。
