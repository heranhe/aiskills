# skills

整理成 Claude Code skill 格式的收藏放这里，每个 skill 一个文件夹，含 `SKILL.md`，可直接复制到项目的 `.claude/skills/` 下使用。

完整指南类收藏在 `../guides/`，不放这里；skill 是把指南改写成 AI 可直接执行的流程，原文链接写在 SKILL.md 开头。

## 已有 skill

- [claude-blender-3d-video](claude-blender-3d-video/) — 用 Claude + Blender（官方 MCP / 社区 MCP / 无头脚本）建 3D 模型与场景、复刻 3D 视频。来源：guides/video/2026-12-24-semichenkko-claude-blender-3d
- [motion-studio](motion-studio/) — seeco 的成品 skill 包（MIT，整包收入）：一句话生成代码短片，简报→选引擎/工具仓库→确定性时钟→看图去 AI 味→运动数字检查→声音→导出 MP4。来源：guides/video/2026-12-24-seeconvm-motion-studio-skill
- [444-motion-studio](444-motion-studio/) — 444 Labs 精简导演规则 skill（单文件）：五引擎路由、effort/成本控制、timing.json 单时钟、盲评 A/B、颜色探针与循环接缝量化 QA、bt709 母带。来源：guides/video/2026-12-25-444-motion-studio
