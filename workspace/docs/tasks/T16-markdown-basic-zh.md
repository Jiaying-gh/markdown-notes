# T16 — Markdown 基础语法中文版

- 阶段：M5（学习笔记）
- 状态：完成（2026-12-24）
- 依赖：T04
- 粗估：0.5 天
- 当前文件：`docs/notes/markdown-syntax-basic.md`（**现在是英文正文**）
- 目标：英文移入 `docs/notes/markdown-syntax-basic.en.md`，新建中文默认 `docs/notes/markdown-syntax-basic.md`

## 目标

补出《Markdown 基础语法》的中文版，中文为默认页；原英文内容保存在英文副本中且内容不变。

## 工作内容

- 先把现有英文内容原样移到 `markdown-syntax-basic.en.md`（保留历史），再新建中文默认文件。
- 翻译标题、说明、示例解释、列表说明、链接文字；**代码块、Markdown 语法示例不要翻译**。
- 保留原有结构：斜体/粗体/标题/列表/链接/图片/代码等；示例所用 Markdown 语法保持有效。
- 中文版保留原图片引用；若 images 有 alt 则译成中文。现有英文版若链接/图片路径有问题顺便记录。
- 术语统一：Markdown 相关术语可保留英文（如 heading、code block）或首次给中文对照，全篇一致。

## 验收

- [x] 原英文内容完整保存在 `markdown-syntax-basic.en.md`
- [x] 新 `markdown-syntax-basic.md` 为中文默认版且结构/代码示例正确
- [x] `/notes/markdown-syntax-basic/` 显示中文，`/en/notes/markdown-syntax-basic/` 显示英文
- [x] 构建无新增告警

## 结果记录

2026-12-24：原英文移入 `docs/notes/markdown-syntax-basic.en.md`（修正非法注释为 `<!-- Links -->`）；新建中文默认 `docs/notes/markdown-syntax-basic.md`；代码示例保留；两语言路由和检查通过。
