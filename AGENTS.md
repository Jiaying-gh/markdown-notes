# AGENTS.md

This file is the global index for coding agents working in this repository. The site is a bilingual MkDocs site: Simplified Chinese is the default locale and English is available at `/en/`. Harness-specific files are listed under [Harness index](#harness-index).

## Commands

- `pip install -r requirements.txt` — Install the pinned docs toolchain (MkDocs, Material, static-i18n)
- `mkdocs serve` — Start dev server at http://127.0.0.1:8000 (the site is served under `/markdown-notes/`)
- `mkdocs build` — Regenerate the static site in `site/`
- `python scripts/check_i18n.py` — Check bilingual pairs, language-specific portfolio pages, leftover Chinese in English prose and local links
- `mkdocs gh-deploy` — Deploy to `gh-pages` (only when the user explicitly confirms)

## Dependencies

- Pinned in `requirements.txt`: `mkdocs==1.6.1`, `mkdocs-material==9.7.6`, `mkdocs-static-i18n==1.3.1`
- Python 3.14.3 is currently used for the build.
- Material `font: false` is intentional: the site uses system fonts and avoids external font requests.

## Architecture

- **`mkdocs.yml`** — Site configuration: Chinese `nav` as the base navigation, Material theme, GA4, `site_url` (GitHub Pages project sub-path), i18n plugin, search languages, extra CSS/JS and Markdown extensions. The English locale has its own `nav` because the portfolio contents differ by language.
- **`docs/`** — Source Markdown for the site:
  - `index.md` / `index.en.md` — 个人简介 / About homepage
  - `illustrations.md` / `illustrations.en.md` — 文档插图 / Document Illustrations page, showing `images/visio.png`
  - `portfolio/im.md`, `portfolio/madcap flare-operation-guide.md`, `portfolio/madcap-flare-operation-guide-pdf.md` — Chinese-only portfolio documents; they appear only in Chinese mode. The PDF page links to `portfolio/Madcap Flare-操作指南.pdf` with descriptive clickable text.
  - `portfolio/app-um.en.md`, `portfolio/radio-um.en.md`, `portfolio/repeater-um.en.md`, `portfolio/web client-UM.en.md` — English-only portfolio documents; they appear only in English mode (the last filename contains a space)
  - `resume/resume.md` / `resume/resume.en.md` — Chinese / English résumé
  - `notes/markdown-syntax-basic.md` / `.en.md`, `notes/markdown-syntax-extended.md` / `.en.md`, `notes/mkdocs-faq.md` / `.en.md`, `notes/rest-vs-rpc-api.md` / `.en.md` — 学习笔记 bilingual pairs
  - `stylesheets/custom.css` — Custom CSS (primary green `#556B2F`, alerts, typography)
  - `javascripts/i18n-preference.js` — Stores the language choice (`localStorage` key `site-language`), redirects returning English readers from the site root to `/en/`, and hides search results from the other locale
  - `images/`, `portfolio/media/`, `notes/notes-images/` — Images used by docs (some English pages have `*.en.*` asset copies)
- **`scripts/check_i18n.py`** — Standard-library i18n/link checker; run it before committing content changes.
- **`site/`** — Generated static-site output, tracked in git; regenerate it with `mkdocs build` when source files or `nav` change.
- **`cinder/`** — Old Cinder theme assets; the active theme is Material.
- **`source/`** — Source materials: Word/PowerPoint documents and extracted media.
- **`basics-bold.litcoffee`** — Standalone Literate CoffeeScript snippet (not part of the MkDocs site).
- **`mkdocs-notes.md`** — Scratch notes about MkDocs.
- **`workspace/`** — Historical planning/migration material, not part of the MkDocs site. Some files there describe an earlier i18n setup whose file names and nav are outdated; do not treat those files as current requirements.
- **`.dsh/`** — DeepSeek Harness configuration and tools (see [Harness index](#harness-index)).
- **`.claude/`** — Legacy Claude Code configuration, kept unchanged for Claude Code compatibility.

## Internationalization (i18n)

- **Locales:** Simplified Chinese (`zh`) is the default and is built at `/`; English (`en`) is built at `/en/`. `site_url` is `https://jiaying-gh.github.io/markdown-notes/`; use the `/markdown-notes/` sub-path in the browser for both preview and deployment.
- **File naming:** default Chinese pages are unsuffixed (`resume/resume.md`); English counterparts use the same base name plus `.en.md` (`resume/resume.en.md`). English-only pages also use the `.en.md` suffix (`portfolio/app-um.en.md`) and are referenced in English `nav` by their base path (`portfolio/app-um.md`). Chinese-only portfolio pages (`im.md`, `madcap flare-operation-guide.md`) stay unsuffixed.
- **Navigation differs by locale:** the base `nav` is Chinese-only; the English `nav` override lists all English pages. In Chinese mode `作品集` shows `im.md`, `madcap flare-operation-guide.md` and the PDF page `madcap-flare-operation-guide-pdf.md`; in English mode `Portfolio` shows the entries currently listed in the English `nav` (Repeater and Web Client user manuals). `简历` / `Resume` shows only the current locale's resume.
- **Edit both languages:** every shared content change must update the Chinese default file and its `.en.md` counterpart in the same commit. `fallback_to_default: false` is intentional: a missing translation fails the build rather than silently showing Chinese. Verify with `python scripts/check_i18n.py`.
- **Translate:** headings, prose, table cells, link text, image alt text/captions, admonition text. Do not translate code blocks, commands, paths, URLs or proper names such as MkDocs, Markdown, MadCap Flare, DITA, REST, RPC, API.
- **Links in content:** use locale-neutral relative paths (`[Resume](./resume/resume.md)`); never write `.en.md` or `/en/` in Markdown links. For a path containing a space, use angle brackets: `[text](<madcap flare-operation-guide.md>)`.
- **Language switcher:** `mkdocs-static-i18n` with `reconfigure_material: true` builds per-page alternates and the Material header selector. `docs/javascripts/i18n-preference.js` remembers the choice and redirects returning English readers from the site root to `/en/`. Do not enable Material `navigation.instant` (incompatible with the switcher).
- **Search:** the search plugin supports `zh` and `en`, with `reconfigure_search: false` in the i18n plugin (its dedupe can remove English article entries with empty body text); the JS filters result groups by locale. Verify both languages after changing search-related code.
- **Old URLs:** the previous legacy HTML redirect stubs were removed during the reorganization. Do not recreate `.html` wrapper files; current navigation is defined only through Markdown paths in `mkdocs.yml`.
- Plan/task history lives in `workspace/docs/`; it is not part of the public site.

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

- `.gitignore` ignores `.claude/*`, `.vscode/*` and `__pycache__/`; `.dsh/` is meant to be versioned.
- `site/` is generated output and is currently tracked by git; regenerate it with `mkdocs build`.
- Project pages site deployed via GitHub Pages (`gh-pages` branch).
- Author: Jiaying (<sisuzanel@163.com>).
