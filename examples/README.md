<!-- nav -->
**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**
<!-- /nav -->

# Examples

Runnable code for GPT-6.3 Astra. Set `OPENAI_API_KEY` first. Everything that touches a broker is **paper by default**.

## Python

```bash
pip install openai yfinance numpy pandas scipy
```

| File | What it shows |
|---|---|
| [01_hello_astra.py](python/01_hello_astra.py) | First call with the Responses API and a trading developer message |
| [02_reasoning_effort.py](python/02_reasoning_effort.py) | Same question at `low` / `medium` / `high`: compare answers, tokens and time |
| [03_chart_image.py](python/03_chart_image.py) | Read a chart screenshot with vision |
| [04_long_context_10k.py](python/04_long_context_10k.py) | A full 10-K plus call transcripts in one request, with a warning above 272K tokens |
| [05_ohlcv_years.py](python/05_ohlcv_years.py) | Years of daily bars; indicators computed in the code interpreter |
| [06_mcp_alpaca_paper.py](python/06_mcp_alpaca_paper.py) | Remote MCP server with order tools behind approval |
| [07_structured_signal.py](python/07_structured_signal.py) | One trade idea as strict JSON, ready for the risk layer |
| [quant_math.py](python/quant_math.py) | Every formula from [quant math](../docs/quant-math.md), tested in [`tests/`](../tests) |

## TypeScript

```bash
cd examples/typescript && npm i
node hello.mjs
node levels.mjs bars.csv
```

## cURL

[`curl/hello.sh`](curl/hello.sh): one request, no SDK.

## Computer use (paper only)

[`computer-use/tradingview_paper.py`](computer-use/tradingview_paper.py) lets Astra drive a TradingView chart in a browser you can watch. It stops if the page leaves the allowlist. Read [safety_allowlist.md](computer-use/safety_allowlist.md) first.

## Agent

The full loop (signal → risk check → approval → paper order → journal) is in [agents/reference-agent](../agents/reference-agent/README.md).

<!-- footer -->

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
<!-- /footer -->
