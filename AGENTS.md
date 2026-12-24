# AGENTS.md

This file is the global index for coding agents working in this repository. DeepSeek Harness (DSH) loads it automatically as workspace instructions; other agents use it too. Harness-specific files and how to activate them are listed under [Harness index](#harness-index).

## Commands

- `mkdocs serve` — Start dev server with live reload at http://127.0.0.1:8000
- `mkdocs build` — Build static site into `site/` directory
- `mkdocs gh-deploy` — Deploy built site to `gh-pages` branch on GitHub

## Dependencies

- Python packages: `mkdocs` (v1.6.1), `mkdocs-material` (v9.7.6)
- No `requirements.txt` exists — install with `pip install mkdocs mkdocs-material`

## Architecture

- **`mkdocs.yml`** — Site configuration: nav, theme, analytics, extra CSS, and Markdown extensions
- **`docs/`** — Source markdown files that make up the site content
  - `index.md` — Homepage (个人简介)
  - `resume.md`, `resume-en.md` — Chinese and English résumé pages
  - `portfolio/index.md` — Portfolio landing page
  - `portfolio/文档架构/` — Installation and user manuals (`IM-ZH.md`, `UM-ZH.md`, `UM-EN.md`; `IM-EN.md` exists but is not in `nav`)
  - `portfolio/how-to-guide.md`, `portfolio/installation-guide.md`, `portfolio/madcap-flare-operation-guide.md` — Portfolio guides
  - `notes/` — Markdown tutorials, MkDocs FAQ, REST vs RPC API notes
  - `stylesheets/custom.css` — Custom CSS for admonitions/alerts and typography
  - `images/`, `portfolio/media/`, `notes/notes-images/` — Images used in docs
  - `README.md` — Short project note
- **`site/`** — Generated output from `mkdocs build`; currently tracked in git
- **`cinder/`** — Cinder MkDocs theme assets (the active theme in `mkdocs.yml` is `mkdocs`)
- **`source/`** — Source materials: Word/PowerPoint documents and extracted media
- **`basics-bold.litcoffee`** — Standalone Literate CoffeeScript snippet (not part of the MkDocs site)
- **`mkdocs-notes.md`** — Scratch notes about MkDocs
- **`.dsh/`** — DeepSeek Harness configuration and tools (see [Harness index](#harness-index))
- **`.claude/`** — Legacy Claude Code configuration, kept unchanged for Claude Code compatibility

## Markdown Extensions Enabled

- Admonitions (`!!!note`, `!!!example`, `!!!tip`)
- Tables, fenced code blocks with syntax highlighting
- Strikethrough/subscript (`pymdownx.tilde`)
- Superscript (`pymdownx.caret`)
- Highlight (`pymdownx.mark`)
- Task lists with custom checkboxes
- Emoji via Twemoji (`pymdownx.emoji`)
- Definition lists (`def_list`)
- Table of contents (`toc`, depth 3)

## Harness index

DSH reads this `AGENTS.md` automatically. It also loads `CLAUDE.md`, so `CLAUDE.md` is kept only as a pointer to this file; do not keep a divergent copy of the instructions there.

| Path | Purpose |
| --- | --- |
| `AGENTS.md` | This global index and repository guidance |
| `.dsh/README.md` | DSH harness guide: activation, migration notes, known issues |
| `.dsh/package.json` | Declares `.dsh/` as a local configuration-only DSH bundle |
| `.dsh/cordis.patch.yml` | DSH loader patch that adds the `mail-server` MCP client (stdio) |
| `.dsh/mail_server.py` | MCP stdio email server exposing `send_email` |
| `.dsh/daily_digest.py` | Technical-writing daily digest collector and mailer |
| `.claude/` | Legacy Claude Code harness; not used by DSH |

DSH does not automatically read MCP servers from a project directory. To enable the mail server, install `.dsh/` as a local bundle in DSH (**Plugins → Add plugin**, choose `.dsh/`), or combine its `cordis.patch.yml` insert into your DSH profile. After activating it in a fresh session, the mail tool appears as `mcp__mail-server__send_email`. See `.dsh/README.md` for details and caveats.

Run the digest manually with:

```powershell
& 'D:\学习软件\python.exe' '.dsh\daily_digest.py'
```

## Notes

- `.gitignore` exists and ignores `.claude/*` and `.vscode/*` (the existing `.claude` files are already tracked). `.dsh/` is meant to be versioned.
- `site/` is generated output and is currently tracked by git; regenerate it with `mkdocs build`.
- Project pages site deployed via GitHub Pages (`gh-pages` branch)
- Author: Jiaying (<sisuzanel@163.com>)
