# Asuka Desktop Pet | 明日香桌面宠物

**An EVA-inspired, unofficial desktop pet design and animation project for Codex Desktop Pets.**

以《新世纪福音战士》明日香为灵感的非官方桌宠设计实践，探索统一角色美术、状态动画图集与桌面端宠物接入。

> **Project status / 项目状态：** 校服与白色战斗服两套历史版本已完成用户实机选择及播放验证。混合形态完成最小运行测试，非完整自动换装机制。公开展示不等于开源或获得素材再分发授权。

## Character variants / 角色版本

| Variant | 角色形态 | Recorded status |
| --- | --- | --- |
| `asuka-school` | 日常校服 | 本地选择、播放已验证 |
| `asuka-work` | 白色战斗服（02） | 本地选择、播放已验证 |
| `asuka-mixed-test` | 校服 / 战斗服状态混合 | 最小任务测试通过；完整产物未入库 |

### Design highlights / 美术特色

- 约 3.5 头身的精致 Q 版；保留橙红长发、蓝眼与红色发饰。
- 两种服装共享人物比例、脸型及角色气质。
- 以统一动作状态和透明图集适配桌宠显示，而非开发独立桌面应用。

## Engineering / 工程实现

| Specification | Recorded baseline |
| --- | --- |
| Target | Codex Desktop Pets |
| Standard animation | 9 states, 57 frames per outfit |
| Extended gaze | 16 directional frames per outfit |
| Historical extended atlas | 1536 × 2288, 8 × 11 grid |
| Asset format | Transparent WebP |
| Validation | Structure, visual review, hash checks, local playback |

```mermaid
flowchart LR
    A[Character baseline] --> B[Animation assets]
    B --> C[Sprite atlas]
    C --> D[Quality checks]
    D --> E[Desktop validation]
```

The mixed prototype maps different outfit rows to existing pet states. It does not implement an independent outfit-switching API or guarantee outfit locking during every task.

## Project documentation / 工程文档

| Document | 内容 |
| --- | --- |
| [Project overview](docs/README_项目综述.md) | 项目目标与历史决策 |
| [Art specification](docs/02-美术规格书.md) | 人物比例与视觉一致性 |
| [Integration and validation](docs/07-最终接入与验收报告_工作稿.md) | 历史接入与运行证据 |
| [Mixed-mode experiment](docs/08-混合双形态最小测试_工作稿.md) | 状态映射实验及限制 |
| [Agent guidelines](AGENTS.md) | 工程保护与接续约束 |
| [Historical README](https://github.com/waynewayne893/asuka-desktop-pet/blob/1e52fc5c20b947a2570695f94c968990c32fd025/README.md) | 原始归档说明与范围 |

## Reuse and limitations / 复用与边界

The [Rei Desktop Pet project](https://github.com/waynewayne893/rei-desktop-pet) extends the animation workflow into a more structured, cross-platform production and validation pipeline.

本仓库是历史素材与工程记录归档，并非完整源码工程。部分制作脚本、过程资产、QA 原始记录及混合版产物未纳入 Git；不能承诺从干净克隆重建或重新安装全部版本。原生桌面端兼容性以实际安装版本的验证为准。

## Rights and public visibility / 权利与公开范围

This is an unofficial fan project, not affiliated with or endorsed by the EVA rights holders or OpenAI. All underlying character, franchise and trademark rights remain with their respective owners.

当前公开可见性不代表素材已获公开发布或再分发许可。仓库原有 [LICENSE](LICENSE) 为 All Rights Reserved，不授予第三方角色素材权利；[ASSET_RIGHTS.md](ASSET_RIGHTS.md) 与 [PUBLIC_RELEASE_CHECKLIST.md](PUBLIC_RELEASE_CHECKLIST.md) 仍记录未完成的权利与公开发布审查。未获得必要授权前，不提供新的素材下载推广或正式公开发行入口。

---

*Personal engineering portfolio · Character design · Sprite animation · Evidence-based validation*
