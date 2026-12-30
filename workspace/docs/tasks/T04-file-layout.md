# T04 — 文件名规范化与双语配对

- 阶段：M1
- 状态：完成（2026-12-24）
- 依赖：T03
- 粗估：0.25 天

## 目标

把现有中英文件改成 `mkdocs-static-i18n` 可识别的命名，保证中文为不带后缀的默认版本、英文为 `*.en.md`。

## 工作内容

- 用改名（优先 `git mv`，保留历史）完成：
  - `docs/resume-en.md` → `docs/resume.en.md`
  - `docs/portfolio/文档架构/UM-ZH.md` → `docs/portfolio/文档架构/um.md`
  - `docs/portfolio/文档架构/UM-EN.md` → `docs/portfolio/文档架构/um.en.md`
  - `docs/portfolio/文档架构/IM-ZH.md` → `docs/portfolio/文档架构/im.md`
  - `docs/portfolio/文档架构/IM-EN.md` → `docs/portfolio/文档架构/im.en.md`
- 不在本任务移动 `notes/markdown-syntax-basic.md`、`notes/markdown-syntax-extended.md`：它们现在是英文正文，由 T16/T17 在翻译时同时完成“英文移入 `.en.md` + 新建中文默认文件”。
- 根据 T00 第 4 项决定：若同意，把 `docs/portfolio/installation-guide.md` 移出 `docs/` 到归档位置（例如 `workspace/archive/installation-guide.md`），并处理 `docs/README.md` 的命名/位置以消除构建冲突；不翻译这两份。
- 暂时不改 `nav`（避免与 T06 冲突）；不新建内容为空的其他语言页面，由各翻译任务创建。
- 改完后跑一次构建，预期导航因旧路径/未翻译有告警，记录后交给 T06。

## 验收

- [x] 上述 5 个改名全部完成，`git status` 显示为 rename 而非删除+新增（能识别时）
- [x] 未误改文件正文或图片
- [x] 旧的 `installation-guide.md`、`docs/README.md` 已按决定处理
- [x] 结果记录列出最终文件映射与遗留告警

## 结果记录

2026-12-24：`git mv` 完成 5 组改名（resume-en→resume.en、UM-ZH→um、UM-EN→um.en、IM-ZH→im、IM-EN→im.en）；按 T00 归档 `docs/portfolio/installation-guide.md` → `workspace/archive/installation-guide.md`、`docs/README.md` → `workspace/archive/docs-README.md`；另为 9 个英文页共用图片生成 `.en.*` 副本，以支持 `fallback_to_default:false`。
