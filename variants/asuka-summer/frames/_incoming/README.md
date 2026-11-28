# _incoming/｜原始投放目录

把尚未切到 192×208 的原图放在对应子目录。第二批也可直接放到 `delivery/ASUKA-SUMMER-T4-B/<state>/`（见 `docs/T4_BATCH2_INTAKE.md`）。

已验收（第一批，勿覆盖）：

- `idle/`：6 张
- `running-right/`：8 张

第二批待收：

- `running-left/`：8 张
- `waving/`：4 张
- `jumping/`：5 张
- `running/`：6 张（工作/专注姿态，不是横向跑步）

建议文件名与验收名一致（`<state>_00.png` …）。若使用其他名字，请在交接说明里写清播放顺序。

此目录的图像默认被 git 忽略（体积大、未标准化）。规范化后的 192×208 帧会写到 `frames/<state>/`，再进入 QA。
