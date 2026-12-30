# T05 — 切换 Material 主题并迁移样式和统计

- 阶段：M1
- 状态：完成（2026-12-24）
- 依赖：T01、T02、T03
- 粗估：0.5 天
- 注意：改 `mkdocs.yml` 的任务串行

## 目标

启用 `mkdocs-material` 以获得插件原生的按页面语言切换器和主题 UI 本地化，同时尽量保持现有视觉与 GA4。

## 工作内容

- 在 `mkdocs.yml` 把主题改为 `material`，先设置默认主题语言为 `zh`（英文的语言覆盖由插件/语言配置负责）。
- 按现有外观配置 `primary` 主色 `#556B2F`、字体大小、导航样式；保留 `extra_css: stylesheets/custom.css`。
- 逐项检查 `docs/stylesheets/custom.css`：旧 `mkdocs` 主题选择器（如 `.navbar.bg-primary`）与 Material 变量并存，改成只在需要处生效，不能破坏 Material 布局。
- 把 GA4 从 `theme.analytics.gtag` 迁到 Material 的 analytics 配置；确认 DOM/网络请求中有 `G-4TV7P06J8L` 且没有重复加载。
- 对照 T01 基线截图逐页检查桌面/手机效果，记录有意差异（Material 的导航/搜索外观可能与内置主题不同）。
- 保持原 Markdown 扩展可用（admonition、pymdownx.*、def_list、toc）；不删功能来“修样式”。

## 验收

- [x] `theme.name` 为 `material`，主页和 `/en/` 均可打开
- [x] 主色、字体、提示块、emoji 大小等与基线基本一致；差异有记录
- [x] GA4 在两种语言页面都加载一次
- [x] `mkdocs build` 无新增错误

## 结果记录

2026-12-24：`theme.name=material`、`font:false`、`primary: custom` + `custom.css` 的 `#556B2F`、features `navigation.top` / `search.highlight` / `content.code.copy`；GA4 迁到 `extra.analytics`，验证中英文页面均加载 `G-4TV7P06J8L`。before/after 截图见 `workspace/i18n-baseline/`（1440×1000、390×844）。
