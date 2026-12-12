<!-- nav -->
**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**
<!-- /nav -->

# GPT-6.3 Astra: verified facts for traders

Checked on December 12, 2026 against [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) and the [GPT-6.3 Astra model page](https://developers.openai.com/api/docs/models/gpt-6.3-astra).

| Item | Value |
|---|---|
| Release | Rolling out from December 11, 2026 (ChatGPT, Codex, API) |
| API model id | gpt-6.3-astra |
| Previous generation ids | gpt-6.2-astra, gpt-6-astra |
| Context window | 1,050,000 tokens |
| Max input tokens | 922,000 |
| Max output tokens | 128,000 |
| Knowledge cutoff | May 18, 2026 (always give it live data via tools/MCP) |
| Inputs | Text, image, audio; video through the video-understanding tool (native audio/video perception is new in 6.3) |
| Output | Text |
| Reasoning effort | low, medium, high, xhigh, max (omit effort when using persistent mode) |
| Persistent mode | New in Codex and the Responses API: works on a single request for hours, sometimes more than a day (OpenAI reports 78.5% vs 67.3% at max effort on open math research problems) |
| API price (standard, ≤272k input) | $8 / 1M input, $0.40 / 1M cached input, $40 / 1M output |
| Long context price (>272k input; applies to whole request) | $16 input, $0.80 cached, $60 output per 1M |
| Cache writes | $10 / 1M (30-minute retention); $20 for 12-hour retention. Long context: $20 / $40 |
| Batch | 50% of standard (Flex is not listed for 6.3) |
| Fast mode | Supported, 2× standard price (Ultrafast not supported) |
| Tools (Responses API) | Function calling, structured outputs, web search, file search, code interpreter, hosted shell, apply patch, skills, computer use, MCP, tool search, image generation, video understanding |
| Fine-tuning | Not supported |
| ChatGPT availability | Plus, Pro, Business, Edu, Enterprise (usage limits raised 3× vs 6.2 for Plus/Pro/Business) |
| Finance benchmark | Julius DeepFinance (deal analysis): 64.7% vs 54.8% Claude Opus 5.5 and 62.0% Claude Fable 5.2 |
| Rate limits | Build 5,000 RPM / 1M TPM · Launch 10,000 / 4M · Grow 15,000 / 40M |
| Cloud | Google Cloud (`gpt-6.3-astra`) is the only provider listed on the model page |

<sub>Re-checked December 12, 2026 against the model page and launch post. Benchmarks are vendor-reported.</sub>

**Why it matters for trading**
- **1.05M context**: drop an entire 10-K + 10-Qs + earnings call transcripts, or ~years of daily OHLCV for dozens of tickers, into one request. Keep under 272k input when possible to avoid long-context pricing.
- **Vision**: read chart screenshots, candlestick patterns, order book heatmaps, and broker statements.
- **Audio/video**: analyse an earnings call recording directly (tone, hesitation) or a recorded trading session.
- **Computer use**: drive TradingView, a paper broker UI, or a screener website.
- **Persistent mode**: long research tasks (e.g., "search for a robust mean-reversion edge across 50 ETFs, with walk-forward validation") that run for hours.
- **Code interpreter / hosted shell**: run backtests and compute indicators instead of doing math in its head.

**Prompting notes for 6.3** (OpenAI describes it as getting "to the point" and better at using context): be explicit about output format, give it data rather than asking it to recall prices, and set effort deliberately ([Reasoning effort guide](reasoning-effort.md)).

<!-- footer -->

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
<!-- /footer -->
