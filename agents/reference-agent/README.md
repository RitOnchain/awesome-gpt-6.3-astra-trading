<!-- nav -->
**[🏠 Home](../../README.md)** · **[🚀 Start here](../../docs/start-here.md)** · **[🧩 Skills](../../skills/README.md)** · **[💬 Prompts](../../prompts/README.md)** · **[🔌 MCP](../../mcp/README.md)** · **[🤖 Agents](../../agents/README.md)** · **[🧰 Free tools](../../resources/README.md)** · **[🧮 Quant math](../../docs/quant-math.md)** · **[🛡️ Safety](../../SAFETY.md)**
<!-- /nav -->

# Reference agent (paper by default)

A small, readable trading agent you can run in an afternoon. **The model proposes, code disposes.**

```
[Scheduler] → [Data: yfinance / MCP] → [Astra + skill] → [Signal JSON]
      → [risk.py: hard limits in code] → [You approve] → [Paper broker]
      → [journal.jsonl] → [Weekly review by Astra]
```

| File | What it does |
|---|---|
| [`agent.py`](agent.py) | Loop over a watchlist: bars → Astra with the [`trade-plan-builder`](../../skills/trade-plan-builder/SKILL.md) skill → strict JSON → risk check → approval → order |
| [`schema.py`](schema.py) | The `trade_signal` JSON schema (strict structured output) |
| [`risk.py`](risk.py) | Deterministic limits: allowlist, size by % risk, daily loss stop, max positions, kill switch. Tested in [`tests/test_risk.py`](../../tests/test_risk.py) |
| [`tools.py`](tools.py) | Data and Alpaca execution. Paper unless `ALLOW_LIVE=1` **and** you type `LIVE` |
| [`journal.py`](journal.py) | Append-only JSONL log of every signal, decision and order |
| [`limits.yaml`](limits.yaml) | A fuller set of limits to copy into your own agent |

## Run it

```bash
pip install openai yfinance alpaca-py
export OPENAI_API_KEY=... ALPACA_API_KEY=... ALPACA_SECRET_KEY=...   # Alpaca PAPER keys
cd agents/reference-agent && python agent.py SPY QQQ NVDA
```

- Stop everything: `touch /tmp/KILL_TRADING` (delete the file to resume).
- Every order asks you first. Nothing is sent if you press Enter.
- The model can't change its own limits: they live in code, not in the prompt.

## Weekly review

Feed `journal.jsonl`, your fills and your rules into the [trade review prompts](../../prompts/09-journaling-and-review.md) at `xhigh` effort. Save the report as markdown. Change rules by hand; never let the agent edit its own limits.

## Multi-agent variant

Split the work into roles, each an Astra call with its own skill file: market analyst, fundamentals analyst, news and sentiment analyst, bull researcher, bear researcher, trader, risk manager and portfolio manager. Keep the risk manager as code plus an LLM explanation, and let the portfolio manager make the final proposal for your approval. Frameworks: OpenAI Agents SDK, LangGraph, CrewAI, AutoGen/AG2 (see [agents](../README.md)).

> Education only, not financial advice. Read [SAFETY.md](../../SAFETY.md) before connecting any broker.

<!-- footer -->

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../../README.md)** · **[🚀 Start here](../../docs/start-here.md)** · **[🧩 Skills](../../skills/README.md)** · **[💬 Prompts](../../prompts/README.md)** · **[🔌 MCP](../../mcp/README.md)** · **[🤖 Agents](../../agents/README.md)** · **[🧰 Free tools](../../resources/README.md)** · **[🧮 Quant math](../../docs/quant-math.md)** · **[🛡️ Safety](../../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
<!-- /footer -->
