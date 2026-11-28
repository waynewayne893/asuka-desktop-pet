# qa/T5_ATLAS_ASSEMBLY｜T5 整图预览

- `previews/T5_atlas_contact_light.png` / `_dark.png`：`package/asuka-summer/spritesheet.webp` 全部 11 行、逐格标注（R行C列、注视角度/方位、NEUTRAL、BLANK），明/暗背景。
- `previews/T5_row<N>_<state>_2x.gif`：每行按 Rei ROW_DURATIONS 播放的 2× 循环；`T5_rows9-10_look_sweep_2x.gif`：16 个注视方向按顺时针依次播放（180 ms/格，仅供浏览，运行时由指针选格）。
- 所有预览均从打包后的 WebP 解码生成。装配与校验结果见 `package/T5_ASSEMBLY_REPORT.json` 与 `docs/T5_ASSEMBLY_AND_BATCH3_RECORD.md`。不是运行时 PASS。
