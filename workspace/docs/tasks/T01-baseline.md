# T01 — 记录当前站点基线

- 阶段：M0
- 状态：完成（2026-12-24）
- 依赖：无
- 粗估：0.25 天

## 目标

在改动前留下可对比的内容、构建与视觉基线，供 T05 主题迁移和 T22 人工验收使用。

## 工作内容

- 记录当前环境：`mkdocs --version`、Material 版本、Python 版本、当前分支与提交。
- 保存一次当前构建日志（普通 `mkdocs build`；记录现有 WARNING，不要为了基线修掉它们）。
- 用当前主题在桌面宽度和约 390px 手机宽度各截一组图：至少 `/`、`/resume/`、一份用户手册、一份安装文档、一篇笔记。
- 记录当前页面的关键可见属性：主色 `#556B2F`、字号、顶部导航样式、提示块样式、GA4 ID。
- 基线材料放到 `workspace/i18n-baseline/`（不放入 `docs/`，避免被 MkDocs 当页面构建）。

## 验收

- [x] 基线目录中有环境记录、构建日志、桌面/手机截图
- [x] 截图文件名可看出页面和语言
- [x] 未修改 `docs/`、`mkdocs.yml` 或已提交内容

## 结果记录

2026-12-24：基线保存在 `workspace/i18n-baseline/`：`environment.txt`、`build-before.log`、`pages-before.txt`、旧站 HTML 快照和 5 个页面的桌面/手机 `before-*.png`；改动后 `after-*.png` 用于对比。原始两条 link 告警见 `build-before.log`。
