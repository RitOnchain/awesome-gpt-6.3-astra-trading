<!-- nav -->
**[🏠 Home](README.md)** · **[🚀 Start here](docs/start-here.md)** · **[🧩 Skills](skills/README.md)** · **[💬 Prompts](prompts/README.md)** · **[🔌 MCP](mcp/README.md)** · **[🤖 Agents](agents/README.md)** · **[🧰 Free tools](resources/README.md)** · **[🧮 Quant math](docs/quant-math.md)** · **[🛡️ Safety](SAFETY.md)**
<!-- /nav -->

# Contributing

Thanks for helping traders use GPT-6.3 Astra safely. Small, checked additions beat long lists.

## The rule: free and working

An entry gets in only if **all** of these are true:

- **It works today.** The link opens, the repo is not archived, the package installs.
- **It is free**: open source, a free tier, or a paper/testnet account. Say which in the `free` field.
- **It helps with AI-assisted trading or research.** Off-topic tools are removed.
- **No paid signal groups, "guaranteed returns", copy-trading funnels, pump groups or anything that looks like a scam.**
- **Plain description.** One sentence, no hype, no star emojis, no "best ever".

## How to add or fix an entry

1. Edit the right file in [`data/`](data):
   - `directory.json`: MCP servers, agents and open-source tools (find the page and group, append a row)
   - `services.json`: hosted services with a free tier
   - `prompts.json` / `skills.json` and `skills/<name>/SKILL.md`: prompts and skills
   - `from-x.json`: notable posts on X (neutral topic, link only)
2. Build and check:
   ```bash
   python scripts/validate.py && python scripts/build.py && python scripts/build.py --check
   python -m pytest -q tests        # if you touched examples/ or agents/
   ```
3. Open a PR with a one-line reason.

Never edit generated pages by hand (`README*.md`, `mcp/*.md`, `resources/*.md`, `prompts/*.md`, `agents/README.md`, `skills/README.md`): `build.py` overwrites them. Edit `README.template.md` or `data/` instead.

## Prompts and skills

- Original work only. Don't paste prompts from paid courses or other repos.
- Never ask the model to recall live prices: tell it to use tools, files or the code interpreter, and to cite source + timestamp.
- Give a recommended `effort` (`low` · `medium` · `high` · `xhigh` · `max`).
- Anything that can place an order must default to **paper** and ask a human first.

## Code

- Paper by default. Live trading needs `ALLOW_LIVE=1` **and** a manual confirmation.
- Risk limits live in code, never in a prompt.
- No API keys in the repo. Use environment variables.

## Links

A weekly job ([checks.yml](.github/workflows/checks.yml)) runs [lychee](https://github.com/lycheeverse/lychee) over every page. If you see a dead link, [open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose) or remove the row in a PR.

<!-- footer -->

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](README.md)** · **[🚀 Start here](docs/start-here.md)** · **[🧩 Skills](skills/README.md)** · **[💬 Prompts](prompts/README.md)** · **[🔌 MCP](mcp/README.md)** · **[🤖 Agents](agents/README.md)** · **[🧰 Free tools](resources/README.md)** · **[🧮 Quant math](docs/quant-math.md)** · **[🛡️ Safety](SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
<!-- /footer -->
