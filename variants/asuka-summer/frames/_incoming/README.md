# _incoming/｜原始投放目录

把尚未切到 192×208 的原图放在对应子目录：

- `idle/`：6 张 idle 原图
- `running-right/`：8 张 running-right 原图

建议文件名与验收名一致（`idle_00.png` …）。若使用其他名字，请在交接说明里写清播放顺序。

此目录的图像默认被 git 忽略（体积大、未标准化）。规范化后的 192×208 帧会写到 `frames/<state>/`，再进入 QA。
