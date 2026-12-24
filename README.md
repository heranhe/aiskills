# aiskills

收藏的 AI 指南、提示词与工作流，主要喂给 Claude Code 用。

## 怎么用

- Mac 上 clone 一次，之后 `git pull` 同步全部收藏。
- 用某篇时，在 Claude Code 里引用它的文件夹路径，或让它先搜这个仓库。
- 每篇收藏一个文件夹：`README.md` 是中文摘要和用法；有提取全文时另放 `original.md`，只有链接收藏时在 README 里给出原链接。

## 索引

| 日期 | 标题 | 来源 | 分类 | 用途 |
| --- | --- | --- | --- | --- |
| 2026-12-23 | [Opus 5.6 动态设计工作室完整指南](guides/video/2026-12-23-woodxbt-opus-5.6-motion-studio/) | [@woodxbt](https://x.com/woodxbt/status/2135151437453631831) | 视频 | 用 7 个 agent 做代码动画、3D 和带声音的短片，含全部脚本与提示词 |
| 2026-12-23 | [Muse Video 2 真实感](guides/video/2026-12-23-billelxyz-muse-video-2-realism/) | [@billelxyz](https://x.com/billelxyz/status/2134231591895322866) | 视频 | 角色设定图 + 产品参考图 + 10 段式提示词，做不像广告的 15 秒真实生活片段，含填空骨架与本地实测记录 |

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
