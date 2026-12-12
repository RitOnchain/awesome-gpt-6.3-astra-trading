<!-- nav -->
**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**
<!-- /nav -->

# Start here: the 0 → pro roadmap

Each level lists: goal, what to learn, what to use from this repo, and a "graduation test".

## Level 0 — Curious (week 1)
- **Goal:** understand what trading is and how AI can help without blowing up an account.
- **Learn:** order types (market, limit, stop), bid/ask spread, candlesticks, timeframes, long vs short, what leverage does.
- **Use:** [Pre-market & daily prompts](../prompts/01-premarket-and-daily.md) (daily brief, low effort), [Glossary](glossary.md), skill [trading-tutor](../skills/trading-tutor/SKILL.md).
- **Do:** open a paper account (Alpaca paper or TradingView paper trading). Ask Astra to explain every term you do not know.
- **Graduation:** you can explain why a stop-loss exists and what 1R means.

## Level 1 — Chart reader (weeks 2–4)
- **Goal:** read charts and candlesticks; recognise trend, range, support/resistance.
- **Learn:** moving averages, RSI, MACD, ATR, volume, the 10 most common candlestick patterns, multi-timeframe context.
- **Use:** skills [chart-image-reader](../skills/chart-image-reader/SKILL.md), [candlestick-pattern-scanner](../skills/candlestick-pattern-scanner/SKILL.md), [multi-timeframe-analyst](../skills/multi-timeframe-analyst/SKILL.md); [Chart & candlestick reading prompts](../prompts/02-chart-and-candlestick-reading.md) and [Multi-timeframe analysis prompts](../prompts/03-multi-timeframe.md).
- **Tools:** TradingView free charts, lightweight-charts, TA-Lib / pandas-ta ([Charting & TA tools](../resources/charting-and-ta.md)).
- **Graduation:** for 20 screenshots, your read matches Astra's structured read and you can explain disagreements.

## Level 2 — Planner (month 2)
- **Goal:** trade with a written plan and fixed risk.
- **Learn:** position sizing, R-multiples, expectancy, risk of ruin, journaling.
- **Use:** skills [trade-plan-builder](../skills/trade-plan-builder/SKILL.md), [position-sizer](../skills/position-sizer/SKILL.md), [trade-journal-coach](../skills/trade-journal-coach/SKILL.md); [Risk & position sizing prompts](../prompts/07-risk-and-position-sizing.md) and [Journaling & review prompts](../prompts/09-journaling-and-review.md); [quant math 1–6](quant-math.md).
- **Graduation:** 50 paper trades, every one with a plan, a stop, a size from the formula, and a journal entry.

## Level 3 — Researcher (months 3–4)
- **Goal:** test ideas with data instead of opinions.
- **Learn:** Python basics, pandas, a backtester (backtesting.py, vectorbt or Backtrader), biases (look-ahead, survivorship, overfitting), walk-forward testing.
- **Use:** skills [backtest-generator](../skills/backtest-generator/SKILL.md), [backtest-auditor](../skills/backtest-auditor/SKILL.md), [strategy-researcher](../skills/strategy-researcher/SKILL.md); [Backtest generation prompts](../prompts/08-backtest-generation.md) and [Strategy research prompts](../prompts/11-strategy-research.md); free data ([Market data](../resources/market-data.md)).
- **Graduation:** one strategy with out-of-sample + walk-forward results, costs and slippage included, and a written "why this might fail".

## Level 4 — Automator (months 5–6)
- **Goal:** connect Astra to data and paper execution through MCP and a risk layer.
- **Learn:** APIs, environment variables, MCP, webhooks, scheduling, logging.
- **Use:** [MCP setup](mcp-setup.md) (MCP setup), [Reference agent](../agents/reference-agent/README.md) (reference agent), skills [risk-guardian](../skills/risk-guardian/SKILL.md), [order-ticket-checker](../skills/order-ticket-checker/SKILL.md); MCP directory ([MCP directory](../mcp/README.md)).
- **Graduation:** an agent that runs a daily routine on paper for 30 days with zero limit violations and a full log.

## Level 5 — Quant builder (ongoing)
- **Goal:** portfolio-level, multi-strategy, statistically validated systems.
- **Learn:** factor models, portfolio optimisation, volatility modelling, regime detection, execution costs, ML pitfalls (purged CV, deflated Sharpe).
- **Use:** quant libraries ([Quant libraries](../resources/quant-libraries.md)), financial ML ([Financial ML](../resources/financial-ml.md)), multi-agent frameworks ([Agent frameworks](../agents/README.md)), persistent-mode research tasks.
- **Graduation:** a documented research pipeline with reproducible results, risk reports and post-trade analytics.

## Daily routine template (any level)
| Time | Task | Skill / prompt | Effort |
|---|---|---|---|
| Pre-market | Macro + news + calendar brief | [premarket-brief](../skills/premarket-brief/SKILL.md) | medium |
| Pre-market | Watchlist charts, levels | [multi-timeframe-analyst](../skills/multi-timeframe-analyst/SKILL.md) | high |
| Before entry | Plan + size + checklist | [trade-plan-builder](../skills/trade-plan-builder/SKILL.md), [position-sizer](../skills/position-sizer/SKILL.md) | medium |
| During session | Alerts only; no impulsive changes | [risk-guardian](../skills/risk-guardian/SKILL.md) | low |
| After close | Journal + review | [trade-journal-coach](../skills/trade-journal-coach/SKILL.md) | medium |
| Weekend | Performance stats + strategy review | [performance-analyst](../skills/performance-analyst/SKILL.md), [strategy-researcher](../skills/strategy-researcher/SKILL.md) | high/xhigh |

<!-- footer -->

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
<!-- /footer -->
