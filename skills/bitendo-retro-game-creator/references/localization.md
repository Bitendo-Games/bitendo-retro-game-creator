# Localized game releases · 多语言交付

Ask which markets matter only if the request leaves that decision open. For a bilingual Bitendo release use zh-CN and en by default. Follow the user's chosen languages. Deliver the text, cover previews and runnable files, with the tested languages listed separately.

## Write for each audience

1. 从实际可玩的版本提取目标、第一步操作、成功或失败的反馈与重试方式。核对名称、人物、数字、分区、作者和授权。保留原作字标的拼写。对每种语言分别写一句短推荐、64 字以内的标题、300 字以内的介绍、标签、网页操作、掌机说明和相册文字。英语用自然动词和短句。统一货币、单位、复数与标点。
2. 为每个语言版本准备独立游戏入口，或在支持国际化的原作里设置启动语言。逐项处理菜单、画布文字、动态数值、图鉴、教程、暂停、音量、结算、失败、重试和读屏标签。沿用原存档键和计分规则。禁止改写程序标识符与玩家输入。使用游戏内字典和参数化整句。仅有介绍的译稿时标明游戏界面仍为原语言。
3. 每个版本从对应语言的实机截取图文。保留作者名和键码。掌机控制字段的键名仍按 BitBoy 协议使用方向键、A、B 等，翻译说明值。

## Cover artwork and typesetting

使用自有或已授权的无字底图，保持主角、视角、光源、轮廓和色板一致。可先用图像工具生成 371:176 无字像素画，给标题留出天空或街景空位。另做每种语言的标题层，字标可保留原文并加本地化副标题。已有印字时优先找无字原图，避免双标题。保留原稿。检查长词、中文缺字、重音符号、缩略图和边缘安全区。

Use the included offline renderer with Python Playwright and Chromium. Pass --channel chrome for an installed Chrome. The box is x, y, width, height in percent. It accepts up to three lines separated by |. Use --size 742 for smaller files. It refuses to overwrite a cover.

```sh
python3 scripts/cover.py art.png cover-zh.png '屋顶邮差' --lang zh-CN --box 5 24 42 40
python3 scripts/cover.py art.png cover-en.png 'ROOFTOP|POST' --lang en --box 5 20 42 52
```

## Build and verify

在素材目录准备 icon.png、各语言入口与封面、locales.json。路径均相对该目录。各语言独立填写，避免错误继承另一语言的文案。示例中的游戏按空格跳跃。

```json
{
  "zh-CN":{"entry":"game-zh.html","cover":"cover-zh.png","title":"屋顶邮差","description":"跳过天窗，把信送到屋顶。","action":"开始游玩","controls":{"空格":"跳跃"},"bitboy":{"controls":{"A":"跳跃"},"keys":{"a":"Space"}}},
  "en":{"entry":"game-en.html","cover":"cover-en.png","title":"Rooftop Post","description":"Jump over skylights to deliver the mail.","action":"Play","controls":{"Space":"Jump"},"bitboy":{"controls":{"A":"Jump"},"keys":{"a":"Space"}}}
}
```

Run `python3 scripts/localize.py SOURCE NEW_OUTPUT` with Pillow installed. Each language gets a standalone index.html, cover.png, linked showcase and creator pages, a manifest and a validated ZIP. Optional fields include tags, author, authorAvatar, screenshots, icon, embedShowcase and bitboy.js / bitboy.css. Use PNG screenshots. The generated page interface defaults to Chinese for zh and English for others. For another language, supply a ui object mapping the Chinese keys in scripts/localize.py to localized labels. It does not translate gameplay code.

在断网环境逐一切换作品页和作者页，查看窄屏、BitBoy 帮助、完整首局与下载包。确认中文和英文相册、控制键、封面、标题相互对应。ZIP 为本地可下载交付物，禁止给仅限在线体验的版本启用公开下载。MCP 上传仍在测试。一次草稿仅接收一个语言版本的作品文件与封面，未经明确许可不上传，不把多份草稿视作同一作品的多语言发布。
