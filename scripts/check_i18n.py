#!/usr/bin/env python3
"""Validate that the MkDocs site is genuinely bilingual.

Checks:
  * shared pages have both a default Chinese file and an English ``*.en.md``;
  * Chinese-only portfolio pages exist only in Chinese; English-only portfolio
    pages exist only in English;
  * no unexpected Markdown pages exist;
  * English prose contains no leftover Chinese (after removing Markdown link targets
    and code blocks);
  * translation placeholder markers are absent;
  * local Markdown links and images point to existing files.

Run from anywhere: ``python scripts/check_i18n.py``.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

# Logical pages that exist in both languages (without the .md / .en.md suffix).
EXPECTED_PAIRS = {
    "index",
    "illustrations",
    "resume/resume",
    "notes/markdown-syntax-basic",
    "notes/markdown-syntax-extended",
    "notes/mkdocs-faq",
    "notes/rest-vs-rpc-api",
}

# Portfolio documents that intentionally exist in one language only.
EXPECTED_ZH_ONLY = {
    "portfolio/im",
    "portfolio/madcap flare-operation-guide",
    "portfolio/madcap-flare-operation-guide-pdf",
}
EXPECTED_EN_ONLY = {
    "portfolio/app-um",
    "portfolio/radio-um",
    "portfolio/repeater-um",
    "portfolio/web client-UM",
}
EXPECTED_PAGES = EXPECTED_PAIRS | EXPECTED_ZH_ONLY | EXPECTED_EN_ONLY

# Chinese names that may legitimately appear in English prose.
CJK_ALLOWED = {"李佳盈"}

errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def collect_pairs() -> dict[str, tuple[Path, Path]]:
    """Map logical page id -> (default file, English file)."""
    bases: set[tuple[Path, str]] = set()
    for page in DOCS.rglob("*.md"):
        if page.name.endswith(".en.md"):
            bases.add((page.parent, page.name[: -len(".en.md")]))
        else:
            bases.add((page.parent, page.stem))

    pairs: dict[str, tuple[Path, Path]] = {}
    for parent, base in bases:
        zh = parent / f"{base}.md"
        en = parent / f"{base}.en.md"
        page_id = (parent / base).relative_to(DOCS).as_posix()
        pairs[page_id] = (zh, en)
    return pairs


ANCHOR_OR_SCHEME = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//|/)")
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)\n]+)\)")
REFERENCE_DEF = re.compile(r"^\[[^\]]+\]:\s*(\S+)", re.M)
CODE_FENCE = re.compile(r"```.*?```|~~~.*?~~~", re.S)
INLINE_CODE = re.compile(r"`[^`\n]+`")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
PLACEHOLDER = re.compile(r"(待翻译|翻译中|TRANSLATION PENDING|i18n[-_ ]placeholder)", re.I)
ASSET_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".avif"}


def visible_prose(text: str) -> str:
    """Remove code, comments and link destinations before checking for Chinese."""
    text = CODE_FENCE.sub("", text)
    text = HTML_COMMENT.sub("", text)
    text = INLINE_CODE.sub("", text)
    # Keep the visible link label but drop the target path.
    text = re.sub(r"!?\[([^\]]*)\]\([^)\n]+\)", r"\1", text)
    # Link reference definitions: [id]: path
    text = re.sub(r"^\[[^\]]+\]:\s+\S+.*$", "", text, flags=re.M)
    for allowed in CJK_ALLOWED:
        text = text.replace(allowed, "")
    return text


def check_links(page: Path, text: str) -> None:
    for match in MARKDOWN_LINK.finditer(text):
        raw = match.group(1).strip()
        # Drop an optional Markdown title: path "title"
        if raw.startswith("<") and ">" in raw:
            target = raw[1 : raw.index(">")]
        else:
            target = raw.split()[0] if raw.split() else ""
        target = target.strip()
        if not target or target.startswith("#") or ANCHOR_OR_SCHEME.match(target):
            continue
        path_part = unquote(target.split("#", 1)[0])
        if not path_part:
            continue
        resolved = (page.parent / path_part).resolve()
        if not resolved.exists():
            fail(f"{relative(page)}: broken local link/image -> {target}")


def check_english_assets(page: Path, text: str) -> None:
    """With fallback_to_default off, image assets used by English need .en copies."""
    raw_targets = [match.group(1) for match in MARKDOWN_LINK.finditer(text)]
    raw_targets += [match.group(1) for match in REFERENCE_DEF.finditer(text)]
    for raw in raw_targets:
        raw = raw.strip()
        target = raw[1 : raw.index(">")] if raw.startswith("<") and ">" in raw else raw.split()[0]
        if not target or target.startswith("#") or ANCHOR_OR_SCHEME.match(target):
            continue
        path_part = unquote(target.split("#", 1)[0])
        resolved = (page.parent / path_part).resolve()
        if resolved.suffix.lower() not in ASSET_SUFFIXES or not resolved.exists():
            continue
        localized = resolved.with_name(f"{resolved.stem}.en{resolved.suffix}")
        if not localized.exists():
            fail(
                f"{relative(page)}: English image asset missing -> {relative(localized)} "
                f"(referenced as {target})"
            )


def main() -> int:
    pairs = collect_pairs()

    for page_id in sorted(EXPECTED_PAGES):
        if page_id not in pairs:
            fail(f"missing expected page: {page_id}.md or {page_id}.en.md")

    for page_id in sorted(set(pairs) - EXPECTED_PAGES):
        fail(
            f"unexpected Markdown page pair (not in EXPECTED_PAGES): {page_id} "
            f"[{relative(pairs[page_id][0])}, {relative(pairs[page_id][1])}]"
        )

    en_pages: list[Path] = []
    zh_pages: list[Path] = []

    for page_id in sorted(EXPECTED_PAIRS & set(pairs)):
        zh, en = pairs[page_id]
        zh_pages.append(zh)
        en_pages.append(en)
        for path, label in ((zh, "Chinese/default"), (en, "English")):
            if not path.exists():
                fail(f"missing {label} file: {relative(path)}")
            elif not path.read_text(encoding="utf-8").strip():
                fail(f"empty {label} file: {relative(path)}")

    for page_id in sorted(EXPECTED_ZH_ONLY & set(pairs)):
        zh, en = pairs[page_id]
        zh_pages.append(zh)
        if not zh.exists() or not zh.read_text(encoding="utf-8").strip():
            fail(f"missing Chinese-only page: {relative(zh)}")
        if en.exists():
            fail(f"unexpected English counterpart for Chinese-only page: {relative(en)}")

    for page_id in sorted(EXPECTED_EN_ONLY & set(pairs)):
        zh, en = pairs[page_id]
        en_pages.append(en)
        if not en.exists() or not en.read_text(encoding="utf-8").strip():
            fail(f"missing English-only page: {relative(en)}")
        if zh.exists():
            fail(f"unexpected Chinese counterpart for English-only page: {relative(zh)}")

    for en in en_pages:
        if not en.exists():
            continue
        text = en.read_text(encoding="utf-8")
        leftovers = sorted(set(CJK.findall(visible_prose(text))))
        if leftovers:
            fail(
                f"{relative(en)}: leftover Chinese characters in English prose: "
                + "".join(leftovers)
            )
        if PLACEHOLDER.search(text):
            fail(f"{relative(en)}: contains a translation placeholder")
        check_english_assets(en, text)

    for zh in zh_pages:
        if zh.exists() and PLACEHOLDER.search(zh.read_text(encoding="utf-8")):
            fail(f"{relative(zh)}: contains a translation placeholder")

    for page in sorted(DOCS.rglob("*.md")):
        check_links(page, page.read_text(encoding="utf-8"))

    config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    if not re.search(r"^\s*fallback_to_default:\s*false\s*(?:#.*)?$", config, re.M):
        fail("mkdocs.yml: fallback_to_default must be set to false")

    if errors:
        print(f"i18n check FAILED ({len(errors)} issue(s)):")
        for error in errors:
            print(f"  - {error}")
        return 1

    print(
        "i18n check PASSED: "
        f"{len(EXPECTED_PAIRS)} bilingual pairs, "
        f"{len(EXPECTED_ZH_ONLY)} Chinese-only pages, "
        f"{len(EXPECTED_EN_ONLY)} English-only pages."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
