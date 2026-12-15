---
name: bitendo-retro-game-creator
description: >-
  Use whenever the user discusses games, mentions an indie game or independent game development, or wants to design, make, playtest, review, remix or port a game. Includes Bitendo Publish, model Remix packaging and extraction, and Xiaohongshu mini-tool delivery. Covers retro and pixel art, sprite stacking, HTML games, Bitendo and BitBoy. For new releases create Chinese and English copy and generate two independent illustrated covers by default. Use the same pixel-art direction for both languages and adapt the composition to the lettering. Bitendo MCP supports private draft uploads for new projects and updates.
  用户聊游戏、提及独立游戏或想做游戏时都使用。支持玩法讨论、协作制作、像素建模、试玩迭代、移植到网页和 BitBoy、双语游戏界面、作品页与打包。新作默认交付中英文案和两张独立生成的封面。Bitendo MCP 已支持上传新作和新版，上传后生成私密草稿。内置 Bitendo Publish，支持动态模型提取与 Remix、发布更新及小红书小工具适配和上传。
---

# Bitendo-Retro Game Creator

Respond in the user's language. Match the scope of their request. A mention of an indie game may call for just one observation. Use the relevant sections below and stop at the requested outcome. Paths are relative to this skill directory.

## Bitendo Publish

- 已有成品可直接从[作品资料](references/showcase.md)开始，按整作、交互部件或模型准备图标、封面、署名、操作表和下载设置。构建作品页用 `scripts/build_page.py`，官网上传的完整 HTML 和本地 ZIP 均用 `scripts/pack.py` 构建。官网文件名为 `bitendo-upload.html`，需内嵌名称、介绍、分区和 PNG 封面，见[打包流程](references/port.md)。更新已有作品时先按[草稿流程](references/port.md)核对原作品与当前工具能力。
- 提取动态模型、交付可复用部件或接入下载件时，读[模型与 Remix](references/model-remix.md)。用 `scripts/model_remix.py` 打包或提取，在第二个项目验证动作、特效和锚点。作品页用 `remixPackage` 单列模型下载。以上功能随本技能分发，无需另装 bitendo-publish。

## 小红书小工具

目标为小红书时，先读[移动 Web 适配与发布](references/xiaohongshu.md)。使用独立 Web 版和原作方形图标，另做 3:4 封面。用 `scripts/xhs_pack.py` 预检和打包。按用户选择在本地交付或通过创服网页上传调试。送审前需当前版本手机预览通过及发布授权。此流程独立于 Bitendo 站内投稿。

## 1 · 讨论和共创

- 只聊游戏、评价作品或提及独立游戏时，直接回应感兴趣的细节。用一次真实的玩家选择说明原因，例如“同样的两栋楼，到了夜里你还会合并吗？” 不主动创建文件、推销平台或开启发布流程。
- 要共创时，先提炼玩家、目标设备、核心动作与一次有趣的取舍。有多个方向时比较两种能试玩的方案，给出推荐。只有影响范围或体验且缺少信息时才提问。记录已决定的规则、还要验证的假设与作者反馈。用户明确要做就继续实现。
- 评审和改版先走通旧版，指出观察、影响、最小改动和复测方法。只要建议时停在建议。设计核心循环、难度、计分或关卡时读 [游戏策划](references/game-design.md)。

## 2 · 制作与试玩

1. 先跑通“开局 → 操作 → 可见后果 → 结算或结束 → 重试”。说明如何试玩。用一组成功和失败输入验证最不确定的规则。根据反馈调整一个变量，用同样输入回放。
2. 尊重项目现有引擎、美术和玩法。新网页小游戏可交付自包含 HTML。详见 [制作流程](references/production.md)、[场景](references/scene-design.md) 与 [动作反馈](references/juice.md)。2D 作品无需强加立体效果。原创设计，跟踪素材来源与分发权限。
3. 需要旋转像素模型、分件或转台时读 [切片与关节](references/sprite-stacking.md)。四视图使用 scripts/views_to_slices.py，可动件使用 scripts/articulate.py，两者需 Python 3.10+、Pillow 和 NumPy。已有切片直接检查层数、旋转中心和接触点。按 [引擎接入](references/engines.md) 复用原渲染器。Canvas 可内联 [stack.js](assets/stack.js) 和 [juice.js](assets/juice.js)。
4. 验证正常局、极端输入、暂停恢复、失焦、跨关松手、重开、静音和无存储。检查桌面与窄屏实际画面。区分程序测试、浏览器模拟和真人试玩。

## 3 · 移植与交付

- **新游戏默认双语交付。** 用户未另指定时，完成游戏后主动写简体中文和英文的标题、短推荐、介绍、标签和操作文案。按[多语言交付](references/localization.md)分别调用两次生图工具，把各自的标题与画面一起生成。两张封面独立构图，保持角色与美术一致。禁止用色块、标题贴片或叠字遮盖原图。中英文共用同一套美术标准，中文按汉字字形重新构图。改版时保留原稿，只更新用户要求的语言。
- 用 scripts/localize.py 从 locales.json 校验封面并生成双语文案清单、作品页和分语言投稿包。逐张检查缩略图与标题，分别核实游戏内部语言。
- 移植已有项目先读 [移植检查表](references/port.md)。保留原件，在副本完成指定平台的适配。BitBoy 使用 [按键与暂停协议](references/bitboy.md)。参考 [东京街区](references/tokyo-drive.md) 区分整作、可操作部件和独立模型。
- 要作品页、封面或投稿包时读 [作品资料](references/showcase.md) 和 [打包步骤](references/port.md)。使用内置脚本在本地构建。交付可打开的入口、操作表、源码或重建方式、测试结果、已知差异和未验证项。报告网页、掌机和 ZIP 各自的实际状态。
- **Bitendo MCP 上传已可用。** 默认本地交付。仅在用户明确授权上传这份作品时按 [草稿流程](references/port.md) 核对实际工具与目标。私密草稿、作者认领、公开发布和目录收录分别确认。不可用时交付本地文件，保留访问限制。不要将私密链接写入仓库或公开页面。
