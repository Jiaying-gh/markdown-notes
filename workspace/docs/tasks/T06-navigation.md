# T06 — 重组导航并配置双语标签

- 阶段：M1
- 状态：完成（2026-12-24）
- 依赖：T04、T05
- 粗估：0.25 天
- 注意：改 `mkdocs.yml` 的任务串行

## 目标

用一份中文导航作骨架、英文用 `nav_translations` 映射，取消语言版本被当成两个页签的现状，并把应有的作品集页面纳入导航。

## 工作内容

- 按 `i18n-plan.md` §5.1 重写 `nav`：
  - 个人简介 → `index.md`
  - 作品集：作品集概览、安装文档、用户手册、用户手册优化示例、MadCap Flare 入门指南
  - 简历 → `resume.md`
  - 学习笔记：四篇
- 用 T04 的新文件名：`portfolio/文档架构/im.md`、`um.md`；不再把 `UM-EN/UM-ZH`、`resume-en` 作为单独导航项。
- 若 T00 同意，纳入 `portfolio/index.md`、`portfolio/how-to-guide.md`、`portfolio/madcap-flare-operation-guide.md`。
- 添加英文 `nav_translations` 完整映射（按计划 §5.2 的用词，除非 T00 改了英文名）：
  `个人简介→About`、`作品集→Portfolio`、`作品集概览→Portfolio Overview`、`安装文档→Installation Guide`、`用户手册→User Manual`、`用户手册优化示例：标题与正文→User Manual Optimization: Titles and Body Text`、`MadCap Flare 入门指南→Getting Started with MadCap Flare`、`简历→Resume`、`学习笔记→Notes`、`Markdown 基础语法→Markdown Basics`、`Markdown 扩展语法→Markdown Extended Syntax`、`MkDocs FAQ→MkDocs FAQ`、`REST vs RPC API 文档→REST vs RPC API Documentation`。
- 检查英文 `site_name`、页面 `<title>` 与 H1 是否合理；不改正文翻译（各翻译任务负责）。
- 在 `/` 与 `/en/` 核对导航没有 404、没有重复语言子项；未翻译页仍可 fallback 中文过渡。

## 验收

- [x] 中文导航与计划 §5.1 一致（按 T00 的决定调整）
- [x] 英文导航所有标签均为英文，结构、链接与中文一一对应
- [x] 不再出现“中文/英文”或“中文简历/resume”这种语言子页签
- [x] 结果记录中贴出最终 nav / nav_translations 摘要

## 结果记录

2026-12-24：按计划 §5.1 重排 nav（纳入作品集概览/优化示例/MadCap 指南，统一 im/um 为单页签）；英文 `nav_translations` 13 项全部生效，中英导航无语言子页签；`mkdocs build --strict` 通过。
