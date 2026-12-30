# MkDocs FAQ

## Basic Operations

**Q: How can I display Markdown syntax directly instead of having it rendered?**

A: Wrap the content in backticks (`` ` ``, located below the Esc key).

- Single-line syntax: wrap the content in a single backtick. For example, `` `**bold**` `` displays as `**bold**` instead of bold text.
- Multi-line syntax: wrap the content in three backticks.

**Q: What should I do if MkDocs does not refresh automatically after changes?**

A: Downgrade the `click` dependency to version 8.2.1:

```
pip install click==8.2.1
```

**Q: How should I handle paths that contain spaces?**

A: Enclose the path in quotation marks so that spaces in the path do not cause parsing errors.

## Writing Syntax

**Q: Why is the `note` admonition not working?**

A: Check whether there is a space between `note` and the exclamation marks in `!!!note`. The correct Admonition syntax requires `note` to immediately follow `!!!`, with **no space in between**.

**Q: Why don't reference-style image links display?**

A: A reference-style image link cannot be placed immediately next to the line containing the alt text. The link definition must be placed at the end or in another separate location.

**Q: Why do multiple terms in a Definition List not display correctly?**

A: Add a blank line between the two terms. For example:

```markdown
term1
: definition 1

term2
: definition 2
```

**Q: What should I do if emoji do not display or appear too large?**

A: You need to enable the emoji extension. Configure the `pymdownx.emoji` extension in `mkdocs.yml` and specify Twemoji as the image source.

## Comments

**Q: How can I add a comment to Markdown that is not rendered?**

A: Use the HTML comment syntax `<!-- comment text -->`; the comment content does not appear on the final page. The keyboard shortcut is `Ctrl + /`.

## Project Structure

**Q: Where should `extra_css` files be placed?**

A: The top-level folder containing the `extra_css` files must be inside the `docs` directory; otherwise MkDocs cannot reference them. For example, `docs/styles/custom.css` is valid, whereas `styles/custom.css` (at the same level as `docs`) cannot be referenced.

## Conceptual Understanding

**Q: What is the relationship between Python, pip, and MkDocs?**

A: You can think of it this way:

- **Python** is the operating system (runtime environment)
- **pip** is the app store (package manager)
- **MkDocs** is an application installed on the system (a Python-based documentation tool)
