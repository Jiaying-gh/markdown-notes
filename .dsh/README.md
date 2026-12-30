# .dsh — DeepSeek Harness 项目配置

这是本仓库的 DeepSeek Harness（DSH）配置目录，对应原 `.claude/`。仓库的全局索引是根目录的 [AGENTS.md](../AGENTS.md)，DSH 会自动把它作为 workspace instructions 加载。本目录的 MCP 配置不是全局自动生效的，激活步骤见下文。

## 文件

| 文件 | 作用 |
| --- | --- |
| `package.json` | 配置型 DSH bundle 清单；`dsh.bundle.patch` 指向 `cordis.patch.yml` |
| `cordis.patch.yml` | 插入 `@deepseek-ai/dsh-mcp-client`（stdio）连接本地邮件 MCP 服务器 |
| `mail_server.py` | MCP 邮件服务器（纯 Python 标准库，JSON-RPC over stdio） |
| `daily_digest.py` | 抓取技术写作内容并发送日报邮件 |
| `README.md` | 本说明 |

## 启用邮件 MCP 服务器

DSH 不会从项目目录自动加载 MCP 配置。把本目录作为本地插件包安装后生效（配置型 bundle，`package.json` 的 `dsh.bundle.patch` 已声明）：

1. 打开 DSH Desktop → **Plugins** → **Add plugin** → 选择本目录（`...\Github 作品集_Markdown 语法\.dsh`）。
2. 新建会话，确认工具列表中出现 `mcp__mail-server__send_email`（服务器名 `mail-server`，原工具名 `send_email`）。
3. 卸载该插件即可停用。

也可以在 `plugin_manager` 工具中调用 `install_bundle`，`target` 传本目录的绝对路径。

`cordis.patch.yml` 中的 `command`、`args`、`cwd` 是本机绝对路径（原 `.claude/settings.json` 也使用了绝对路径 `D:/学习软件/python.exe`）。移动仓库或更换 Python 位置后需要同步修改。

## 从 `.claude/` 迁移的对应关系

| 原 `.claude` | DSH 对应物 |
| --- | --- |
| `settings.json` → `mcpServers.mail-server` | `cordis.patch.yml` → `@deepseek-ai/dsh-mcp-client`（`serverName: mail-server`） |
| `settings.local.json` → `permissions.allow` | 无项目级等价物；DSH 权限由会话级 preset（`workspace-write` / `danger-full-access`）和 approval policy 控制。该白名单未迁移，DSH 也不会读取 Claude 的 `settings*.json` |
| `mail_server.py` | `mail_server.py`（原样复制） |
| `daily_digest.py` | `daily_digest.py`（页脚 `由 Claude Code 自动生成` 改为 `由 DeepSeek Harness 自动生成`） |

`.claude/` 目录保留原样，供 Claude Code 继续使用；DSH 的指令来自 `AGENTS.md`（`CLAUDE.md` 只是指向它的兼容入口），工具配置来自 `.dsh/`。

## 每日日报

手动运行：

```powershell
& 'D:\学习软件\python.exe' '.dsh\daily_digest.py'
```

原 Windows 计划任务 `TechWritingDigest` 的动作目前仍指向 `.claude\daily_digest.py`，本次迁移没有修改系统计划任务。若要改为运行 `.dsh` 版本，可在“任务计划程序”中把参数改为 `...\.dsh\daily_digest.py`。

## 原有问题（迁移时未改动逻辑）

- `mail_server.py` 的 `send_email()` 使用了 `SMTP_CONFIG`，但当前文件没有定义它（Git 历史中曾定义，后在 `45fed6e Update mail_server.py` 被删除）。MCP 的 `initialize` / `tools/list` 握手仍可工作，但调用 `send_email` 会抛 `NameError`。
- `daily_digest.py` 把 SMTP 授权码直接写在源码里。建议改成环境变量或 DSH credential，并轮换该授权码。
