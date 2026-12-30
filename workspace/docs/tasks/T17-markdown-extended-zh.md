# T17 — Markdown 扩展语法中文版

- 阶段：M5（学习笔记）
- 状态：完成（2026-12-24）
- 依赖：T04
- 粗估：0.5 天
- 当前文件：`docs/notes/markdown-syntax-extended.md`（**现在是英文正文**）
- 目标：英文移入 `docs/notes/markdown-syntax-extended.en.md`，新建中文默认 `docs/notes/markdown-syntax-extended.md`

## 目标

补出《Markdown 扩展语法》的中文版，并顺手修掉该页已有的两个链接告警。

## 工作内容

- 先把现有英文内容原样移到 `markdown-syntax-extended.en.md`，再新建中文默认文件。
- 翻译标题、表格说明、代码块/围栏代码说明、示例解释、注释和链接文字；**代码与 Markdown 语法示例保持原样**。
- 修复当前基线告警：
  - 相对链接 `(https://www.tablesgenerator.com/markdown_tables#)` 写成标准外部链接；
  - 页内链接 `#Heading-IDs` 对应锚点不存在：修正目标标题或链接，英文版同样修。
- 保留表格、脚注（如有）、admonition 等扩展写法；中文标题会改变自动锚点，确认页内链接仍有效。
- 术语与 T16 中文版一致。

## 验收

- [x] 原英文内容完整保存在 `markdown-syntax-extended.en.md`
- [x] 新中文默认版完整，代码/示例结构正确
- [x] 两个原告警都不再出现（中英文版都修）
- [x] `/notes/markdown-syntax-extended/` 中文、`/en/...` 英文

## 结果记录

2026-12-24：原英文移入 `.en.md`，新建中文默认 `markdown-syntax-extended.md`；中英均修好 Tables Generator 引用式链接与 `#heading-ids` 锚点（中文用显式 `<a id="heading-ids"></a>`）；构建无原两条告警。
