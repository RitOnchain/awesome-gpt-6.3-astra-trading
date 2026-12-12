<!-- nav -->
**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**
<!-- /nav -->

# Using the 1M-token context for trading

**Budget:** 922k input tokens max. Above 272k input tokens the whole request is billed at long-context rates ($16/$60 per 1M), so pack smart.

| Payload | Approx tokens | Tip |
|---|---|---|
| One 10-K (large cap) | 80k–150k | Strip exhibits; keep Items 1, 1A, 7, 7A, 8 |
| 4 quarterly earnings call transcripts | 40k–60k | Keep Q&A; it carries most signal |
| 10 years daily OHLCV, 1 ticker (CSV) | ~35k–45k | Round to 2 decimals; drop adj columns you don't need |
| 1 year 1-hour bars, 1 ticker | ~60k | Use parquet → CSV with compact headers |
| 500 trades journal | 30k–50k | One row per trade, fixed columns |

**Patterns**
1. *Full filing teardown:* 10-K + last 4 10-Qs + 4 transcripts → [earnings and filings prompts](../prompts/04-earnings-and-filings.md).
2. *Cross-sectional scan:* 30 tickers × 2 years daily bars in one request → "rank by trend quality and volatility-adjusted momentum; show the computation in code interpreter".
3. *Journal mining:* all trades for a year + your rules → "find the 5 behaviours that cost the most R".
4. *Prompt caching:* put the static part (filings, rules, data dictionary) first and the question last, so repeat questions hit cached input ($0.40/1M).

```python
from openai import OpenAI
client = OpenAI()
filing = open("aapl_10k.txt").read()
calls = open("aapl_calls_4q.txt").read()
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "xhigh"},
    input=[
        {"role": "developer", "content": "You are a buy-side analyst. Quote section names for every claim."},
        {"role": "user", "content": f"<10K>\n{filing}\n</10K>\n<CALLS>\n{calls}\n</CALLS>\nProduce: 1) revenue drivers by segment, 2) margin trend explanations, 3) new or expanded risk factors vs prior year, 4) management tone shifts across calls, 5) 5 questions an analyst should ask, 6) bull/bear thesis table."}
    ],
)
print(resp.output_text)
```

Free sources for long-context payloads: SEC EDGAR full-text and filings (edgartools, sec-edgar-downloader), Yahoo Finance via yfinance, Stooq, Alpha Vantage/Tiingo free tiers, exchange public REST for crypto (see [Market data](../resources/market-data.md)).

<!-- footer -->

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
<!-- /footer -->
