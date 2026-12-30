# T03 — 添加 requirements 与 i18n 配置骨架

- 阶段：M1
- 状态：完成（2026-12-24）
- 依赖：T00、T02
- 粗估：0.25 天
- 注意：本任务与 T05、T06、T07、T21 都会改 `mkdocs.yml`，必须串行

## 目标

让工程能从同一个配置构建中文根路径 `/` 和英文路径 `/en/`，为后续翻译和导航改造提供骨架。

## 工作内容

- 新建 `requirements.txt`，按 T02 结论锁定版本；默认候选：`mkdocs==1.6.1`、`mkdocs-material==9.7.6`、`mkdocs-static-i18n==1.3.1`。不要顺手升级其他依赖。
- 在 `mkdocs.yml` 加入 `site_url: https://jiaying-gh.github.io/markdown-notes/`。
- 启用插件：保留 `search`，加入 `i18n`；配置 `docs_structure: suffix`、`reconfigure_material: true`、`reconfigure_search: true`。
- 定义两种语言：`zh`（`name: 中文`、`default: true`、`build: true`）、`en`（`name: English`、`build: true`，英文 `site_name` 按 T00 结论，默认建议 `Jiaying Li`）。
- 迁移阶段先允许 `fallback_to_default: true`，让未翻译页面回退中文；在 T21 必须改成 `false` 并验收。
- 本任务仍保留现有主题，不在此任务切换 Material（交给 T05）；也不改导航标签（交给 T06）。
- 用 `mkdocs build` 验证两种语言输出（未完成翻译时 `/en/` 显示中文回退属预期）。

## 验收

- [x] `requirements.txt` 存在且为精确版本
- [x] `/` 与 `/en/` 都能构建并被 `mkdocs serve` 访问
- [x] `mkdocs.yml` 无语法错误，原搜索、extensions 仍工作
- [x] 结果记录中标注仍临时打开 `fallback_to_default`，提醒 T21 关闭

## 结果记录

2026-12-24：新增 `requirements.txt`；`mkdocs.yml` 配置 `site_url`、search lang、i18n suffix 两语言、英文 `site_name`/`site_description`/`nav_translations`；迁移期间临时回退已在 T21 改为 `fallback_to_default:false`。`mkdocs build --strict` 通过。
