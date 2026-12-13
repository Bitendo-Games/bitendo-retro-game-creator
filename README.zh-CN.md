<h1 align="center">Bitendo · Retro Game&nbsp;Creator</h1>

<p align="center">
  <a href="README.md">English</a> &nbsp;·&nbsp; <strong><a href="README.zh-CN.md">简体中文</a></strong>
</p>

<p align="center">
  <strong>每个好点子，插卡就能玩</strong><br>
  Build，Play&amp;Remix
</p>

<p align="center">
  <a href="INSTALL.zh-CN.md">安装到 Codex</a> &nbsp;·&nbsp; <a href="docs/games.zh-CN.md">制作手记</a> &nbsp;·&nbsp; <a href="https://bitendo.online/">去 Bitendo 玩</a>
</p>

**Bitendo 是一台开在网页里的游戏机。Retro Game Creator 是帮你做卡带的 Codex Skill。** 带上一个点子、一款 HTML 游戏，或一组获准改作的像素模型，在 Codex 里做出第一局。用手机试试手感，配好封面和按键说明，发布后把链接发给朋友，点开就能玩。

<p align="center">
  <img src="docs/images/launch/cover-zh.webp" width="672" alt="猫猫方块、Tokyo 2048 和憨豆的小车三张 BitBoy 游戏卡带">
</p>

## 先做一局，试试手感

> 做个单键送货游戏。按住蓄力，松手跳过屋顶。只做第一单，掉下去马上重来。

第一版只需要两栋楼、一个包裹和一次跳跃。跳短了还是跳过头了？如果你总是松手太晚，下一版可以只调整落点提示，保留跳跃距离和计分。关掉声音再试一次，就能判断画面有没有把时机说清楚。

| 你手里有 | 可以接着对 Codex 说 |
| --- | --- |
| 一个还没想透的规则 | 一只猫跨了两行，同时消掉这两行该算几只？先跟我推演两种计分方式。 |
| 一组像素建筑 | 让商店合成高楼，转动棋盘时，滑动方向跟着街道走。 |
| 一个 HTML 游戏 | 保留键盘操作，给 BitBoy 的 A 键加上跳跃。打开帮助再返回，检查角色会不会自己跳。 |

[安装到 Codex](INSTALL.zh-CN.md) · [读七款游戏的制作手记](docs/games.zh-CN.md)

## 把一座模型变成一款游戏

<p align="center">
  <img src="docs/images/launch/tokyo-2048-zh.webp" width="672" alt="Tokyo 2048 的棋盘上，东京铁塔从一排像素商店中升起">
</p>

[Tokyo 2048](docs/games.zh-CN.md#tokyo-2048) 的东京铁塔由 **105 层像素切片**叠成。用同样的方法做出商店、车站和高楼，放进 4 × 4 棋盘。滑动整条街，让相同的建筑合成一座新地标，最后把两座晴空塔合成东京铁塔。

有了棋盘，再给玩家一个值得犹豫的选择。白天合成的成功率是 90%，夜里降到 80%。失败时两栋楼都留下，下次同级合成必成。你会等天亮，还是趁街角还有空位再试一次？

**友情链接** · [Daniel White 的 Sprite Stacking 3D 切片项目](https://github.com/danielwh2/sprite-stacking) 展示了如何把四张像素视图切成图层，叠出能转动的模型。

## 下载 Remix 模型，放进自己的街区

<p align="center">
  <img src="docs/images/launch/tokyo-drive-zh.webp" width="672" alt="东京街区实机画面，哥斯拉转向街角商店并吐出蓝色光束">
</p>

在[《东京街区》](docs/games.zh-CN.md#东京街区)里，哥斯拉转过街角，光束的起点也跟着嘴部移动。换一座城市，哪些东西该跟它一起走？

从允许复用的作品下载 [Remix 包](skills/bitendo-retro-game-creator/references/model-remix.md)，保留署名、动作和吐息特效。先在独立示例里转一圈，检查光束有没有偏离嘴部。接入自己的游戏后，再决定角色往哪走、会撞到什么、建筑怎样反应。

## Codex A2A，一句话上传

<p align="center">
  <img src="docs/images/launch/codex-zh.webp" width="672" alt="向 Codex 提出上传猫猫方块的请求，BitBoy 屏幕显示游戏封面">
</p>

[《猫猫方块》](docs/games.zh-CN.md#猫猫方块)在 9 × 15 的猫窝里为每只猫保留独立身份。同一只猫碰到两条满行，也只收集一次。用内置的 Bitendo Publish 生成本地作品页，在 BitBoy 上旋转、直落，再核对消行后的图鉴和得分。

> 把这个版本的《猫猫方块》上传到 Bitendo，先给我试玩。

**Bitendo MCP 上传仍在测试。** Codex 会先创建临时试玩草稿。作者在网站认领并确认公开后，才会有公开分享链接。目录收录另行审核。本地制作、移植和打包均可独立完成。

## 把猫猫方块带到小红书小工具

<p align="center">
  <img src="docs/images/launch/xiaohongshu-zh.webp" width="672" alt="猫猫方块的竖版封面和小红书小工具手机试玩画面">
</p>

从移动网页版出发，沿用方形猫咪图标，另做一张 3∶4 竖版封面。让 Codex 整理离线包，再拿起手机试一局。拇指按住旋转时还能看见落点吗？切回应用后，刚收集的猫还在吗？

[小红书小工具指南](skills/bitendo-retro-game-creator/references/xiaohongshu.md)涵盖官方工具、账号授权、预检和上传调试。真机预览通过后，由你决定何时送审。

## 做完后，你会拿到什么

- **可玩版本**　游戏入口、源码或重建方法、操作说明和试玩记录。已有项目在副本上改，保留原版作对照。
- **中英文版本**　新作默认准备两套[本地化资料](skills/bitendo-retro-game-creator/references/localization.md)和两张独立构图的封面。分别核对游戏内菜单、教程和结算画面。
- **发布材料**　按需制作本地作品页、BitBoy 按键表和分语言投稿 ZIP。[移植与打包指南](skills/bitendo-retro-game-creator/references/port.md)列出了断网、暂停、失焦和恢复时的检查方法。

## 项目与致谢

本 Skill 整合了 Bitendo 游戏策划和发布工具。部分切片工具与参考资料改编自 Daniel White 的 [sprite-stacking](https://github.com/danielwh2/sprite-stacking)，保留原项目的 [MIT 许可](skills/bitendo-retro-game-creator/references/LICENSE-sprite-stacking.txt)。

<p align="center">
  <a href="INSTALL.zh-CN.md">安装指南</a> &nbsp;·&nbsp; <a href="skills/bitendo-retro-game-creator">Skill 目录</a> &nbsp;·&nbsp; <a href="https://github.com/Bitendo-Games/bitendo-retro-game-creator/issues">反馈问题</a>
</p>
