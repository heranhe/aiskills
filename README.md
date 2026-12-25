# aiskills

收藏的 AI 指南、提示词与工作流，主要喂给 Claude Code 用。

## 怎么用

- Mac 上 clone 一次，之后 `git pull` 同步全部收藏。
- 用某篇时，在 Claude Code 里引用它的 `original.md` 路径，或让它先搜这个仓库。
- 每篇收藏一个文件夹：`original.md` 是提取的全文，`README.md` 是中文摘要和用法。

## 索引

| 日期 | 标题 | 来源 | 分类 | 用途 |
| --- | --- | --- | --- | --- |
| 2026-12-23 | [Opus 5.6 动态设计工作室完整指南](guides/video/2026-12-23-woodxbt-opus-5.6-motion-studio/) | [@woodxbt](https://x.com/woodxbt/status/2135151437453631831) | 视频 | 用 7 个 agent 做代码动画、3D 和带声音的短片，含全部脚本与提示词 |
| 2026-12-23 | [Muse Video 2 真实感](guides/video/2026-12-23-billelxyz-muse-video-2-realism/) | [@billelxyz](https://x.com/billelxyz/status/2134231591895322866) | 视频 | 用 Muse Video 2 做真实感 UGC 视频：6 条真实感规则与可复用提示词骨架 |
| 2026-12-24 | [用 Claude 在 Blender 做 3D](guides/video/2026-12-24-semichenkko-claude-blender-3d/) | [@semichenkko](https://x.com/semichenkko/status/2125607927939551327) | 视频 | Claude + Blender MCP/无头脚本建 3D 模型与场景，复刻 3D 视频；与 Opus 5.6 动态设计指南配套 |
| 2026-12-24 | [seeco Motion Studio skill](guides/video/2026-12-24-seeconvm-motion-studio-skill/) | [@seeconvm](https://x.com/seeconvm/status/2135858026498428935) | 视频 | 现成 Claude Code skill 包：代码做动画 + 去 AI 味看图循环，含 18 工具仓库选型；skill 本体在 skills/motion-studio |
| 2026-12-25 | [444 Labs / Motion Studio](guides/video/2026-12-25-444-motion-studio/) | Ran 粘贴的 SKILL.md | 视频 | 80 行精简导演规则：五引擎路由、effort 成本控制、单时钟确定性、盲评 A/B 与量化 QA；skill 本体在 skills/444-motion-studio |

## 分类（按用途）

文件夹用英文名方便引用，索引里显示中文。分类有第一篇收藏时才建目录，不预建空目录；一篇跨多个用途时放主要用途，其余写进索引的用途列。

- `guides/video/` — 视频：动画、短片、剪辑、视频生成
- `guides/image/` — 图片：生图、修图、海报、视觉素材
- `guides/social-media/` — 自媒体：选题、文案、涨粉、平台运营
- `guides/ui-design/` — UI 设计：界面、交互、设计系统
- `guides/coding/` — 编程开发：写代码、Agent 工作流、开发工具
- `guides/business/` — 商业变现：产品、定价、获客、售卖
- `guides/other/` — 其他：暂时归不进上面的

## 目录

- `guides/` — 完整指南与长文收藏，按上面的用途分类
- `skills/` — 整理成 Claude Code skill 格式、可直接复制到 `.claude/skills/` 的收藏
