# AGENTS.md

This file is the global index for coding agents working in this repository. DeepSeek Harness (DSH) loads it automatically as workspace instructions; other agents use it too. Harness-specific files and how to activate them are listed under [Harness index](#harness-index); the bilingual site conventions are under [Internationalization](#internationalization-i18n).

## Commands

- `pip install -r requirements.txt` — Install the pinned docs toolchain (MkDocs, Material, static-i18n)
- `mkdocs serve` — Start dev server at http://127.0.0.1:8000 (Chinese at `/`, English at `/en/`)
- `mkdocs build --strict` — Build the static site; add `--site-dir <dir>` if you do not want to overwrite the tracked `site/` directory
- `python scripts/check_i18n.py` — Check bilingual page pairs, leftover Chinese in English prose, placeholders and local links
- `mkdocs gh-deploy` — Deploy to the `gh-pages` branch (only when the user explicitly confirms)

## Dependencies

- Pinned in `requirements.txt`: `mkdocs==1.6.1`, `mkdocs-material==9.7.6`, `mkdocs-static-i18n==1.3.1`
- Python 3.14.3 is the version used for the i18n migration.
- Material `font: false` is intentional: the site uses system fonts and avoids external font requests.

## Architecture

- **`mkdocs.yml`** — Site configuration: bilingual nav, Material theme, `site_url` (GitHub Pages project sub-path), GA4, i18n plugin, extra CSS/JS and Markdown extensions. `theme.language` and `site_name` are reconfigured per locale by the i18n plugin.
- **`docs/`** — Source Markdown for the site. Every public page has a Chinese default file (no suffix) and an English file (`*.en.md`):
  - `index.md` / `index.en.md` — Homepage (个人简介 / About)
  - `resume.md` / `resume.en.md` — Résumé
  - `portfolio/index.md` / `portfolio/index.en.md` — Portfolio overview
  - `portfolio/文档架构/im.md` / `im.en.md` — Installation guide
  - `portfolio/文档架构/um.md` / `um.en.md` — User manual (Voice Private Call)
  - `portfolio/how-to-guide.md` / `how-to-guide.en.md` — User manual optimization example
  - `portfolio/madcap-flare-operation-guide.md` / `.en.md` — MadCap Flare guide
  - `notes/markdown-syntax-basic.md` / `.en.md`, `markdown-syntax-extended.md` / `.en.md` — Markdown notes
  - `notes/mkdocs-faq.md` / `.en.md`, `notes/rest-vs-rpc-api.md` / `.en.md` — MkDocs FAQ and API notes
  - `stylesheets/custom.css` — Custom CSS (primary green `#556B2F`, alerts, typography)
  - `javascripts/i18n-preference.js` — Stores the language choice (`localStorage` key `site-language`) and redirects returning English readers from the site root to `/en/`
  - Legacy redirect stubs (meta refresh): `resume-en/index.html`, `portfolio/文档架构/{UM-ZH,UM-EN,IM-ZH,IM-EN}/index.html`, `portfolio/installation-guide/index.html`
  - `images/`, `portfolio/media/`, `notes/notes-images/` — Images used by docs
- **`scripts/check_i18n.py`** — Standard-library i18n/link checker; run it before committing content changes.
- **`requirements.txt`** — Reproducible docs dependencies.
- **`workspace/`** — Planning and migration material, not part of the MkDocs site: `workspace/docs/i18n-plan.md`, `workspace/docs/tasks/`, `workspace/i18n-baseline/`, and `workspace/archive/` (old `installation-guide.md` draft and `docs/README.md`).
- **`site/`** — Previously generated output, still tracked in git; `mkdocs build` can regenerate it, but prefer `--site-dir` for verification so diffs stay focused.
- **`cinder/`** — Old Cinder theme assets; the active theme is Material.
- **`source/`** — Source materials: Word/PowerPoint documents and extracted media.
- **`basics-bold.litcoffee`** — Standalone Literate CoffeeScript snippet (not part of the MkDocs site).
- **`mkdocs-notes.md`** — Scratch notes about MkDocs.
- **`.dsh/`** — DeepSeek Harness configuration and tools (see [Harness index](#harness-index)).
- **`.claude/`** — Legacy Claude Code configuration, kept unchanged for Claude Code compatibility.

## Internationalization (i18n)

- **Locales:** Simplified Chinese (`zh`) is the default and is built at `/`; English (`en`) is built at `/en/`. `site_url` is `https://jiaying-gh.github.io/markdown-notes/`; keep the `/markdown-notes/` sub-path so language links and SEO alternates work on GitHub Pages project pages.
- **Files:** default Chinese pages are unsuffixed (`resume.md`); English copies use the same path plus `.en.md` (`resume.en.md`). Do not invent a `/zh/` prefix for Chinese. `docs/portfolio/文档架构/` keeps its Chinese directory name; canonical page file names are `im.md` and `um.md`.
- **Edit both languages:** every content change must update the Chinese default file and its `.en.md` counterpart in the same commit. `fallback_to_default: false` is intentional: a missing English page is a build failure, not a silent Chinese fallback. Verify with `python scripts/check_i18n.py`.
- **Translate:** headings, prose, table cells, link text, image alt text/captions, admonition text. Do not translate code blocks, commands, paths, URLs or proper names such as MkDocs, Markdown, MadCap Flare, DITA, REST, RPC, API.
- **Links in content:** use locale-neutral relative paths such as `[Resume](./resume.md)`; never write `.en.md` or a `/en/` prefix in Markdown links. Images may have localized variants (`image.en.png`) referenced without the language suffix.
- **Language switcher:** `mkdocs-static-i18n` with `reconfigure_material: true` builds per-page alternates and the Material header selector. `docs/javascripts/i18n-preference.js` remembers the choice; the first visit to `/` remains Chinese. Do not enable Material `navigation.instant` (incompatible with the switcher).
- **Navigation:** one Chinese `nav` skeleton in `mkdocs.yml`; English labels come from `nav_translations`. Language variants must not appear as separate nav entries.
- **Search/SEO:** the plugin builds one multi-language search index; `i18n-preference.js` hides result groups that link to the other locale so search stays in the current page language. Verify Chinese and English keywords separately, plus `<html lang>`, `hreflang` alternates, canonical URLs and `sitemap.xml`, after structural changes.
- **Redirects:** old language-specific URLs are kept as static HTML meta-refresh stubs; when adding a renamed page, add/update redirect stubs and validate them with `mkdocs serve`.
- Plan and task history: `workspace/docs/i18n-plan.md` and `workspace/docs/tasks/README.md` (not part of the public site).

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
- `site/` is generated output and is currently tracked by git; regenerate it with `mkdocs build` or a `--site-dir` path.
- Project pages site deployed via GitHub Pages (`gh-pages` branch).
- Author: Jiaying (<sisuzanel@163.com>).
