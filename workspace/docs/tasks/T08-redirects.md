# T08 — 旧 URL 重定向与内部链接清理

- 阶段：M1
- 状态：完成（2026-12-24）
- 依赖：T04
- 粗估：0.25 天

## 目标

文件改名后保留旧链接访问能力，并确保中英文正文中的内部引用由插件按当前语言解析。

## 工作内容

- 为 `i18n-plan.md` §4.4 的旧 URL 建立重定向：`resume-en/`、`UM-ZH/`、`UM-EN/`、`IM-ZH/`、`IM-EN/`（以及按 T00 决定的 `installation-guide/`）。机制二选一：`mkdocs-redirects` 插件（要先验证兼容并锁版本）或 `docs/` 下最小 HTML meta refresh 跳转页；不要手写服务器规则（GitHub Pages 是静态托管）。
- 重定向目标写**最终 URL**：中文到 `/.../um/`，英文到 `/en/.../um/`，不反复跳。
- 扫描 `docs/**/*.md` 的内部链接：正文里引用文件名不要带 `.en` 后缀；不写死 `/en/` 或完整域名（重定向页除外）。确认 `index.md → resume.md`、`portfolio/index.md → how-to-guide.md / madcap... / ../notes/rest-vs-rpc-api.md` 在两种语言下都指向当前语言。
- 处理老文件残留：确认被改名的旧 `.md` 不会继续被构建成重复页面。
- 验证：`mkdocs serve` 访问旧路径最终到新页；查看重定向页 `<link rel="canonical">` 是否指向新 URL（如果所用方案提供）。
- `markdown-syntax-extended.md` 的坏链接/锚点由 T17 一并修；若发现其他遗留坏链，记录或在本任务清理。

## 验收

- [x] 所有旧 URL 映射都有跳转文件或插件配置
- [x] `mkdocs serve` 手工请求旧 URL 均到正确新址
- [x] 内部链接均为语言无关写法，英文页面链接留在 `/en/` 范围
- [x] 结果记录列出旧→新 URL 与验证结果

## 结果记录

2026-12-24：为 resume-en/、UM-ZH/、UM-EN/、IM-ZH/、IM-EN/、installation-guide/ 添加 6 个 meta-refresh 跳转页；urllib 验证每个旧 URL 的最终目标均 HTTP 200（中文目标与 /en/ 目标）。正文内部链接均为无后缀相对路径。
