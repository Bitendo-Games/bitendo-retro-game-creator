# Bitendo 整组存档

## 何时接入

接手游戏时先查存档菜单、自动保存点、内存状态、localStorage、IndexedDB 和原有导入导出。识别一个键里的多槽、分散在多个键的存档、共享解锁与设置。新作确定需要持久进度时一并设计。用户要求适配 Bitendo 的有档游戏时主动接入，打包、上传或更新前复核实际文件。只要评审时指出缺口，已上传作品在副本补做。单纯本地试玩或只要其他平台时保留原存档。

给用户解释实际效果，例如「这款游戏有三个存档位。Bitendo 会把三个位置和共享图鉴一起保存。同一账号换设备后，仍在游戏里选原来的档。」

## 一次保存的边界

同一账号、同一作品使用一个平台自动档。自动保存和平台手动保存都采集同一时刻的完整状态。当前版本只保留最近成功同步的一组，不承诺可回溯的历史时间线。时间由平台记录，各槽原有名称、编号、独立保存时间和进度保留在槽中。

- 按原顺序保留所有位置。空槽或已删槽显式填 `null`，不能过滤、压缩、只送当前槽或把旧槽合并回来。单档按一个位置处理。共享解锁、偏好、当前选择等按实际需要放在 `shared`。以游戏内已提交的存档为准，平台手动保存不应代玩家覆盖某个槽。
- 在创建、存入、复制、删除或自动检查点完成后采集一次。把多个键的变更合成一次逻辑提交。异步存储先在同一事务读完，维护一份可同步读取的已提交状态。恢复时先校验全部内容，再整体替换并刷新原选档界面，最后开放输入和自动保存。读取失败、缺槽、格式过新时保护旧档，不写默认值。
- 仅取这款游戏可恢复的字段。排除账号、会话、密钥、分析数据、资源缓存、其他作品和作者试玩记录。禁止打包个人进度或遍历上传整个浏览器存储。整组 JSON 上限 256 KiB，超限保留旧档，精简可重建数据，不能静默丢槽。

## 接入步骤

1. 在副本的游戏初始化前保留唯一的 `<!-- bitendo:save-group-v1 -->`，随后用内联 script 放入 [save-group.js](../assets/save-group.js)。保留注释到最终上传 HTML。桥接由 Bitendo 在已登记的播放副本中注入，不依赖 BitBoy。独立 HTML 使用本地存储。初始化示例中的键和数据校验必须换成原作实际格式。

```js
let state
const saves = await openBitendoSlots({
  slotCount: 3,
  localKey: 'dungeon.group.v1',
  validateGroup: p => p.slots.every(s => s === null || Number.isSafeInteger(s.level)) &&
    Number.isSafeInteger(p.shared.stars),
  readLegacy() {
    const slots = ['dungeon.1', 'dungeon.2', 'dungeon.3'].map(key =>
      JSON.parse(localStorage.getItem(key) ?? 'null'))
    const shared = JSON.parse(localStorage.getItem('dungeon.shared') ?? '{"stars":0}')
    return {slots, shared}
  },
  restore(group) {
    state = group ?? {slots: [null, null, null], shared: {stars: 0}}
  },
  capture: () => ({slots: state.slots, shared: state.shared})
})
// 在一次有效操作完成后调用 saves.save()，禁止启动时立即回写。
```

2. 在异步启动函数内等待初始化。按原作替换示例中的 `state`、读取与校验函数，保持槽位 ID 稳定。将原保存路径接到 `saves.save()`，并让原读档菜单读取恢复的状态。不要让旧定时器继续写另一份数据。呈现失败和重试。区分 `temporary`（仅本局）、`local`（本机）、`platform`（已接入宿主）。平台模式以宿主「已同步」为准。
3. 旧站的浏览器缓存无法从 Bitendo 跨域读取。仅在原来源、同一浏览器、玩家主动操作时提供迁移。在原作可访问旧档的副本上，调用 `await saves.exportFile(正式作品ID)` 生成 Blob 供下载，再由玩家登录 Bitendo 从「我的存档」导入，确认整组替换。保留原档。没有原来源权限时请求游戏导出的存档文件，不假称已迁移。
4. 当前平台仅为已登记的公开游戏版本开放通道。平台维护者在共享的 `site/save-format.js` 的 `games` 表登记正式作品 ID、原始发布字节 SHA-256、标题 `title` 和 `en`、动态作品的 `revision`、`slotCount` 与逐游戏的纯函数 `validateGroup`。校验全部槽和共享字段的类型、范围与允许的键。宿主和 Worker 使用同一登记。更新版本复核摘要与旧档兼容性。不能用别的作品 ID 或自行绕过登记。只持有游戏项目时交付接入后的副本、字段说明和校验样例，明确标注待平台登记。私密草稿和预览无法证明云端已开通。

## 验收

用隔离测试数据。A 端写入第 1、3 槽和共享进度，留空第 2 槽。确认已同步后用相同账号在全新浏览器 B 打开同一作品，逐槽载入。B 删除 1、写入 2，平台手动保存，A 重开核对删除、共享数据和未变的 3。验证 Web 与 BitBoy 切换、另一账号隔离、游客仅本机、损坏或超限拒绝。两端离线分叉时整组选一份，不按设备时间自动拼接。分别报告本机、平台登记和跨端实测结果，注明未测范围。
