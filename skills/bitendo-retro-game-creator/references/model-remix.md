# Bitendo Model v1

## 先分清作品和展示模板

模型包含几何、材质、分件、关节和能体现身份的动作及其音画反馈。查看器管理相机、输入、灯光、底座、背景和演示触发器。底座和背景分别可关闭，默认给亮暗背景。简介、标签、相册只介绍模型和它的动作，模板选项写进操作说明。前进仅驱动姿态、步相和摆尾。锚点固定，由接入项目控制坐标。暂停、失焦、抬手、触摸取消都应解除持续输入。

逐项检查原作从输入到渲染的完整链路。保留原始几何、动画、着色器、粒子、叠加方式、遮挡和帧时长，完整导出有代表性的伴生效果。模型脱离母场景时，用可替换的事件或接触面触发命中特效，说明哪些环境反应未包含。用同一相机、姿态、相位和触发时间，对比原场景隔离层和独立版的 RGBA 帧。若只有近似重绘，明确标注差异。

## 发布目录

- viewer.html 为自包含查看器模板。在 script 中保留唯一的 /*MODEL*/ 占位符，在 script 外保留唯一的 <!--REMIX--> 占位符。可放置隐藏按钮 id="remix" 用于离线下载。站内使用独立下载按钮，保持 iframe 沙箱。
- remix/model.js 定义一个以项目命名的全局对象。create() 返回独立实例，draw(ctx, pose) 只向传入的画布绘制透明模型层。不得占用全局事件、启动渲染循环或依赖母项目页面。pose 至少说明 x、y 锚点、scale、angle、pitch、time 的单位，按动作补充参数。
- remix/manifest.json 采用下面的格式。按真实模型修改名称、轴向、尺寸和动作。不要代填作者没有声明的许可证。
- remix/example.html 为无网络的小项目，直接相对路径引入 model.js。在完全不同的场景测试所有动作。remix/README.md 写接入代码、依赖、触发和停止条件、原始署名、移植边界。
- 有原始切片时提供 remix/slices.png。横向从底到顶依次排列，必须保留透明度、原始层数和格点。没有切片时去掉 geometry.file 并在文档说明数据位置。

```json
{
  "protocol":"bitendo.model/1","id":"rooftop-cat","title":"屋顶猫",
  "author":"示例作者","source":"屋顶散步","entry":"model.js",
  "global":"RooftopCat","renderer":"webgl1-to-canvas2d",
  "geometry":{"file":"slices.png","size":[45,94,69],"layout":"horizontal-bottom-first",
              "pivot":[22.5,47,0],"forward":"+Y","up":"+Z","unit":0.72},
  "motions":["idle","walk","stretch"],"rootMotion":false
}
```

## 打包、验证和提交

1. 运行 `python3 scripts/model_remix.py pack <发布目录>`。它从 viewer.html 重建 index.html 和 <id>-remix.zip。HTML 内的 bitendo-remix JSON 数据块是固定文件名到 Base64 字节的映射。不要传入账户信息或草稿凭证。
2. 在 page.json 中将 remixPackage 设为生成的 ZIP 文件名。仅在作者允许公开嵌入资料时设置 embedShowcase 为 true。根据作品提供实机截图、图标、封面、署名和控制表。运行 `python3 scripts/build_page.py <发布目录>`。该步骤应在每次 pack 之后重新执行。
3. 运行 `python3 scripts/model_remix.py extract <下载的HTML或Remix ZIP> <新的空目录路径>`。目标路径必须尚不存在。核对文件哈希、原始署名和渲染要求，审阅脚本后再用离线隔离环境打开 example.html。切勿在站点主页面执行未受信任的投稿脚本。
4. 仅在作者请求上传时按[草稿流程](port.md)核对目标和授权。支持动态模型的 MCP create_draft 使用 category=models，file 为 index.html，cover 为 PNG。创建和更新都只生成私密草稿。Issue 导入器用 other + index.html 传输。普通 PNG 模型仍使用 models 和实际层数。提交 ZIP 与 Remix ZIP 用不同名称，前者只装 manifest.json、index.html 和可选 cover.png。
5. 获授权且作品已公开后，以未登录访客检查模型页的下载和 Remix 两个入口。抽取实际下载的 ZIP 进入第二个项目，验证位移由宿主决定，模型无底座和背景。更新后检查公开版本号与官网收录记录一致。
