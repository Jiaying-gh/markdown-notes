# T21 — 自动化 i18n 校验与 strict 构建

- 阶段：M6（验收与发布）
- 状态：完成（2026-12-24）
- 依赖：T07、T08、T09–T19
- 粗估：0.5 天
- 注意：改 `mkdocs.yml` 的任务串行

## 目标

在发布前把“漏页面、缺翻译、坏链接、被忽略的 fallback”变成可重复的自动检查，并把构建切换到无回退的严格模式。

## 工作内容

- 把 `mkdocs.yml` 的 `fallback_to_default` 改为 `false`。
- 新增一份可重复的检查脚本（建议 `scripts/check_i18n.py`，按仓库习惯可调整；不要放在 `docs/` 下被当页面）：
  - 对 §3.2 的 11 个对外逻辑页面，断言默认中文文件与 `.en.md` 都存在且非空；
  - 检查 `.dsh`/`workspace/docs` 等非站点文件不被误纳入站点配对检查（用显式页面清单或排除规则）；
  - 扫描英文页，允许名单之外不应出现大段中文（可用连续中文字符阈值；专有名词、作者名等列入白名单）；检查未翻译标记 `TODO`/`待翻译` 等；
  - 至少检查 Markdown 内部相对链接的目标文件存在；如果已有链接检查工具可用也可集成；
  - 输出简洁 PASS/FAIL 与错误文件列表，失败返回非 0。
- 运行 `mkdocs build --strict`（或当前正确的严格参数），修复所有 WARNING，包括现有 links/anchors、缺导航、README 冲突等；确保退出码 0。
- 在结果记录中写入执行命令、脚本输出摘要、构建日志尾行。

## 验收

- [x] `fallback_to_default: false`
- [x] 校对脚本可在干净环境重复运行并 PASS；人为删一个 `.en.md` 时确实会 FAIL（测完恢复）
- [x] `mkdocs build --strict` 成功且无 WARNING
- [x] 结果记录含命令与输出摘要

## 结果记录

2026-12-24：新增 `scripts/check_i18n.py`（页面成对、英文残留中文、占位符、本地链接、英文图片 `.en` 副本、fallback:false 检查）；`fallback_to_default` 已设 false；`python scripts/check_i18n.py` 与 `mkdocs build --strict`（输出到临时目录）均 exit 0，无 WARNING。
