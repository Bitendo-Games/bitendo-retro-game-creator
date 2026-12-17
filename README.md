<a name="zh-cn"></a>

<p align="center">
  <a href="https://bitendo.online/?lang=zh"><img src="docs/images/bibi/bitendo.png" width="280" alt="Bitendo"></a>
</p>

<h1 align="center">Bitendo · Retro Game&nbsp;Creator</h1>

<p align="center">
  <strong>简体中文</strong> &nbsp;·&nbsp; <a href="#english">English</a>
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

---

<a name="english"></a>

<p align="center">
  <a href="https://bitendo.online/?lang=en"><img src="docs/images/bibi/bitendo.png" width="280" alt="Bitendo"></a>
</p>

<h1 align="center">Bitendo · Retro Game&nbsp;Creator</h1>

<p align="center">
  <a href="#zh-cn">简体中文</a> &nbsp;·&nbsp; <strong>English</strong>
</p>

<p align="center"><strong>Build, Play &amp; Remix</strong></p>

<p align="center">
  <a href="INSTALL.md">Install in Codex</a> &nbsp;·&nbsp; <a href="docs/games.md">Game notes</a> &nbsp;·&nbsp; <a href="https://bitendo.online/?lang=en">Play on Bitendo</a>
</p>

**Retro Game Creator helps you design, build and playtest games.** Start with an idea, an existing game or a pixel model you have permission to remix. [Adapt new and existing games for desktop, mobile Web and BitBoy](skills/bitendo-retro-game-creator/references/adaptation.md). Work locally and prepare covers, a showcase and a Bitendo upload when you want to share.

<h2 align="center">Every great idea is a cartridge away</h2>

<table>
  <tr>
    <td width="25%" align="center" valign="top">
      <a href="https://bitendo.online/play/tokyo-2048?lang=en"><img src="docs/images/bibi/play.webp" alt="Bibi leaps out of a game to catch a star"></a><br>
      <strong>Jump right in</strong>
      <p>Swipe to merge shops. Can you build Tokyo Tower?</p>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="#install-en"><img src="docs/images/bibi/install.webp" alt="Bibi installs a star cartridge on a laptop"></a><br>
      <strong>Install the skill</strong>
      <p>Ask Codex to add the skill and make a retro game with you.</p>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://bitendo.online/?lang=en#publish"><img src="docs/images/bibi/publish.webp" alt="Bibi slips a cartridge into a green mailbox"></a><br>
      <strong>Share a game</strong>
      <p>Test your game, publish it and send a link to a friend.</p>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://bitendo.online/play/18840d6c-fe7a-4b91-ab93-d531224998ac?lang=en"><img src="docs/images/bibi/remix.webp" alt="Bibi assembles a boat from model parts"></a><br>
      <strong>Remix a model</strong>
      <p>Give Godzilla a new city to roam, laser beam and all.</p>
    </td>
  </tr>
  <tr>
    <td align="center"><a href="https://bitendo.online/play/tokyo-2048?lang=en">Play Tokyo 2048&nbsp;↗</a></td>
    <td align="center"><a href="#install-en">Get the prompt&nbsp;↗</a></td>
    <td align="center"><a href="https://bitendo.online/?lang=en#publish">Publish a game&nbsp;↗</a></td>
    <td align="center"><a href="https://bitendo.online/play/18840d6c-fe7a-4b91-ab93-d531224998ac?lang=en">Get the model&nbsp;↗</a></td>
  </tr>
</table>

<a name="install-en"></a>

**Copy this prompt into Codex**

```text
Install the Bitendo skill from this folder. Check for an existing installation first.
https://github.com/Bitendo-Games/bitendo-retro-game-creator/tree/main/skills/bitendo-retro-game-creator
```

<p align="center">
  <img src="docs/images/launch/cover-en.webp" width="672" alt="BitBoy cartridges for Catnap, Tokyo 2048, and Mr. Bean’s Car">
</p>

## Play the first round

> Make a one-button delivery game. Hold to charge, release to jump between rooftops. Give me one delivery and an instant retry if I fall.

The first build needs two rooftops, a parcel and a jump. Did you fall short or sail past the landing? If you keep releasing too late, ask Codex to change only the landing cue. Keep the jump distance and score the same. Play again with the sound off to see if the new cue helps.

| What you have | What to ask Codex |
| --- | --- |
| A rule to work out | One cat spans two rows. If I clear both at once, how many cats should I collect? Walk me through two scoring options. |
| A set of pixel buildings | Merge shops into towers. When I rotate the board, keep my swipes aligned with the streets. |
| An HTML game | Keep keyboard controls and map jump to A on BitBoy. Check that returning from Help never triggers a stray jump. |

[Install in Codex](INSTALL.md) · [Read the seven game design notes](docs/games.md)

## Turn one model into a game

<p align="center">
  <img src="docs/images/launch/tokyo-2048-en.webp" width="672" alt="Tokyo Tower rises above pixel shops on the Tokyo 2048 board">
</p>

In [Tokyo 2048](docs/games.md#tokyo-2048), **105 pixel slices** stack up to form Tokyo Tower. Build a collection of shops, stations and high-rises the same way and place them on a 4 × 4 board. Swipe a street to merge matching buildings. Eventually, two Skytrees become Tokyo Tower.

Now give players a reason to hesitate. The chance of a successful merge drops from 90% by day to 80% at night. A failed attempt leaves both buildings standing and guarantees the next merge at that tier. Do you wait for sunrise or take a chance while the corner is still open?

**Related project** · [Daniel White’s Sprite Stacking](https://github.com/danielwh2/sprite-stacking) shows how to turn four pixel art views into a stack of slices you can rotate in 3D.

## Download a Remix model and give it a new home

<p align="center">
  <img src="docs/images/launch/tokyo-drive-en.webp" width="672" alt="Godzilla turns toward a corner shop and fires a blue beam in Tokyo Drive">
</p>

In [Tokyo Drive](docs/games.md#tokyo-drive), Godzilla turns a corner and the beam stays attached to its mouth. When you move the character to a new city, what should travel with it?

Download a [Remix kit](skills/bitendo-retro-game-creator/references/model-remix.md) that permits reuse. Keep the credits, animations and beam effects. Turn the model in the standalone example to check the beam stays in place. In your game, decide where the character moves, what it hits and how the buildings react.

## Ask Codex to upload a playtest

<p align="center">
  <img src="docs/images/launch/codex-en.webp" width="672" alt="A request to upload Catnap through Codex, with its cover on the BitBoy screen">
</p>

[Catnap](docs/games.md#catnap) tracks each cat on a 9 × 15 board. Even if one cat touches two full rows, you collect it once. Use the built-in Bitendo Publish tools to create a local preview. Rotate a cat on BitBoy, drop it into the gap and check your collection and score.

> Upload this build of Catnap to Bitendo so I can playtest it first.

**Bitendo MCP uploads are now available.** Connect Bitendo MCP and ask Codex to upload a new game or an update. Open the private link to playtest, then sign in to Bitendo and claim the draft. When you confirm publication, a new game gets a public link or an existing link switches to the new version. Catalog listing goes through a separate review.

## Bring Catnap to Xiaohongshu Mini Tools

<p align="center">
  <img src="docs/images/launch/xiaohongshu-en.webp" width="672" alt="Catnap’s portrait cover beside a playable Xiaohongshu Mini Tool on a phone">
</p>

Start with the mobile web game, keep the square cat icon and add a 3∶4 portrait cover. Ask Codex to package the game for offline play, then try it on your phone. Can you see the landing spot under your thumb as you rotate? Is the last cat still in your collection when you return to the app?

The [Xiaohongshu Mini Tools guide](skills/bitendo-retro-game-creator/references/xiaohongshu.md) covers platform tools, account authorization, package checks and test uploads. Once you approve the phone preview, you decide when to submit it for review.

## What you take home

- **A playable build.** Get the game entry point, source or rebuild instructions, controls and playtest notes. For a port, keep the original and compare it with a working copy.
- **English and Chinese editions.** New releases include [localized copy](skills/bitendo-retro-game-creator/references/localization.md) and two independently composed covers by default. Check menus, tutorials and results in each language.
- **Publishing materials.** Request a local showcase, BitBoy controls and a submission ZIP for each language. The [porting and packaging guide](skills/bitendo-retro-game-creator/references/port.md) covers offline play, pause, focus loss and recovery.

## Credits

This skill brings together Bitendo’s game design and publishing tools. Parts of the slicing tools and reference material are adapted from Daniel White’s [sprite-stacking](https://github.com/danielwh2/sprite-stacking) under its [MIT license](skills/bitendo-retro-game-creator/references/LICENSE-sprite-stacking.txt).

<p align="center">
  <a href="INSTALL.md">Installation</a> &nbsp;·&nbsp; <a href="skills/bitendo-retro-game-creator">Skill files</a> &nbsp;·&nbsp; <a href="https://github.com/Bitendo-Games/bitendo-retro-game-creator/issues">Report an issue</a>
</p>

<p align="center"><a href="#english">Back to English ↑</a></p>
