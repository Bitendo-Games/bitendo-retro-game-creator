# Localized game releases · 多语言交付

For every new game, prepare zh-CN and en together by default without asking the creator to opt in. Follow the user's chosen languages. Deliver the text, cover previews and runnable files, with the tested languages listed separately.

## Write for each audience

1. 从实际可玩的版本提取目标、第一步操作、成功或失败的反馈与重试方式。核对名称、人物、数字、分区、作者和授权。保留原作字标的拼写。对每种语言分别写一句短推荐、64 字以内的标题、300 字以内的介绍、标签、网页操作、掌机说明和相册文字。英语用自然动词和短句。统一货币、单位、复数与标点。
2. 为每个语言版本准备独立游戏入口，或在支持国际化的原作里设置启动语言。逐项处理菜单、画布文字、动态数值、图鉴、教程、暂停、音量、结算、失败、重试和读屏标签。沿用原存档键和计分规则。禁止改写程序标识符与玩家输入。使用游戏内字典和参数化整句。仅有介绍的译稿时标明游戏界面仍为原语言。
3. 每个版本从对应语言的实机截取图文。保留作者名和键码。掌机控制字段的键名仍按 BitBoy 协议使用方向键、A、B 等，翻译说明值。

## Two original illustrations · 两张独立封面

1. 先写两套文案。从实机取一帧做视觉参考，锁定主角、动作、画风和色板。按每种语言的题名长度分别安排主体与留白。默认两次独立生图，标题在生成画面时完成。保存原稿，分别导出 cover-zh.png 和 cover-en.png。中文已有默认封面的作品直接复用原文件，英文独立生成。
2. 画面四边铺满，目标 742 × 352 或 1484 × 704，主体和标题远离裁切边。标题与天际线、光线或道具呼应。禁止把翻译贴在成图上，禁止用矩形、牌匾、横幅或不透明底挡住原字或主角。出现拼写错误、重影或遮挡时重新生成该语言的图。没有生图工具时交付提示词并注明缺失，不能把占位图当成成品。
3. 对照两张原图、卡带缩略图与详情页，逐字核对专名、题名、标点和画面内容。脚本检查重复图像，无法代替视觉检查。每张静态 PNG 及其 RGBA 重编码结果均须在 1 MiB 内。

Example prompts for two separate image generations

- 中文版「屋顶邮差」。横幅像素插画，薄暮蓝紫色屋脊，戴橘帽的邮差从右侧跃过天窗，左侧云隙里自然形成清晰的暖黄像素字「屋顶邮差」。只有这四个字，直角满版，无文字底框。
- English edition “Rooftop Post”. Wide pixel art at blue hour. The same orange-capped courier leaps from a chimney on the left, trailing a cream envelope. Fit the exact words “Rooftop Post” into the open sky on the right in two lines of warm yellow pixel lettering. Full bleed, no panel or other text.

## Build and verify

在素材目录准备 icon.png、各语言入口与封面、locales.json。路径均相对该目录。各语言独立填写，避免错误继承另一语言的文案。示例中的游戏按空格跳跃。

```json
{
  "zh-CN":{"entry":"game-zh.html","cover":"cover-zh.png","title":"屋顶邮差","teaser":"今晚最后一封信，就在屋顶。","tags":["跳跃","像素"],"description":"跳过天窗，把信送到屋顶。","action":"开始游玩","controls":{"空格":"跳跃"},"bitboy":{"controls":{"A":"跳跃"},"keys":{"a":"Space"}}},
  "en":{"entry":"game-en.html","cover":"cover-en.png","title":"Rooftop Post","teaser":"One last letter above the city.","tags":["Jumping","Pixel art"],"description":"Jump over skylights to deliver the mail.","action":"Play","controls":{"Space":"Jump"},"bitboy":{"controls":{"A":"Jump"},"keys":{"a":"Space"}}}
}
```

Run `python3 scripts/localize.py SOURCE NEW_OUTPUT` with Pillow installed. Review copy and cover thumbnails together in RELEASE.md. The script expects both zh-CN and en by default. Use --languages ja en or --languages en for a different requested set. Each language gets a standalone index.html, cover.png, linked showcase and creator pages, a manifest and a validated ZIP. Optional fields include tags, author, authorAvatar, screenshots, icon, embedShowcase and bitboy.js / bitboy.css. Use PNG screenshots. The generated page interface defaults to Chinese for zh and English for others. For another language, supply a ui object mapping the Chinese keys in scripts/localize.py to localized labels. It does not translate gameplay code.

在断网环境逐一切换作品页和作者页，查看窄屏、BitBoy 帮助、完整首局与下载包。确认中文和英文相册、控制键、封面、标题相互对应。ZIP 为本地可下载交付物，禁止给仅限在线体验的版本启用公开下载。MCP 上传仍在测试。一次草稿仅接收一个语言版本的作品文件与封面，未经明确许可不上传，不把多份草稿视作同一作品的多语言发布。

For an interactive component, set `category` to `other`. For a [Remix model](model-remix.md), build the standalone viewer first and specify `remixPackage` in each edition. Each output keeps the Remix ZIP beside the submission ZIP and defaults to the HTML category `other`. Static PNG models use `pack.py` directly.
