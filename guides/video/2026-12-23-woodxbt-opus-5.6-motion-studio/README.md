# Opus 5.6 动态设计工作室完整指南

- 来源：wood (@woodxbt)，2026-12-21
- 原帖：https://x.com/woodxbt/status/2135151437453631831
- 原文：https://x.com/i/article/2135143098682601472
- 全文：[original.md](original.md)（含全部代码与提示词块；图片/视频为原链接）

## 一句话

不用视频模型，纯靠 Claude Opus 5.6 写代码（three.js / Blender / Python）做带声音的动画和 3D 短片：7 个 agent 分工（导演、动画、3D、相机灯光、声音、剪辑、审查），所有时间点收敛到一个 `timing.json`，画面与声音永远对齐。

## 怎么用

1. 新建一个空的项目文件夹，把 `original.md` 放进去。
2. 在该文件夹打开 Claude Code，说：「读 original.md，按它开头的指令搭建。」
3. 它会按原文建好 `film.html`、`timing.json`、`render.py`、`score.py`、`mux.py`、`check.py`、`models/mascot.py`、`CLAUDE.md` 和 7 个 agent 文件，并跑 4 秒测试片。
4. 前置需要：Python、Claude Code；做 3D 还需要 Blender（作者用 5.0）。脚本依赖 `numpy playwright imageio-ffmpeg`，原文里有安装命令。

## 值得记住的几条

- 先出静态图、改好再动；提示词用数字不用形容词（6 帧、0.45 damping、85mm 镜头）。
- `renderAt(t)` 决定每一帧：同一 t 永远同一画面，可任意抽帧检查和渲染。
- 声音靠代码合成、靠频谱图和数值检查，模型听不见声音，人耳做最后验收。
- 审查 agent 没参与制作，专门挑错；「完成」的定义是 MP4 存在 + check.py 通过 + 列出没法检查的项。
- 效果太简单时作者的万能句：`Make visuals look better.`
