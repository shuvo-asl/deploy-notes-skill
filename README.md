# deploy-notes — Agent Skill

Turn a developer's rough deployment notes (`.docx` with bullet points and screenshots) into polished release notes for your operations and testing team — automatically, with a consistent format every release.

**Two outputs per run:**

1. **Formatted Word document** — cover block, summary table, color-coded badges (New Feature / Enhancement / Bug Fix), plain-language descriptions, "What this means for you" callouts, and the screenshots placed with each item.
2. **Plain-text markdown version** — the same items as numbered points without images, ready to paste into chat or a notes app.

Written for a **non-technical audience**: the skill rewrites developer shorthand into plain language and explains what to test.

## Install

```bash
npx skills add shuvo-asl/deploy-notes-skill
```

Or copy the `deploy-notes/` folder into your skills directory (e.g. `~/.claude/skills/` for Claude Code).

## Prerequisites

- `pandoc` — text extraction from .docx (`brew install pandoc`)
- Python 3 with **Pillow** — image dimension detection (`pip install Pillow` or `brew install pillow`)
- Node.js + the [`docx`](https://www.npmjs.com/package/docx) npm package — Word document generation (installed on demand by the skill)

## Usage

1. Write your raw notes as a `.docx`: one top-level bullet per item, sub-bullets for detail, screenshots pasted inline under the item they illustrate.
2. In your agent session, invoke the skill (e.g. `/deploy-notes`) and point it at the raw file.
3. Review the generated `Release_Notes_{date}.docx` in `outputs/` and copy the markdown version from the chat response.

## Customize

Open [`deploy-notes/SKILL.md`](deploy-notes/SKILL.md) and see **section 0**:

- Set `{COMPANY_NAME}` for the page header
- Swap `BRAND_BLUE` / `LIGHT_BLUE_BG` for your brand colors

Everything else (badge colors, layout, tone) works out of the box.

## What's inside

```
deploy-notes/
├── SKILL.md              # the full recipe: parsing, classification, layout spec, edge cases
└── scripts/
    ├── unpack.py         # extracts embedded images from the .docx
    └── validate.py       # integrity + XML well-formedness check on generated files
```

The bundled scripts use only the Python standard library.

## License

[MIT](LICENSE)
