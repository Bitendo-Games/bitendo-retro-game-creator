# Localized game releases · 多语言交付

For a finished new game entering release preparation, prepare zh-CN and en together by default without asking the creator to opt in. Follow the user's chosen languages. Deliver the text, cover previews and runnable files, with the tested languages listed separately.

## Write for each audience

1. 从实际可玩的版本提取目标、第一步操作、成功或失败的反馈与重试方式。核对名称、人物、数字、分区、作者和授权。保留原作字标的拼写。对每种语言分别写一句短推荐、64 字以内的标题、300 字以内的介绍、标签、网页操作和相册文字。仅在适配 BitBoy 时写掌机说明。英语用自然动词和短句。统一货币、单位、复数与标点。
2. 为每个语言版本准备独立游戏入口，或在支持国际化的原作里设置启动语言。逐项处理菜单、画布文字、动态数值、图鉴、教程、暂停、音量、结算、失败、重试和读屏标签。沿用原存档键和计分规则。禁止改写程序标识符与玩家输入。使用游戏内字典和参数化整句。仅有介绍的译稿时标明游戏界面仍为原语言。
3. 每个版本从对应语言的实机截取图文。保留作者名和键码。掌机控制字段的键名仍按 BitBoy 协议使用方向键、A、B 等，翻译说明值。

## Two original illustrations · 两张独立封面

1. 先写两套文案。从实机取一帧做视觉参考，锁定主角、动作、画风和色板。按每种语言的题名长度分别安排主体与留白。默认两次独立生图，标题在生成画面时完成。保存原稿，分别导出 cover-zh.png 和 cover-en.png。改版时保留原始文件和未指定的语言版本。只重绘中文时，先读英文定稿的提示词和画面，沿用像素颗粒、场景、动作、光源与色板，按汉字重新构图。
2. 画面四边铺满，目标 742 × 352 或 1484 × 704，主体和标题远离裁切边。标题与天际线、光线或道具呼应。禁止把翻译贴在成图上，禁止用矩形、牌匾、横幅或不透明底挡住原字或主角。出现拼写错误、重影或遮挡时重新生成该语言的图。没有生图工具时交付提示词并注明缺失，不能把占位图当成成品。
3. 对照两张原图、卡带缩略图与详情页，逐字核对专名、题名、标点和画面内容。脚本检查重复图像，无法代替视觉检查。每张静态 PNG 及其 RGBA 重编码结果均须在 1 MiB 内。

### 中文生图提示词

将下面的共用要求与游戏专属段落合在一起。把方括号替换为实机中能看到的主体与玩法。英文已有定稿时，优先从英文提示词提取专属段落里的场景信息。

> 全新绘制一张中文版复古游戏封面插画。电影感超宽横幅，宽高比 2.11:1，目标 1484 × 704，直角满版，背景延展到四边。精心雕琢的 16 位主机像素画，清晰可见的方形像素簇、阶梯轮廓、鲜明剪影、克制的高光和局部跳色。近景有手感，中景动作一眼看懂，远景有大气透视和细节。避免矢量图感、平滑喷绘和模糊。像设计经典街机卡带那样同时设计游戏字标和画面，标题直接生长在场景的留白中，只有字形自身的描边、像素阴影和微小装饰，字缝仍可见背景。简体中文笔画严谨，保留字腔，缩小到 160 像素宽依然清楚。文字与主体错开，在中央 86% 宽、72% 高的安全区内。禁止横幅、底板、贴纸、招牌、徽章、色块、边框、文字框、遮挡主体、画面上下黑边、UI、水印、额外文字。只画一张完整横向插画。

> 唯一标题“[准确的简体中文题名]”。[字形风格、配色、行数和在留白中的位置]。[主角外观、代表动作和与道具的关系]。[视角、场景地标、光源、近中远景的色彩层次和氛围]。

两到四个汉字优先尝试横排，长标题按语义分行。品牌名、数字和大小写保持作者的拼写。为每个游戏选择能呼应玩法的字形，例如用猫尾收笔或让邮封沿字标飞出去。逐字核对形近字、重复字和专名，例如“八候渡”的“候”、“猫猫方块”的两个“猫”、Tokyo 2048 中的 k 要排在 y 前面。检查官网卡带、掌机屏幕和详情页三种尺寸。

### 配套示例 · Rooftop Post

- 中文版专属段落。唯一标题“屋顶邮差”，左侧云隙里是暖黄像素字和靛蓝短投影，最后一笔带出白信封的飞行轨迹。右侧戴橘帽的邮差跨过天窗，蓝紫色瓦片映着金色窗光。薄暮的城市天际线逐层退入远方，细小的像素星光照亮屋檐。
- English edition. Create a full-bleed 2.11:1 retro arcade illustration in detailed 16-bit pixel art. Use crisp pixel clusters, stepped silhouettes and selective highlights. The same orange-capped courier leaps over a skylight on the left, trailing a cream envelope. Golden windows glint on indigo roof tiles at dusk. Fit the exact words “Rooftop Post” in the open sky on the right in two lines of warm yellow pixel lettering with short indigo shadows. Keep the figure and lettering inside the central safe area and legible at cartridge size. No signage, title plates, borders, badges or other text.

## Build and verify

在素材目录准备 icon.png、各语言入口与封面、locales.json。路径均相对该目录。各语言独立填写，避免错误继承另一语言的文案。示例中的游戏按空格跳跃。

```json
{
  "zh-CN":{"entry":"game-zh.html","cover":"cover-zh.png","title":"屋顶邮差","teaser":"今晚最后一封信，就在屋顶。","tags":["跳跃","像素"],"description":"跳过天窗，把信送到屋顶。","action":"开始游玩","controls":{"空格":"跳跃"},"bitboy":{"controls":{"A":"跳跃"},"keys":{"a":"Space"}}},
  "en":{"entry":"game-en.html","cover":"cover-en.png","title":"Rooftop Post","teaser":"One last letter above the city.","tags":["Jumping","Pixel art"],"description":"Jump over skylights to deliver the mail.","action":"Play","controls":{"Space":"Jump"},"bitboy":{"controls":{"A":"Jump"},"keys":{"a":"Space"}}}
}
```

Run `python3 scripts/localize.py SOURCE NEW_OUTPUT` with Pillow installed. Review copy and cover thumbnails together in RELEASE.md. The script expects both zh-CN and en by default. Use --languages ja en or --languages en for a different requested set. Each language gets a standalone index.html, cover.png, linked showcase and creator pages, a manifest and a validated ZIP. Optional fields include tags, author, authorAvatar, screenshots, icon, embedShowcase and bitboy.js / bitboy.css. Use PNG screenshots. The generated page interface defaults to Chinese for zh and English for others. For another language, supply a ui object mapping the Chinese keys in scripts/localize.py to localized labels. It does not translate gameplay code.

在断网环境逐一切换作品页和作者页，查看窄屏、完整首局与下载包。适配了 BitBoy 的版本还要检查掌机帮助。确认中文和英文相册、控制键、封面、标题相互对应。ZIP 为本地可下载交付物，禁止给仅限在线体验的版本启用公开下载。

通过 Bitendo MCP 上传时，每份草稿只提交一个语言版本的作品文件和对应封面。先确认作者授权上传的语言版本。多份草稿不会自动合并成同一作品的多语言版本。

For an interactive component, set `category` to `other`. For a [Remix model](model-remix.md), build the standalone viewer first and specify `remixPackage` in each edition. Each output keeps the Remix ZIP beside the submission ZIP and defaults to the HTML category `other`. Static PNG models use `pack.py` directly.
