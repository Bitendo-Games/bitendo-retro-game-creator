# 移植、打包与上传

## 打包与上传前

对可操作的 HTML，按[主流程](../SKILL.md)和[多设备适配](adaptation.md)核对桌面 Web、移动 Web、BitBoy 的覆盖情况。直接收到成品也要检查。对尚未讨论的缺口，在打包或上传前主动给出兼顾三端的具体建议，尊重已明确的范围。

对有存档的作品验证[整组存档](save-group.md)的标记、完整槽位、登记状态和恢复结果。检查实际交付的文件。官网看 `bitendo-upload.html`，MCP 看待发送的 `index.html`，ZIP 看解包后的入口。逐语言核对[按键和暂停](bitboy.md)，报告当前版本的结果。若只拿到已上传版本，按能核实的内容说明现状，补适配在本地副本进行。更新或重传需另有相应授权。

## 移植验收

1. 在副本里记录入口、资源、引擎、存档键和一局基准操作。分别列出网页和目标平台的动作、按下、持续、松开、取消。记录同一段输入前后的分数、位置或解锁状态。保留能回到上一版的副本。
2. 自包含 HTML 内联 CSS、脚本、图片、字体和音频。移除对 CDN、远程字体、兄弟文件及跨域接口的运行依赖。不能离线复现的联网功能和原生插件列为差异，先验证可替代的范围。仅有可执行文件时不要声称完成源码移植。
3. 保持模拟与绘制分离。固定步长游戏沿用原节拍，把触点按实际画面矩形换回逻辑坐标。横竖屏切换保留进度。首次输入后开启声音，存储不可用时退回内存。处理失焦、取消、同键重复和多指松开。
4. 保留原有键鼠和触控，按目标补齐缺失的输入。适配掌机时按 [BitBoy](bitboy.md) 接入 4∶3 屏幕。方向键以外的动作逐个绑定。桥接脚本会向 window 派发键盘事件，依赖 document、实体按键可信标记或专属手势的游戏要用 bitboy:key 直接调用动作。游戏自己处理 bitboy:state 中的暂停与恢复。
5. 在断网的浏览器与限制为 allow-scripts 的 iframe 分别跑入口。对比基准局的开局、一次成功、失败与重试。检查帮助、后台恢复时按键已释放，介绍页返回后进度仍在。记录具体视口、输入和未测平台。只有实测通过的版本才标成已移植。

## 官网单文件上传

官网上传使用 `bitendo-upload.html`。从含 `index.html`、`manifest.json`、`cover.png` 的发布副本执行 `python3 scripts/pack.py "$RELEASE" "$RELEASE/bitendo-upload.html"`。也可用 localize.py 直接生成各语言的上传文件。保留原入口与 ZIP。文件中唯一的 `bitendo-showcase` JSON 含 version 1、title、description、category（games 或 other）、layers 1 和 PNG data URL 格式的 cover。总大小不超过 8 MiB，静态封面不超过 1 MiB，宽高均不超过 2048 像素。该文件本身可离线打开。先检查自动读取的名称、介绍和封面，再生成私密草稿并登录认领。PNG 切片条可走 MCP。

## 本地构建

新游戏先按[多语言交付](localization.md)准备中英文案和独立封面，用 scripts/localize.py 一次构建两个版本。以下命令用于单个版本或指定单语交付。

命令在技能目录执行，传入独立的发布副本目录。脚本会更新副本里的 index.html。作品页需 index.html、icon.png、cover.png 和 page.json。最小 page.json 示例如下，适用于空格触发单次跳跃的游戏。

```json
{
  "title": "屋顶跳跃",
  "description": "看准屋顶间距，起跳越过天窗。",
  "action": "开始游玩",
  "controls": {"Space": "跳跃"},
  "bitboy": {"controls": {"A": "跳跃"}, "keys": {"a": "Space"}}
}
```

只交付网页可将 bitboy 设为 false。作品页含下载入口，仅供本地预览，不能落实访问控制。若要将下载指向 ZIP，先省略 package，生成适配后的入口并打包，再把生成的 ZIP 文件名填入 package 重建页面，核对入口字节一致。

ZIP 作品包需要单独的 manifest.json，例如

```json
{"title":"屋顶跳跃","description":"看准屋顶间距，起跳越过天窗。","category":"games","layers":1}
```

```sh
python3 scripts/build_page.py "$RELEASE"
python3 scripts/pack.py "$RELEASE" "$RELEASE/bitendo-work.zip"
```

将 RELEASE 设为发布副本目录。页面构建仅需 Python 标准库。打包另需 Pillow。纯模型可跳过第一步，准备横排 slices.png、manifest.json 和可选 cover.png。分区与限制见 [作品资料](showcase.md)。pack.py 仅读取约定文件，回读校验 ZIP，拒绝覆盖已有输出。它无法证明游戏可离线运行，仍须解包实测。

GitHub Issues 仅用于反馈技能问题，请勿附上作品包或私密试玩链接。作者可在 [Bitendo 官网](https://bitendo.online/)上传上述完整 HTML，生成私密试玩链接后再决定是否发布。

## Bitendo MCP 上传

- 本地制作、移植和打包均无需 MCP。仅说「上传」且上下文未指定目的地时，先确认目标平台。只有用户明确要求上传到 Bitendo 并允许发送本次文件时，才检查已连接的 Bitendo 服务、目标站点与工具签名。未连接、配置不明或服务无法满足权限要求时交付本地文件，说明限制。
- `create_draft` 接收 `file`（本机作品文件路径）、`title`、`description`、`category`、`layers` 和可选的 `cover`（本机 PNG 路径）。发送 index.html 或 slices.png，封面单列。不要发送 ZIP、工程目录或预览页。先核实 HTML 内是否包含可公开的作者资料。
- 更新已有作品时，核对作者、公开 UUID 和当前版本，保持原名称和分区，用 `updateId` 传入原 UUID。作者确认发布前，原分享链接仍指向旧版。新作品或单独拆出的部件省略该字段。遇到不支持更新的工具，保留本地成果并告知限制，避免创建重复作品。
- [动态模型](model-remix.md)含 bitendo.model/1 数据块。确认当前 MCP 支持后可用 models 传入单文件 HTML，本地 ZIP 则用 other。静态横排切片使用 models 与实际层数。
- 上传成功后，只把私密试玩链接交给作者。链接含认领凭证，避免写入日志、提交、截图或公共文档。请作者登录认领，再到「我的作品」中确认发布。超时且结果不明时先核实已有草稿，避免重复提交。
- 认领、确认公开和目录审核分别在网站完成。报告已确认的阶段，不承诺自动更新、公开链接或上架。不能以公开投稿代替私密草稿。
