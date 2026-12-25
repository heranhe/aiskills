# 444 Labs / Motion Studio（Claude Opus 5.6）

- 来源：Ran 2026-12-25 直接粘贴的 SKILL.md 全文，无原始链接
- 全文：[original.md](original.md)
- 可复用 Skill：`skills/444-motion-studio/SKILL.md`（与原文一致，单文件，无脚本和参考文件）

## 这是什么

一份压缩到 80 行以内的导演型规则 skill：拿一个明确简报，交付第一帧就能停住信息流、每帧可复现、每个缺陷可测量的 3D 短片/动态图形/交互世界。和仓库里已有两件同类收藏的区别：

- seeco 的 `skills/motion-studio/` 是带脚本和参考文件的成品包，偏执行流程；
- woodxbt《Opus 5.6 动态设计工作室完整指南》是方法论长文；
- 这一份是精简规则集，强在**选引擎、控成本、量化 QA**，适合当项目 CLAUDE.md 的上层规则，或和 seeco 包叠加用。

## 核心内容

1. **Effort 与成本**：默认 medium，只有 director/reviewer 上 high，ffmpeg/采集/音频胶水用 low；别盲开 max（原文引 Artificial Analysis：max 约 $11.37/任务 vs low $1.42，只多 6 分）。视觉保守时只在 lookdev/灯光/shader/终稿抛光环节加一句 `Make visuals look better.`，布局和时序草稿禁用。开工前先声明实时 60fps 还是离线渲染。检查只查改动、导出前全量查一次；`ref/` 里的 logo、品牌色、真实文案、参考图是硬事实，不许编替代品。
2. **五引擎路由**（写第一行代码前选定）：机械 hero 道具走 Claude 3D Builds 导出 STEP/STL；交互浏览器世界/shader/粒子走 Three.js r187 WebGPU；写实特写/光泽材质/吉祥物走 Blender 5.2 LTS + MCP；发布片/UI 演示/动态排版走 HyperFrames/Remotion；大开放世界/人群/写实人物走 Unreal 5.9 MCP。每条路线附了版本专属 API 注意事项。
3. **单时钟确定性**：纯 `renderAt(t)`，禁用 Date.now/setTimeout/CSS transition/无种子随机；同帧重渲染像素差必须为 0；一个 timing.json 同时驱动画面节拍、相机、UI 状态和音频 cue；第一帧必须亮、构图完整、已经在动、320px 宽静音可读，永不黑场开场。
4. **看图与盲评 A/B**：每个节拍出 clay+线框静帧（hero 占画宽 ≥25%）；3 种灯光并排选图地分离最好的；6 帧接触表覆盖节拍与转场；全新盲评只列前 3 处 CG 破绽（帧|假在哪|最小修法），只修第一处，新旧盲比、明显赢才保留。品牌色漂移改材质 albedo，不许靠染主光修正。
5. **量化 QA 与音频**：Pillow+NumPy 查 hero 主体受光 RGB 中位数对品牌 hex、道具与角色零穿插帧、循环接缝像素差不超过正常帧差的 90 分位。程序化音频：视觉命中峰值落在接触后 1 帧、低频身体+脆点击分层、音乐床命中时 duck 8–10 dB、母带 -14 LUFS/真峰值 ≤-1 dBTP、用频谱图 PNG 验证。ffmpeg 母带必带 `-nostdin` 和 bt709 色彩标签。
6. **复盘瘦身**：每条片子做完记最耗时的一个 bug，规则最多加 3 行、删 2 行无用行，规则文件保持 80 行以内。

## 怎么用

把 `skills/444-motion-studio` 文件夹复制到项目 `.claude/skills/`，或直接把 SKILL.md 内容并入项目 CLAUDE.md。它没有附带脚本，截帧/检查脚本可用 seeco 包里的 `skills/motion-studio/scripts/`。

## 未核实提醒

文中模型与版本说法（Opus 5.6、Sonnet 5.6、Three.js r187、Blender 5.2 LTS、Unreal 5.9）和成本数字均为原文作者主张，我未逐项核实。版本专属 API 注意事项（THREE.Timer、PCFShadowMap、Blender Slotted Actions 等）用之前先对你本机实际版本验证，别直接当真理套。
