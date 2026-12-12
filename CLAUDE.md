# CLAUDE.md

This repo is **Awesome GPT-6.3 Astra Trading**: skills, prompts, MCP servers, agents and free tools for trading with OpenAI's GPT-6.3 Astra, by @RitOnchain. Sister repos: RitOnchain/awesome-claude-trading, RitOnchain/awesome-free-ai-apis.

## How it is built

- `data/*.json` is the source of truth. `scripts/build.py` generates README.md (from README.template.md), `mcp/*.md`, `resources/*.md`, `prompts/*.md`, `agents/README.md` and `skills/README.md`.
- Never edit generated files by hand. Edit `data/` or `README.template.md`, then run:
  ```bash
  python scripts/validate.py && python scripts/build.py && python scripts/build.py --check && python -m pytest -q tests
  ```
- Hand-written: `docs/`, `skills/*/SKILL.md`, `examples/`, `agents/reference-agent/`, root files. Their `<!-- nav -->` / `<!-- footer -->` blocks are refreshed by build.py.
- `README.ja.md`, `README.zh-CN.md` and `README.es.md` are built from the English template plus `data/i18n.json`. If you change English text in the template, update the matching pair (the build fails until you do).
- `scripts/banner.py` redraws the banners and social preview from the live counts.

## Rules

- Only list things that are free and work today. No paid signal groups, guaranteed-return products or scams.
- Facts about GPT-6.3 Astra come from OpenAI's own pages (docs/astra-facts.md lists them with the date checked).
- Code is paper by default; live needs `ALLOW_LIVE=1` plus a human confirmation. Risk limits live in code.
- Plain English, short sentences, no hype. Not financial advice.
