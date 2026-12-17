<h1 align="center">安装 Retro Game Creator</h1>

<p align="center">
  <a href="INSTALL.md">English</a> &nbsp;·&nbsp; <strong><a href="INSTALL.zh-CN.md">简体中文</a></strong>
</p>

<p align="center">
  <a href="README.md#zh-cn">Skill 介绍</a> &nbsp;·&nbsp; <a href="docs/games.zh-CN.md">七款游戏制作手记</a> &nbsp;·&nbsp; <a href="https://github.com/Bitendo-Games/bitendo-retro-game-creator/issues">反馈问题</a>
</p>

## 让 Codex 安装

把下面这段话发给 Codex。链接直接指向含有 `SKILL.md` 的文件夹。

```text
请从以下 GitHub 目录安装 bitendo-retro-game-creator。若已安装，先告诉我现有版本的位置。
https://github.com/Bitendo-Games/bitendo-retro-game-creator/tree/main/skills/bitendo-retro-game-creator
```

安装后重启 Codex，在新对话里试试下方的第一局。Bitendo Publish、模型 Remix 和切片工具已经随包提供。

## 手动安装

1. [下载仓库 ZIP](https://github.com/Bitendo-Games/bitendo-retro-game-creator/archive/refs/heads/main.zip) 并解压。也可以直接使用已有的仓库副本。
2. 将 [skills/bitendo-retro-game-creator](skills/bitendo-retro-game-creator) 整个文件夹复制到 `~/.codex/skills/`。自定义环境使用 `$CODEX_HOME/skills/`。保留同目录的 `agents/`、`assets/`、`references/` 和 `scripts/`。
3. 确认路径为 `~/.codex/skills/bitendo-retro-game-creator/SKILL.md`。更新时先将旧版备份到技能目录外，只保留一个启用的副本，然后重启 Codex。

## 试做第一局

> $bitendo-retro-game-creator 做一个单键屋顶送货游戏。按住蓄力、松手跳跃，送达显示用时，掉下去可以立刻重试。给我本地 HTML，先别上传。

打开游戏，试一次短按和一次长按，看看能否落到对面的屋顶。失败后重试，确认计时归零。接下来可以直接说「保留跳跃距离，只把落点提示调亮」。平时可以直接用中英文聊游戏，手动指定 Skill 时使用上面的 `$` 名称。

## 按需准备工具

| 想做什么 | 需要准备 |
| --- | --- |
| [生成本地作品页](skills/bitendo-retro-game-creator/references/showcase.md) | Python 3.10 或以上版本，使用标准库 |
| [校验投稿 ZIP](skills/bitendo-retro-game-creator/references/port.md) | 同一 Python 环境中的 Pillow |
| [四视图切片和关节模型](skills/bitendo-retro-game-creator/references/sprite-stacking.md) | Pillow 和 NumPy |
| [适配小红书小工具](skills/bitendo-retro-game-creator/references/xiaohongshu.md) | 小红书官方开发工具，上传调试时还需账号授权 |

**Bitendo MCP 上传已可用。** 本地试玩、移植和打包无需连接 MCP。要通过 Codex 上传，请另行连接 Bitendo MCP，确认工具列表中有 `create_draft`。上传后打开私密链接试玩，登录认领并确认发布后再分享公开链接。

## 常见问题

**找不到 Skill？** 检查是否多套了一层仓库目录，确认 `SKILL.md` 与 `scripts/` 同级。重启后在新对话中输入 `$bitendo-retro-game-creator`。

**已经有游戏了？** 打开项目目录，直接说「这款游戏目前只能手机竖屏玩，保留触控，补上电脑键鼠和 BitBoy」。Codex 会先试玩，再在副本里[分别适配并验证](skills/bitendo-retro-game-creator/references/adaptation.md)。从零创作时，等主要操作稳定后再主动提出适配方案。

**哪里能看到完整例子？** [七款游戏制作手记](docs/games.zh-CN.md)包含实机截图、设计取舍和复测方法。各游戏的源码与可玩文件由原项目维护。

<p align="center">
  <a href="README.md#zh-cn">Skill 介绍</a> &nbsp;·&nbsp; <a href="https://bitendo.online/">去 Bitendo 玩游戏</a>
</p>
