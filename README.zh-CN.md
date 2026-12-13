# Bitendo-Retro Game Creator

[English](README.md) · **简体中文** · [安装](#安装) · [七款游戏制作手记](docs/games.zh-CN.md) · [Bitendo 官网](https://bitendo.online)

![猫猫方块、Tokyo 2048 和憨豆的小车三张 BitBoy 游戏卡带](docs/images/launch/cover-zh.webp)

用这个 Codex 技能，把点子做成能玩的第一局。已有 HTML 游戏？保留原来的玩法，适配 BitBoy 按键，再做一张带封面、操作说明和试玩入口的卡带。

## 把模型做成游戏

![Tokyo 2048 的棋盘上，东京铁塔从一排像素商店中升起](docs/images/launch/tokyo-2048-zh.webp)

[Tokyo 2048](docs/games.zh-CN.md#tokyo-2048) 里的东京铁塔由 105 层像素切片叠成。把建筑模型放进 4 × 4 棋盘，给相同的建筑加上合成规则，玩家就能滑动街区，把两座晴空塔合成一座东京铁塔。

**友情链接** · [Daniel White 的 Sprite Stacking 3D 切片项目](https://github.com/danielwh2/sprite-stacking) 演示了如何从四张像素视图制作能旋转的模型。

## 用 Remix 模型给街区加个新角色

![东京街区实机画面，哥斯拉转向街角商店并吐出蓝色光束](docs/images/launch/tokyo-drive-zh.webp)

[东京街区](docs/games.zh-CN.md#东京街区)里的哥斯拉一转身，光束也要跟着转。拿到可复用的 [Remix 模型包](skills/bitendo-retro-game-creator/references/model-remix.md)后，可以让 Codex 保留模型的动作和特效，把移动、碰撞和建筑反应交给你的游戏处理。

## 让朋友试玩你的卡带

![向 Codex 提出上传猫猫方块的请求，BitBoy 屏幕显示游戏封面](docs/images/launch/codex-zh.webp)

用内置的 Bitendo Publish 为[猫猫方块](docs/games.zh-CN.md#猫猫方块)生成本地作品页，先在 BitBoy 上试试旋转和直落。想分享时，可以对 Codex 说「把猫猫方块上传到 Bitendo，先给我试玩。」

**Bitendo MCP 上传仍在测试。** 上传会生成临时私密试玩草稿。作者在网站认领并确认公开后，才能分享公开链接。目录收录另行审核。本地制作、移植和打包无需 MCP。

## 把猫猫方块做成小红书小工具

![猫猫方块的竖版封面和小红书小工具手机试玩画面](docs/images/launch/xiaohongshu-zh.webp)

从移动网页版开始，沿用方形图标，配上 3:4 竖版封面。让 Codex 打好离线包后，先在手机上试一局，看看手指点按旋转和直落时会不会挡住猫咪。

[小红书小工具发布指南](skills/bitendo-retro-game-creator/references/xiaohongshu.md)介绍了如何安装官方技能、授权账号和上传调试。真机预览确认后再提交审核。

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

工具使用 Python 3.10 及以上版本。生成作品页仅需标准库，校验 ZIP 需要 Pillow，四视图切片和关节模型还需要 NumPy。[多语言交付](skills/bitendo-retro-game-creator/references/localization.md)默认包含新游戏的中英文案、两张独立生成的完整封面、双语预览清单和分语言投稿包。中英文沿用一致的像素颗粒、光影和配色，字标与场景一起绘制。改版保留旧稿，按指定语言独立重绘。

[七款游戏制作手记](docs/games.zh-CN.md)记录了计分、视线引导、平衡、节奏和状态切换的具体做法。案例仅收录压缩后的实机图与制作笔记，游戏工程和可玩文件保留在原项目。

## 来源

整合 Bitendo 的游戏策划与发布流程。分层建模工具和部分参考资料改编自 Daniel White 的 [sprite-stacking](https://github.com/danielwh2/sprite-stacking)，保留其 [MIT 许可](skills/bitendo-retro-game-creator/references/LICENSE-sprite-stacking.txt)。
