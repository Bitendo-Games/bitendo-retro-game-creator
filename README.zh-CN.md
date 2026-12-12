<p align="center">
  <a href="https://bitendo.online"><img src="skills/bitendo-retro-game-creator/assets/brand/bitendo-white.svg" width="320" alt="Bitendo"></a>
</p>

# Bitendo-Retro Game Creator

[English](README.md) · **简体中文** · [七款游戏制作手记](docs/games.zh-CN.md) · [Bitendo 官网](https://bitendo.online)

用一个 Codex 技能聊独立游戏、一起做出能重玩的第一局，再把已有作品移植到网页和 BitBoy。可以从一个小问题聊起，比如「车顶再放一只泰迪熊，为什么会让人紧张？」

| [车顶叠叠乐](docs/games.zh-CN.md#车顶叠叠乐) | [TOYKO 2048](docs/games.zh-CN.md#toyko-2048) | [Coffee Timing](docs/games.zh-CN.md#coffee-timing) |
| --- | --- | --- |
| ![吊钩带着泰迪熊在绿色小车上方摆动](docs/images/stack.webp) | ![夕阳下的立体街区棋盘](docs/images/city.webp) | ![咖啡滴正落向杯口](docs/images/coffee.webp) |

> **MCP 上传仍在测试。** 可选的 Bitendo 工具目前仅创建临时私密试玩草稿。认领、确认公开、目录收录需要分别完成。无 MCP 也能在本地完成制作、移植和打包。

## 安装

把下面这句话发给 Codex。

```text
请安装这个 Codex 技能 https://github.com/Bitendo-Games/bitendo-retro-game-creator/tree/main/skills/bitendo-retro-game-creator
```

也可以下载仓库，把[技能目录](skills/bitendo-retro-game-creator)整个复制到 `~/.codex/skills/`，自定义环境使用 `$CODEX_HOME/skills/`。重启 Codex 即可。无需另装旧技能，新技能保留一份即可。

已开启自动调用，覆盖中英文游戏讨论、提及独立游戏、策划、开发和移植。每次是否选中由客户端决定。输入 `$bitendo-retro-game-creator` 可明确指定。

## 可以这样聊

| 目标 | 发给 Codex 的话 |
| --- | --- |
| 讨论 | 我玩了款独立游戏，放歪一件东西就整摞倒了。怎样才能看出是哪一层先失衡？ |
| 共创 | 一起做个单键送货游戏。先让我在屋顶上送完第一单，失败能立刻重试。我试试手感再加关。 |
| 调整 | 刚才连续三次松手太晚。保留原计分，让我关掉声音也能看准落点。 |
| 移植 | 把我的 HTML 游戏移植到 BitBoy，A 键跳跃，保留桌面操作。检查打开帮助时长按会不会卡住。 |
| 交付 | 生成本地作品页和投稿 ZIP，校验通过就停在本地。 |

## 从点子到交付

1. **做出一局。** 和作者选定玩家动作，先实现能验证它的最短流程，比较成功、失败和重试。已有项目沿用原引擎。
2. **打磨画面和反馈。** 可用平面像素画，也可以把四视图做成分层切片。转动部件检查连接点，让特效与模型共用支点。内置 Canvas 渲染和粒子工具。
3. **完成移植。** 在副本中对照原版，用键盘、触摸和目标掌机按键重走同一局。检查失焦、暂停、受限存储与窄屏布局。
4. **本地交付。** 保留源码、可玩入口、操作表和测试记录。按需生成作品页和独立投稿包。[移植与打包步骤](skills/bitendo-retro-game-creator/references/port.md) · [技能入口](skills/bitendo-retro-game-creator/SKILL.md)

工具使用 Python 3.10 及以上版本。生成作品页仅需标准库，校验 ZIP 需要 Pillow，四视图切片和关节模型还需要 NumPy。[多语言交付](skills/bitendo-retro-game-creator/references/localization.md)支持本地化介绍、封面排版和分语言投稿包。可选的封面工具使用 Python Playwright 与 Chromium。

[七款游戏制作手记](docs/games.zh-CN.md)记录了计分、视线引导、平衡、节奏和状态切换的具体做法。案例仅收录压缩后的实机图与制作笔记，游戏工程和可玩文件保留在原项目。

## 来源

整合 Bitendo 的游戏策划与发布流程。分层建模工具和部分参考资料改编自 Daniel White 的 [sprite-stacking](https://github.com/danielwh2/sprite-stacking)，保留其 [MIT 许可](skills/bitendo-retro-game-creator/references/LICENSE-sprite-stacking.txt)。
