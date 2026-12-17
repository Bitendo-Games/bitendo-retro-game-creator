<a name="zh-cn"></a>

<p align="center">
  <a href="https://bitendo.online/?lang=zh"><img src="docs/images/bibi/bitendo.png" width="280" alt="Bitendo"></a>
</p>

<h1 align="center">Bitendo · Retro Game&nbsp;Creator</h1>

<p align="center">
  <strong>简体中文</strong> &nbsp;·&nbsp; <a href="README.md#english">English</a>
</p>

<p align="center"><strong>Build, Play &amp; Remix</strong></p>

<p align="center">
  <a href="INSTALL.zh-CN.md">安装到 Codex</a> &nbsp;·&nbsp; <a href="docs/games.zh-CN.md">制作手记</a> &nbsp;·&nbsp; <a href="https://bitendo.online/?lang=zh">去 Bitendo 玩</a>
</p>

**Retro Game Creator 是通用游戏创作助手。** 从点子开始设计和试玩，也可以带上现有游戏或获准改作的像素模型。新作和已有游戏都能[同时适配电脑、手机和 BitBoy 掌机](skills/bitendo-retro-game-creator/references/adaptation.md)。可以全程在本地完成，想分享时再准备封面、作品页和 Bitendo 投稿包。

<h2 align="center">每一个脑洞，插卡就能玩</h2>

<table>
  <tr>
    <td width="25%" align="center" valign="top">
      <a href="https://bitendo.online/play/tokyo-2048?lang=zh"><img src="docs/images/bibi/play.webp" alt="Bibi 从游戏画面里跳出来摘星星"></a><br>
      <strong>打开就玩</strong>
      <p>滑动街区，合并小店。你能拼出东京铁塔吗？</p>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="#install-zh"><img src="docs/images/bibi/install.webp" alt="Bibi 在电脑前安装星星卡带"></a><br>
      <strong>一句话安装 Skill</strong>
      <p>把指令发给 Codex，一起做款复古小游戏。</p>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://bitendo.online/?lang=zh#publish"><img src="docs/images/bibi/publish.webp" alt="Bibi 把卡带投进绿色邮筒"></a><br>
      <strong>做成卡带，发给朋友</strong>
      <p>把游戏装进卡带，发布后把链接发给朋友。</p>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://bitendo.online/play/18840d6c-fe7a-4b91-ab93-d531224998ac?lang=zh"><img src="docs/images/bibi/remix.webp" alt="Bibi 用模型零件组装小船"></a><br>
      <strong>拿去做点新的</strong>
      <p>让哥斯拉走进你的游戏，迈步、喷射激光。</p>
    </td>
  </tr>
  <tr>
    <td align="center"><a href="https://bitendo.online/play/tokyo-2048?lang=zh">试玩 Tokyo 2048&nbsp;↗</a></td>
    <td align="center"><a href="#install-zh">查看安装指令&nbsp;↗</a></td>
    <td align="center"><a href="https://bitendo.online/?lang=zh#publish">发布我的作品&nbsp;↗</a></td>
    <td align="center"><a href="https://bitendo.online/play/18840d6c-fe7a-4b91-ab93-d531224998ac?lang=zh">下载哥斯拉模型&nbsp;↗</a></td>
  </tr>
</table>

<a name="install-zh"></a>

**复制这条指令，发给 Codex**

```text
请从以下 GitHub 目录安装 bitendo-retro-game-creator，若已安装请告诉我。
https://github.com/Bitendo-Games/bitendo-retro-game-creator/tree/main/skills/bitendo-retro-game-creator
```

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

**Bitendo MCP 上传已可用。** 连接 Bitendo MCP 后，你可以让 Codex 上传新作或为已有作品提交新版。打开返回的私密链接试玩，登录 Bitendo 认领草稿。确认发布后，新作才会获得公开链接，已有作品的原链接才会切换到新版。目录收录另行审核。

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

<p align="center"><a href="#zh-cn">回到中文开头 ↑</a></p>
