# 个人网站国际化（i18n）实施计划

> 状态：计划稿，尚未实施  
> 日期：2026-12-24  
> 实施分支：`person-ljy-261224`  
> 基线：当前工作区的 `docs/` 和 `mkdocs.yml`（MkDocs 1.6.1、mkdocs-material 9.7.6、Python 3.14.3）
>
> 任务拆分：[tasks/README.md](tasks/README.md)（24 个任务，T00–T23）

## 0. 范围口径（按最新补充）

用户随后补充“页签内容也帮我翻译下”，因此本计划以最终口径为准：

- **所有页签的导航文字和页面正文都提供中文、英文两个版本**。
- **《安装文档》也纳入英文翻译**，不再作为“仅中文”的例外。
- 原有英文版（如 `resume-en.md`、`UM-EN.md`、`IM-EN.md`）作为翻译底稿复用，但要与当前中文版核对后再上线，不能直接假定内容同步。

> 如果《安装文档》仍应只保留中文，只需从下面的翻译清单中移除 `im.md` / `im.en.md` 任务，其余方案不变。

## 1. 目标

1. 将当前 MkDocs 单人作品集网站升级为完整的中英双语站点：简体中文为默认语言，English 为第二语言。
2. 在**每个页面**提供全局语言切换入口，切换后停留在“当前页面对应的另一种语言版本”，而不是回到首页。
3. 导航标签、页面标题、正文、表格、提示块、图片 alt、页脚、搜索等可见内容随语言切换。
4. 尽量保留现有站点结构、内容、绿色视觉风格（`#556B2F`）、GA4 统计和 GitHub Pages 部署方式。

## 2. 验收标准（Definition of Done）

- [ ] 中文版在站点根路径 `/`，英文版在 `/en/`；同一逻辑页面成对存在。
- [ ] 所有页面页眉都有 `中文 / English` 切换；点击后到同一页面的另一语言版本；再切回原页面、原锚点可用。
- [ ] 浏览器标签标题、`<html lang>`、导航、正文、图片 alt、提示块标题均按语言呈现。
- [ ] 默认语言为中文；只访问 `/` 时不会强制跳到英文。用户手动切换过的语言偏好会记住。
- [ ] 所有对外页面都有中英文实体文件；关闭缺失回退，缺翻译时构建直接报错（而不是悄悄显示另一种语言）。
- [ ] `mkdocs build --strict` 通过，无 BUILD WARNING。
- [ ] 旧链接有重定向方案（见 §4.4），不留下 404。
- [ ] 搜索在当前语言范围内返回结果，不混入另一语言页面或重复结果。
- [ ] GitHub Pages 项目子路径 `/markdown-notes/` 下的语言链接、canonical、hreflang、sitemap 均正确。
- [ ] 桌面端和手机宽度下语言切换可用，页面外观与基线截图相比无意外回归。
- [ ] GA4（`G-4TV7P06J8L`）在两种语言页面都仍然加载。

## 3. 现状盘点

### 3.1 工程现状

- `mkdocs.yml` 使用内置 `mkdocs` 主题（`theme.name: mkdocs`）；`mkdocs-material` 虽已安装，但当前没有作为主题启用。
- 依赖没有 `requirements.txt`，目前靠手工 `pip install`；环境中未安装 i18n 插件。PyPI 上 `mkdocs-static-i18n` 最新版本为 1.3.1。
- 没有 `site_url`。部署目标为 GitHub Pages 项目站点，预期地址为 `https://jiaying-gh.github.io/markdown-notes/`。
- `theme.analytics.gtag` 配置了 GA4；若切换主题，需要按新主题的配置结构迁移并验证。
- 当前导航把语言版本直接当作两个页签（用户手册下的“中文/英文”，简历下的“中文简历/resume”），还没有统一语言切换。
- 当前 `mkdocs serve` 的基线告警：
  - `docs/README.md` 与 `index.md` 冲突，被排除出站点。
  - `portfolio/index.md`、`portfolio/how-to-guide.md`、`portfolio/installation-guide.md`、`portfolio/madcap-flare-operation-guide.md`、`portfolio/文档架构/IM-EN.md` 存在但不在 `nav` 中。
  - `notes/markdown-syntax-extended.md` 有一处相对链接写成了完整 URL（被原样保留）和一个不存在的 `#Heading-IDs` 锚点。
- 当前工作区内容与已发布线上旧版存在差异（线上仍是旧导航/旧文案）。本计划**以当前工作区 `docs/` 为准**；上线前需单独确认部署来源与 `gh-pages`。

### 3.2 页面盘点与翻译工作量

| 页面 | 当前文件与语言 | 计划动作 |
| --- | --- | --- |
| 首页 / 个人简介 | `docs/index.md`，仅中文 | 新建 `index.en.md`，翻译为英文 |
| 简历 | `docs/resume.md` 中文；`docs/resume-en.md` 英文 | 英文改名 `resume.en.md`；对照中文校对现有英文 |
| 作品集概览 | `docs/portfolio/index.md`，仅中文，不在 nav | 加入导航；新建 `portfolio/index.en.md` |
| 用户手册优化示例：标题与正文 | `docs/portfolio/how-to-guide.md`，仅中文，不在 nav，含 6 张图 | 加入导航；新建 `how-to-guide.en.md`；翻译图注和图片 alt |
| MadCap Flare 入门指南 | `docs/portfolio/madcap-flare-operation-guide.md`，仅中文，不在 nav，含 1 张图 | 加入导航；新建 `madcap-flare-operation-guide.en.md` |
| 安装文档 | `portfolio/文档架构/IM-ZH.md` 中文；`IM-EN.md` 英文（英文不在 nav） | 收敛成单一页签；规范文件名为 `im.md` / `im.en.md`；按最新口径补齐并校对英文 |
| 用户手册 | `portfolio/文档架构/UM-ZH.md` 中文；`UM-EN.md` 英文（两者各自在 nav） | 合并成一个导航项；规范文件名为 `um.md` / `um.en.md`；校对现有英文 |
| Markdown 基础语法 | `docs/notes/markdown-syntax-basic.md`，仅英文 | 新建中文默认版 `markdown-syntax-basic.md`；原英文移入 `markdown-syntax-basic.en.md` |
| Markdown 扩展语法 | `docs/notes/markdown-syntax-extended.md`，仅英文 | 同上，英文移入 `markdown-syntax-extended.en.md`，并修掉现有链接告警 |
| MkDocs FAQ | `docs/notes/mkdocs-faq.md`，仅中文 | 新建 `mkdocs-faq.en.md` |
| REST vs RPC API 文档 | `docs/notes/rest-vs-rpc-api.md`，仅中文 | 新建 `rest-vs-rpc-api.en.md` |
| 安装文档内容梳理稿 | `docs/portfolio/installation-guide.md`，中文，425 行、大量“内容总结”，不在 nav、无入链 | 建议视为内部底稿：移出 `docs/` 归档，不进入公开站点，不翻译；若它其实是正式页面，请确认后同样配英文版 |
| `docs/README.md` | 英文仓库说明，被排除出站点 | 不是站点页面；移出 `docs/` 或改名以消除构建冲突，不纳入翻译 |

**范围小结：** 11 个对外逻辑页面（首页 1、简历 1、作品集 5、学习笔记 4）。其中 6 页需要新写英文（首页、作品集概览、how-to-guide、MadCap 指南、MkDocs FAQ、REST vs RPC），2 页需要新写中文（Markdown 基础/扩展语法），3 组已有英文底稿需要校对（简历、用户手册、安装文档）。

## 4. 技术方案

### 4.1 选用 `mkdocs-static-i18n`，采用 suffix（后缀）结构

- 新增 `requirements.txt`，锁定当前可用组合：`mkdocs==1.6.1`、`mkdocs-material==9.7.6`、`mkdocs-static-i18n==1.3.1`。实施前先在隔离环境做兼容性验证（当前 Python 3.14.3）。
- `docs_structure: suffix`：默认语言文件不加后缀（中文 `index.md`），英文副本用 `*.en.md`（如 `index.en.md`）。
- 英文站点在 `/en/`，中文在根路径；插件按页面生成对应语言链接。
- 依赖文件中不夹带其他升级，避免把 i18n 改动和 MkDocs/Material 升级混在一起。
- 关键配置（示意，实施时以 spike 结果为准）：

```yaml
site_url: https://jiaying-gh.github.io/markdown-notes/

theme:
  name: material
  language: zh

plugins:
  - search
  - i18n:
      docs_structure: suffix
      fallback_to_default: false   # 缺翻译时构建失败，禁止静默回退
      reconfigure_material: true
      languages:
        - locale: zh
          name: 中文
          default: true
          build: true
        - locale: en
          name: English
          build: true
          site_name: Jiaying Li
          nav_translations:
            个人简介: About
            作品集: Portfolio
            # 其余标签见 §5.1
```

- `fallback_to_default` 在迁移中的临时分支可以打开以便逐步补翻译，但**合并前必须改为 `false`**。
- 用 Material 的页面上下文语言切换器（由插件根据 alternates 生成）；需确认所有页面上的切换目标都是当前页的对应页，而不是语言首页。
- 部署到 GitHub Pages **项目子路径**时重点验证绝对链接：`site_url` 必须包含 `/markdown-notes/`；如果插件仍生成 `/en/` 而不是 `/markdown-notes/en/`，为各语言显式配置 `link`。

### 4.2 主题选择：推荐启用已经安装的 Material 主题

- **推荐方案**：把 `theme.name` 从内置 `mkdocs` 改为已安装的 `mkdocs-material`。原因：Material + `mkdocs-static-i18n` 原生支持按页面上下文自动生成语言切换器，并自带主题 UI 字符串本地化；维护成本最低。
- 现有 `extra_css: stylesheets/custom.css` 要逐项适配（其中已有 `--md-primary-fg-color`、`.navbar.bg-primary` 等混合 Material/旧主题的样式），保留主色 `#556B2F`、字号、提示框、`.twemoji` 等效果。
- GA4 配置从 `theme.analytics.gtag` 迁到 Material 的 analytics 配置，验证两种语言页面都发送统计。
- **降级方案**：若不允许改变现有 `mkdocs` 主题外观，则保留内置主题，通过 `custom_dir` 覆盖模板并加一段自定义 JS/CSS 实现同页切换（使用插件生成的 alternate 数据）。此方案多一套自维护前端代码，不优先采用。
- 实施前对现有页面留桌面/手机基线截图；切换主题后逐页对比（首页、简历、用户手册、一篇学习笔记至少）。

### 4.3 文件命名规则（英文后缀，中文为默认）

| 现文件 | 目标文件 |
| --- | --- |
| `docs/index.md` | `docs/index.md`（中文）+ `docs/index.en.md` |
| `docs/resume.md`、`docs/resume-en.md` | `docs/resume.md`（中文）+ `docs/resume.en.md` |
| `docs/portfolio/index.md` | `docs/portfolio/index.md` + `docs/portfolio/index.en.md` |
| `docs/portfolio/how-to-guide.md` | `docs/portfolio/how-to-guide.md` + `docs/portfolio/how-to-guide.en.md` |
| `docs/portfolio/madcap-flare-operation-guide.md` | 同名 + `docs/portfolio/madcap-flare-operation-guide.en.md` |
| `docs/portfolio/文档架构/IM-ZH.md`、`IM-EN.md` | `docs/portfolio/文档架构/im.md` + `docs/portfolio/文档架构/im.en.md` |
| `docs/portfolio/文档架构/UM-ZH.md`、`UM-EN.md` | `docs/portfolio/文档架构/um.md` + `docs/portfolio/文档架构/um.en.md` |
| `docs/notes/markdown-syntax-basic.md`（现为英文） | `docs/notes/markdown-syntax-basic.md`（新中文）+ `docs/notes/markdown-syntax-basic.en.md`（原英文内容） |
| `docs/notes/markdown-syntax-extended.md`（现为英文） | 同名（新中文）+ `docs/notes/markdown-syntax-extended.en.md`（原英文内容） |
| `docs/notes/mkdocs-faq.md` | 同名 + `docs/notes/mkdocs-faq.en.md` |
| `docs/notes/rest-vs-rpc-api.md` | 同名 + `docs/notes/rest-vs-rpc-api.en.md` |

说明：

- `portfolio/文档架构/` 目录名本轮保留，避免扩大 URL 变更范围。
- Markdown 中引用翻译后的文件时不写 `.en` 后缀，统一引用无后缀路径；由插件按语言解析（例如英文版里仍写 `[Resume](resume.md)`）。
- 图片等静态资源：默认共用；如需英文截图，使用 `image.en.png` 与 `image.png` 并列即可被插件按语言选择，正文中的引用仍然不带语言后缀。
- 文件名统一小写，避免 Linux 侧 GitHub Pages 大小写敏感问题。

### 4.4 旧 URL 与重定向

文件名规范化后需要保留旧链接（GitHub Pages 是静态托管，优先用 `mkdocs-redirects` 或最小 HTML 跳转页；线上验证是否可用后再定）：

| 旧 URL | 新 URL |
| --- | --- |
| `/resume-en/` | `/en/resume/` |
| `/portfolio/文档架构/UM-ZH/` | `/portfolio/文档架构/um/` |
| `/portfolio/文档架构/UM-EN/` | `/en/portfolio/文档架构/um/` |
| `/portfolio/文档架构/IM-ZH/` | `/portfolio/文档架构/im/` |
| `/portfolio/文档架构/IM-EN/` | `/en/portfolio/文档架构/im/` |
| `/portfolio/installation-guide/` | 若归档：`/portfolio/`（待确认） |

- 原来英文笔记位于 `/notes/markdown-syntax-basic/`，加入中文默认版后该 URL 显示中文，英文页变为 `/en/notes/markdown-syntax-basic/`；这是默认语言为中文的预期结果。
- 所有旧链接生成后做一次 HTTP 200 或最终目标 200 的检查；页面正文不要写死带语种前缀的链接。

## 5. 导航与文案方案

### 5.1 建议导航（两种语言使用同一份结构）

```
- 个人简介 / About → index.md
- 作品集 / Portfolio
  - 作品集概览 / Portfolio Overview → portfolio/index.md
  - 安装文档 / Installation Guide → portfolio/文档架构/im.md
  - 用户手册 / User Manual → portfolio/文档架构/um.md
  - 用户手册优化示例：标题与正文 / User Manual Optimization: Titles and Body Text → portfolio/how-to-guide.md
  - MadCap Flare 入门指南 / Getting Started with MadCap Flare → portfolio/madcap-flare-operation-guide.md
- 简历 / Resume → resume.md
- 学习笔记 / Notes
  - Markdown 基础语法 / Markdown Basics → notes/markdown-syntax-basic.md
  - Markdown 扩展语法 / Markdown Extended Syntax → notes/markdown-syntax-extended.md
  - MkDocs FAQ → notes/mkdocs-faq.md
  - REST vs RPC API 文档 / REST vs RPC API Documentation → notes/rest-vs-rpc-api.md
```

- 取消你现在看到的“用户手册 → 中文 / 英文”和“简历 → 中文简历 / resume”两个语言子页签；语言由统一开关负责。
- 当前不在导航中的 `portfolio/index.md`、`how-to-guide.md`、`madcap-flare-operation-guide.md` 建议补入导航（它们有入链，是实际作品集内容）。
- 用一份中文 `nav` 作骨架，英文通过 `nav_translations` 翻译标签；不改文件路径也能得到正确的英文导航。
- 站点名：中文 `李佳盈`；英文建议 `Jiaying Li`（可改为 `Jiaying Li (Jane)`，实施前确认）。

### 5.2 翻译术语与风格基线

| 中文 | English（建议统一用词） |
| --- | --- |
| 个人简介 | About |
| 作品集 | Portfolio |
| 作品集概览 | Portfolio Overview |
| 安装文档 | Installation Guide |
| 用户手册 | User Manual |
| 简历 | Resume |
| 学习笔记 | Notes |
| 技术文档工程师 | Technical Documentation Engineer |
| 用户手册优化 | User Manual Optimization |
| 语音单呼 | Voice Private Call（沿用 `UM-EN` 现有用词） |

- 保留不译：`MkDocs`、`Markdown`、`MadCap Flare`、`Oxygen XML Editor`、`DITA`、`Docs-as-code`、`Git`、`GitHub Pages`、`REST`、`RPC`、`API`、`Figma`、`Visio`、`PowerPoint`、`CAD` 等品牌/技术名。
- 必译：页面标题、正文、表格表头与内容、提示块标题、链接文字、图片 alt、图注、页面 `<title>`、导航标签。
- 不译：代码块、命令、路径、URL、变量名；但代码块上的英文注释若属于教学说明，则在中文版可保留英文或另加中文说明（统一一种处理方式）。
- 风格：作品集保持第一人称、专业但简洁；英文版遵循英文标点与空格；日期、数字、联系方式必须与中文版一致。
- 标题从英文翻译成中文时会改变自动锚点 ID；全量检查页内跳转和目标锚点，必要时用显式稳定锚点。
- 现有英文底稿（`resume-en.md`、`UM-EN.md`、`IM-EN.md`）需逐段对照中文版核对事实、数值、标题层级、遗漏内容后再作为正式英文版。`IM-EN.md` 与 `IM-ZH.md` 的行数/体量差异较大，优先做内容对齐评审。

## 6. 实施步骤与交付顺序

| 阶段 | 工作 | 完成标志 | 粗估 |
| --- | --- | --- | --- |
| M0 基线 | 确认本计划的 4 个待确认点；保存当前桌面/手机截图；在隔离环境安装候选版本插件做 Python 3.14 兼容性 spike | 选型和主题方案确认；能构建现有站点和双语言 Hello World | 0.25 天 |
| M1 i18n 骨架 | 增加 `requirements.txt`；配置 `languages`、suffix 结构、`site_url`、Material 主题与 analytics；改名文件；加最小英文对应文件 | `/` 中文、`/en/` 英文均可访问；切换器能把首页切到对应页 | 0.5–1 天 |
| M2 导航与全局切换 | 重排导航、`nav_translations`、站点名；移除语言子页签；完成同页切换、偏好记忆、移动端样式；建立重定向 | 所有页签双语；切换保持当前页面；旧 URL 可达新地址 | 0.5 天 |
| M3 翻译 A：入口页 | 首页英文；简历中英校对；作品集概览中英；全局 UI 文案 | 这三个页面中日常用路径双语完整、无占位符 | 0.5–1 天 |
| M4 翻译 B：作品集文档 | `im`、`um` 现有英文核对并补齐；翻译 `how-to-guide`、`madcap-flare-operation-guide`；处理图注/alt | 作品集全部页面双语，术语一致 | 1–1.5 天 |
| M5 翻译 C：学习笔记 | Markdown 基础/扩展补中文；MkDocs FAQ 与 REST vs RPC 补英文；修掉现有坏链接/锚点 | 四篇笔记双语，链接无告警 | 0.5–1 天 |
| M6 验收与发布预案 | 设置 `fallback_to_default: false`；`mkdocs build --strict`；自动化检查；人工点击回归；准备 `gh-deploy` | 满足 §2 全部验收项；获得确认后部署 | 0.5–1 天 |

粗估总计约 **4–6 人日**（不含额外的人工母语审校、英文截图重制）。

### M0 需要你确认的 4 件事

1. 《安装文档》按最新消息也翻译成英文（本计划默认如此）。
2. 是否接受切换到已安装的 Material 主题（为自动语言切换器；视觉做回归对比）。
3. 是否把当前不在导航的作品集概览、how-to-guide、MadCap 指南纳入公开导航。
4. `portfolio/installation-guide.md`（内部总结稿）是否归档、不发布。

## 7. 验证清单

**构建与完整性**

- `pip install -r requirements.txt` 后，`mkdocs build --strict` 退出码 0、无 WARNING。
- 逐一断言 11 个逻辑页面在默认语言与英文语言下都有实体文件；禁用 fallback 后仍能构建。
- 扫描英文页面，除术语白名单外无遗漏中文；扫描中文页面同理无整段英文。
- 图片、CSS、锚点、相对链接全部可解析；`markdown-syntax-extended.md` 的旧告警已修。

**全局切换与导航**

- 每个页面的页眉均有 `中文 / English`，当前语言有高亮/可访问性标识。
- 在 `/`、`/en/`、`/resume/`、`/en/resume/`、安装文档、用户手册、四篇笔记上逐页切换；目标为同一逻辑页面；往返后一致。
- 任选带锚点链接测试，切换后对应锚点仍有效（或合理回到页面顶部）。
- 导航标签逐项对照 §5.1；切换语言后不出现 404。
- 刷新、带 `/en/` 直接进入、从外部链接进入时语言一致；手动切换过的语言偏好能记住，首次访问 `/` 保持中文。
- 在桌面与手机宽度检查下拉菜单和页眉不溢出。

**搜索与 SEO**

- 搜索英文关键词只返回英文页面，中文关键词只返回中文页面，结果无重复。
- 每页 `<html lang="zh-CN">` / `<html lang="en">` 正确；有对称的 `hreflang` alternate 和 canonical。
- `sitemap.xml` 同时包含两种语言 URL；站点部署在 `/markdown-notes/` 子路径下，语言切换、canonical、alternate 链接均带该前缀。
- GA4 在两种语言页面仅加载一次、ID 为 `G-4TV7P06J8L`。

**兼容性与回退**

- 在 `mkdocs serve` 与构建产物静态服务下都验证（`site_url` 带来的绝对链接差异）。
- 保留一份回退分支/提交：若 Material 主题视觉回归不可接受，切换到 §4.2 的降级方案或回退本次主题变更，不影响已完成的翻译文件。

## 8. 风险与应对

| 风险 | 应对 |
| --- | --- |
| `mkdocs-static-i18n` 上游已标记为冻结维护，未来 MkDocs 升级可能不兼容 | 锁定已验证版本；不把 MkDocs/Material 升级混进本次；先做 spike；若不可用，降级为“按语言两套构建配置 + 生成统一切换页”的脚本方案 |
| 切换到 Material 后外观变化 | 保存基线截图、保留主色/字号/alert CSS，逐页对比；必要时用 Material 模板覆盖或退回内置主题自建切换器 |
| 现有英文稿与中文不一致（文档更新后旧译文漂移） | 对 `resume`、`UM`、`IM` 做逐段对照，中文为事实源；同一提交同时更新两种语言 |
| 文件改名导致旧链接 404 | 按 §4.4 建重定向表；合并前逐条请求验证 |
| GitHub Pages 项目子路径导致 `/en/` 链接跳到域名根 | 配置完整 `site_url`；用 `/markdown-notes/` 路径验证语言切换与 hreflang，必要时显式设置 locale `link` |
| 搜索跨语言污染 | 启用插件对 search 的重配置；分别用中英文关键词测试 |
| 翻译稿难以维护，后续中文更新忘记同步 | 在 `AGENTS.md`/贡献说明中写明“改任一内容页须同步 `*.en.md`”；构建前用缺译/占位符检查；以后可加 CI 检查成对存在 |
| 线上旧版本与当前工作区不同步 | 本计划只基于当前 `docs/`；上线前确认 GitHub Pages 实际发布源，部署时另建检查清单 |

## 9. 参考

- [mkdocs-static-i18n — Choosing the docs structure](https://ultrabug.github.io/mkdocs-static-i18n/setup/choosing-the-structure/)
- [mkdocs-static-i18n — Setting up languages](https://ultrabug.github.io/mkdocs-static-i18n/setup/setting-up-languages/)
- [mkdocs-static-i18n — Localizing navigation](https://ultrabug.github.io/mkdocs-static-i18n/setup/localizing-navigation/)
- [mkdocs-static-i18n — Setting up mkdocs-material](https://ultrabug.github.io/mkdocs-static-i18n/setup/setting-up-material/)
- [mkdocs-static-i18n — Translating content](https://ultrabug.github.io/mkdocs-static-i18n/setup/translating-content/)
