# seeco Motion Studio skill：Opus 5.6 代码动画

- 来源：seeco (@seeconvm)，2026-12-23
- 原帖：https://x.com/seeconvm/status/2135858026498428935
- 站点：https://senyo-labs.xyz/motion-studio
- 公开仓库：https://github.com/seeconever/motion-studio （MIT）
- 全文：[original.md](original.md)（帖子正文、站点安装说明、引用的 Opus 5.6 长文《Full Breakdown》全文）
- 可复用 Skill 包：`skills/motion-studio/`（已整包收入本仓库，见下）

## 这是什么

作者把「用代码做动画、再修掉 AI 味」做成了一个现成的 Claude Code skill：给一句话，它写镜头简报、选引擎和工具仓库、用确定性时钟建场景、自己看帧、逐轮修最假的地方、用数字查运动、加声音、导出 MP4。定位是电影感 3D 镜头、产品片、动态图形、发布视频、循环 hero 动画；不适合剪已拍好的素材，也不是 AI 视频生成器。

和同分类《Opus 5.6 动态设计工作室完整指南》的关系：那篇是方法论长文（7 个 agent、timing.json、renderAt），这篇是可直接装的成品 skill 包，两者思路同源（确定性时间轴、看帧迭代、数字验收），可以配合用：装这个 skill 干活，拿那篇当原理参考。

## 收入仓库的内容

站点上的 skill 和 18 条提示词要走两步解锁（粘贴帖子链接 + 关注作者）。作者同时公开了 MIT 仓库，所以我没走关注解锁，直接从公开仓库整包收入 `skills/motion-studio/`，含来源与许可证说明（SOURCE.md、LICENSE）：

- `SKILL.md`（12,133 字节）：主流程——简报、选引擎、选 1–3 个工具仓库、单时钟契约 `window.studio`、灰模阻塞、看图循环（列三处最假、一次只改一处）、运动数字检查、声音、导出与交付
- `references/`：brief.md（简报模板）、fake-list.md（常见假感与修法）、motion.md（运动数字怎么读）、repos.md（18 个工具仓库的安装/许可证/坑）、sound-export.md（声音与导出配方）
- `scripts/`：shoot.py（Playwright 截帧/探针/渲染帧序列，本地 127.0.0.1 服务 + ffmpeg）、motion.py（运动检查）。已扫过：无外网请求、无凭据读取
- `assets/stage.html`：舞台模板
- `examples/`：仓库里的 3 条示例提示词（穿环、夜市开场、纸带八音盒）

**没拿到的部分**：站点宣称的 18 条提示词在关注解锁后面，未取回；仓库里只有 3 条示例。18 个工具仓库的选型表在 SKILL.md 和 references/repos.md 里，是全的（Three.js、Postprocessing、GPU Pathtracer、LYGIA、three.quarks、Rapier、Genesis、CesiumJS、meshoptimizer、MCP for Blender、Blender Skills、Infinigen、UniRig、Unreal MCP、GSAP、Lottie、HyperFrames、Tone.js）。

## 怎么用

1. 把 `skills/motion-studio/` 整个文件夹复制到项目 `.claude/skills/` 下（不要只复制 SKILL.md，references 和 scripts 是它的一部分）。
2. 在项目里开 Claude Code，调用 `/motion-studio 你的想法`，或把 examples 里的提示词改主体后喂给它。
3. 依赖：Python + playwright、Chrome、ffmpeg；Blender/Unreal 路线需要本机装对应软件。装任何新工具前 skill 会先问你（名称、用途、大小、许可证）。
4. 作者站点建议的模型命令 `claude --model claude-opus-5-6` 未经我验证，你的 Claude Code 里选你能用的最强模型即可。

## 核心规则摘录

- 同一个 t 必须出同一帧：不用 Date、不用无种子随机、物理先烘焙再按 t 读取。
- 先灰模：真实尺寸、最终相机、最终时序，渲染 6 张静帧拼图，拼图讲不清创意就不许上材质。
- 看图循环：先光、后材质瑕疵、再细节氛围；每轮写三处最假的地方，只改第一处，改完同帧对比，没变好就回退。至少 3 轮，hero 镜头 6–10 轮。
- 运动用数字验：同 t 两次渲染必须一致、接触滑动小于主体尺寸 1%、循环接缝 SSIM ≥ 0.999、首帧不能黑不能淡入。
- 声音：按命中点清单做，落点误差一两帧内，约 -14 LUFS、真峰值 ≤ -1 dB；AI 听不见，只能测响度看波形，最后要人耳确认。
- 诚实交付：报清渲染尺寸、检查数字、弱点；草稿不许叫成片。
