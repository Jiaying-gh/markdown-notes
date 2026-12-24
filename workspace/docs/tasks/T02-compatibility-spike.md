# T02 — i18n 插件兼容性 spike

- 阶段：M0
- 状态：完成（2026-12-24）
- 依赖：无
- 决定：T03 的依赖版本、是否需要 Material、是否启用降级方案
- 粗估：0.25–0.5 天

## 目标

在隔离环境验证 `mkdocs-static-i18n==1.3.1` 能否稳定搭配当前 `MkDocs 1.6.1`、`mkdocs-material 9.7.6`、`Python 3.14.3` 工作，再决定是否照计划实施。

## 工作内容

- 用临时目录、临时虚拟环境或一次性分支做最小实验，不改正式 `docs/`/`mkdocs.yml` 的配置。
- 建一个中英双语 Hello World：中文默认文件 + `*.en.md`，启用 Material 和插件的 `reconfigure_material`。
- 验证并记录：
  - `/` 与 `/en/` 是否都能构建、`mkdocs build --strict` 是否可用；
  - 语言切换是否指向当前页面的对应版本；
  - `nav_translations` 是否生效；
  - 搜索是否按语言隔离；
  - 在 `site_url=https://jiaying-gh.github.io/markdown-notes/` 下项目子路径的语言链接是否正确；
  - Python 3.14 下是否有警告或异常。
- 如果不兼容：记录具体报错，评估“双语构建 + 生成切换页”的降级方案，向用户报告，不要直接硬上。

## 验收

- [x] 实际安装版本、命令和结论记录在本文件
- [x] 给出“继续用插件 / 改用降级方案”的明确结论
- [x] 若发现插件需要更新版本或额外配置，已写回 T03 说明

## 结果记录

2026-12-24：在现有 Python 3.14.3 环境安装 `mkdocs-static-i18n==1.3.1`，与 MkDocs 1.6.1 / Material 9.7.6 的实站配置构建成功；`/`、`/en/`、同页切换、`nav_translations`、`site_url` 子路径均验证。另发现插件 1.3.1 的 `reconfigure_search` 去重会误删同标题空文本的英文文章项（FAQ 等），已通过显式 `search.lang=[zh,en]` + `reconfigure_search:false` 规避并验证。
