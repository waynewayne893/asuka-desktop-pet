# ASUKA-SUMMER-T4-A 动作生成记录

向右跑动作的新版条带与逐帧说明见 [摆臂修订](running-right-arm-revision/REVISION.md)。

## 冻结输入

- Asuka 工作分支 `variant/asuka-summer-init`，提交 [`18ac38db01c9c05d20c2b933d7a5511400d93b95`](https://github.com/waynewayne893/asuka-desktop-pet/commit/18ac38db01c9c05d20c2b933d7a5511400d93b95)。
- 核验了原图 `7ab5ddfd6075ec6b77cd934748fc9b4f2452599865bcbdf39ee05659fd1c2998`、派生 RGBA 母版 `a6804880179d51545d8a3ffaf57253219385ddab46c217c7f728321acd418ec7` 和 192×208 冻结单格 `57d25f5f290c5e9ebb80ad88671055a23dd7158d0f76525c9ccc17501df53b71` 的 SHA-256。预览采用 196 px 目标可见体高和 `(96, 202)` 脚底锚点。[冻结清单](https://github.com/waynewayne893/asuka-desktop-pet/blob/18ac38db01c9c05d20c2b933d7a5511400d93b95/variants/asuka-summer/masters/ASUKA_SUMMER_ART_FREEZE_MANIFEST.json)
- 依照项目状态，本批由 Codex 生成真实动作帧。GrokBot 接续工程标准化、正式 QA 与图集装配。[项目状态](https://github.com/waynewayne893/asuka-desktop-pet/blob/18ac38db01c9c05d20c2b933d7a5511400d93b95/variants/asuka-summer/docs/ASUKA_SUMMER_PROJECT_STATUS.md) · [T4 接收说明](https://github.com/waynewayne893/asuka-desktop-pet/blob/18ac38db01c9c05d20c2b933d7a5511400d93b95/variants/asuka-summer/docs/T4_BATCH1_INTAKE.md)

## 生成批次

使用 `create-pet` 美术阶段的参考图约束与逐动作条带流程，在 Codex ImageGen 中生成，每次均请求 `transparent_background=true`。表中母版指 SHA-256 为 `a6804880…ec7` 的冻结派生图。`prompts/` 保存实际提交的完整提示词与额外参考。`raw/` 保存生成器返回的原始 PNG 字节，包括备用版本。

| 输出 | 参考图 | 取舍 |
| --- | --- | --- |
| `raw/idle-v1.png` | 冻结母版与 192×208 冻结单格 | 选用。六帧，编号 `02` 为闭眼，首尾睁眼。两鞋同一侧的红色轮廓位置在原图槽位间最多相差 1 个源像素。 |
| `raw/running-right-v1.png` | 冻结母版与 192×208 冻结单格 | 末帧发梢触及右边界。 |
| `raw/running-right-v2.png` | 冻结母版、`running-right-v1.png` | 八帧完整。侧脸遮挡使远侧发饰在多帧中难以辨认，躯干升降较弱。 |
| `raw/running-right-v3.png` | 冻结母版、`prompts/running-right-v3-pose-guide.png` | 按左右肢体分色的姿势参考尝试加强跑姿。两端余量较窄，个别手臂轮廓不够清楚。 |
| `raw/running-right-v4.png` | 冻结母版、`running-right-v3.png` | 选用。八帧完整，脚与发梢均有留白。编号 `00`／`04` 接近落地，`01`／`05` 屈膝，`02`／`06` 蹬地换步，`03`／`07` 腾空。 |
| `raw/running-right-v5.png` | 冻结母版、`running-right-v4.png` | 尝试强化手表，输出的低透明度边缘杂色更多，手表依然偏淡。 |
| `raw/running-right-v6.png` | 冻结母版、`prompts/running-right-v3-pose-guide.png`、`prompts/running-right-v6-watch-reference.png` | 手表红色更醒目，但随帧切换到可见的另一侧手腕。首两姿势横向范围重叠，最右一帧也仅余 3 px 实体留白（Alpha ≥ 8）。 |

## 文件与透明度

- `frames/idle/` 含 6 张源尺寸 PNG，`frames/running-right/` 含 8 张源尺寸 PNG，编号从 `00` 起，按播放顺序。候选帧沿实体间的空隙裁切，保留各动作的共同纵坐标；仅清零 Alpha 小于 8 的像素。裁切坐标、原图映射和 SHA-256 见 `FRAME_SOURCES.json`。
- 原始条带返回时已经是 RGBA，含真实零 Alpha 像素和半透明像素。生成器内部如何得到 Alpha 未核验。候选帧未对不透明背景做去背。原图保留包括低 Alpha 残色在内的原始字节。
- `previews/contact-light.png`、`previews/contact-dark.png` 为明暗背景帧览。四个 `.apng` 提供两种背景的循环播放。预览将画面映射到 192×208，idle 的 196 px 体高在 `Alpha ≥ 128` 上测量。向右跑采用组内统一缩放，保留着地与离地的高度差。
- 跑步时可见腕部的红色在部分帧偏淡，远近肢体在交叠帧也较难分辨。两组跑姿的手臂轮廓有变化，部分帧的左右脚归属仍需逐帧确认。正式验收由 GrokBot 接续。
