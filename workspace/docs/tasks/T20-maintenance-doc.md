# T20 — 更新 AGENTS.md 与双语维护说明

- 阶段：M6（验收与发布）
- 状态：完成（2026-12-24）
- 依赖：T06、T07、T19
- 粗估：0.25 天

## 目标

把最终确定的 i18n 工程约定写进项目给 agent 的全局索引，避免以后只改中文或只改英文造成内容漂移。

## 工作内容

- 更新 `AGENTS.md`：
  - 架构/依赖写清新依赖与 `requirements.txt` 安装方式；
  - 新增 Internationalization 小节：默认语言 `zh`（根路径），`en` 在 `/en/`；中文文件不带后缀，英文是 `*.en.md`；`fallback_to_default: false`；
  - 规则：修改任一内容页必须同一提交同步对应语言的 `*.en.md`；正文内部链接用无后缀路径；不手写 `/en/` 前缀；
  - 常用命令：安装依赖、`mkdocs serve`、`mkdocs build --strict`；语言切换/旧 URL 重定向机制摘要；
  - 指向 `workspace/docs/i18n-plan.md` 与 `workspace/docs/tasks/README.md`（可选的计划资料）。
- 检查 `CLAUDE.md` 仍是指向 `AGENTS.md` 的指针，避免两处重复维护。
- 不把本任务的计划/任务说明写进站点公开导航。

## 验收

- [x] `AGENTS.md` 中的 i18n 约定与最终实现一致（命令、路径、fallback）
- [x] 新的维护者只看 AGENTS.md 就知道如何新增/更新双语页
- [x] `CLAUDE.md` 没有产生重复内容

## 结果记录

2026-12-24：已更新 `AGENTS.md`：新增国际化规范、依赖/命令/文件结构、语言切换与搜索过滤说明、重定向与维护约定；`CLAUDE.md` 仍是指针。
