**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 🧩 37 original skills for GPT-6.3 Astra

Written for this repo. Each is a `SKILL.md` that works as a Codex skill, a ChatGPT project instruction or an API developer message.

| # | Skill | What it does | Effort |
|---|---|---|---|
| 1 | **[premarket-brief](premarket-brief/SKILL.md)** | Build a concise pre-market brief: overnight moves, macro calendar, earnings, news catalysts and watchlist levels | `medium` |
| 2 | **[chart-image-reader](chart-image-reader/SKILL.md)** | Read a chart screenshot and return a structured technical read: timeframe, trend, levels, patterns, indicators, invalidation | `medium` |
| 3 | **[candlestick-pattern-scanner](candlestick-pattern-scanner/SKILL.md)** | Detect candlestick patterns in OHLCV data with code (not by eye) and explain context | `high` |
| 4 | **[multi-timeframe-analyst](multi-timeframe-analyst/SKILL.md)** | Top-down multi-timeframe analysis (weekly → daily → 4h → 1h) producing aligned bias, levels and a trigger plan. | `high` |
| 5 | **[trade-plan-builder](trade-plan-builder/SKILL.md)** | Turn an idea into a complete written trade plan with entry, stop, targets, size and checklist | `medium` |
| 6 | **[position-sizer](position-sizer/SKILL.md)** | Compute position size for stocks, futures, options, forex and crypto (incl | `low` |
| 7 | **[risk-guardian](risk-guardian/SKILL.md)** | Act as a risk manager that reviews every proposed order against hard limits and portfolio exposure before it is sent. | `medium` |
| 8 | **[order-ticket-checker](order-ticket-checker/SKILL.md)** | Sanity-check an order ticket (side, qty, price, type, TIF, account) to catch fat-finger errors before submission. | `low` |
| 9 | **[earnings-teardown](earnings-teardown/SKILL.md)** | Analyse an earnings release, 10-Q/10-K and call transcript: beats/misses, guidance, margins, tone, and what moved the stock. | `xhigh` |
| 10 | **[10k-deep-dive](10k-deep-dive/SKILL.md)** | Use the 1M context to read full 10-K(s) and produce a structured business and risk analysis. | `xhigh` |
| 11 | **[options-strategist](options-strategist/SKILL.md)** | Design and compare options strategies for a view (direction, volatility, time) with payoff, Greeks and risk. | `high` |
| 12 | **[iv-surface-analyst](iv-surface-analyst/SKILL.md)** | Analyse implied volatility: IV rank/percentile, term structure, skew, and expected move around events. | `high` |
| 13 | **[crypto-token-due-diligence](crypto-token-due-diligence/SKILL.md)** | Due-diligence a crypto token: tokenomics, unlocks, holders, liquidity, contract risk, narrative. | `high` |
| 14 | **[onchain-flow-analyst](onchain-flow-analyst/SKILL.md)** | Interpret on-chain flows: exchange in/outflows, whale moves, stablecoin supply, funding and OI. | `high` |
| 15 | **[perp-funding-basis](perp-funding-basis/SKILL.md)** | Analyse perpetual futures funding, basis and open interest to find crowded positioning or carry trades. | `high` |
| 16 | **[prediction-market-analyst](prediction-market-analyst/SKILL.md)** | Evaluate prediction-market contracts (Polymarket/Kalshi): implied probability vs your estimate, liquidity, resolution rules. | `high` |
| 17 | **[macro-regime-detector](macro-regime-detector/SKILL.md)** | Classify the macro regime (growth/inflation quadrants, liquidity, risk-on/off) from free macro data. | `high` |
| 18 | **[news-sentiment-scorer](news-sentiment-scorer/SKILL.md)** | Score news headlines/articles for sentiment, relevance and novelty per ticker. | `low` |
| 19 | **[backtest-generator](backtest-generator/SKILL.md)** | Write a correct, bias-free backtest for a described strategy in Python (backtesting.py / vectorbt / pandas) including costs. | `xhigh` |
| 20 | **[backtest-auditor](backtest-auditor/SKILL.md)** | Audit an existing backtest for look-ahead, survivorship, overfitting, data snooping, unrealistic fills. | `xhigh` |
| 21 | **[strategy-researcher](strategy-researcher/SKILL.md)** | Research a strategy idea end to end: hypothesis, literature, data, test design, results, decision. | `xhigh` |
| 22 | **[pine-script-engineer](pine-script-engineer/SKILL.md)** | Write, convert or debug TradingView Pine Script v6 indicators and strategies. | `high` |
| 23 | **[indicator-coder](indicator-coder/SKILL.md)** | Implement any technical indicator in Python (pandas/numpy) with tests against TA-Lib or pandas-ta. | `high` |
| 24 | **[trade-journal-coach](trade-journal-coach/SKILL.md)** | Turn raw trades into journal entries and coach on behaviour and rule adherence. | `medium` |
| 25 | **[performance-analyst](performance-analyst/SKILL.md)** | Compute performance stats from a trade list or equity curve and explain them. | `medium` |
| 26 | **[trading-psychology-coach](trading-psychology-coach/SKILL.md)** | Help the trader handle tilt, FOMO, fear and discipline using CBT-style questions and rules. | `medium` |
| 27 | **[watchlist-screener](watchlist-screener/SKILL.md)** | Screen a universe with explicit rules (trend, momentum, volume, fundamentals) using code and data tools. | `medium` |
| 28 | **[portfolio-optimizer](portfolio-optimizer/SKILL.md)** | Build a portfolio with mean-variance, risk parity, HRP or Black-Litterman and stress test it. | `xhigh` |
| 29 | **[var-stress-tester](var-stress-tester/SKILL.md)** | Compute VaR/CVaR (historical, parametric, Monte Carlo) and scenario stress tests for a portfolio. | `high` |
| 30 | **[pairs-stat-arb](pairs-stat-arb/SKILL.md)** | Find and test cointegrated pairs and design a mean-reversion pairs strategy. | `xhigh` |
| 31 | **[forex-session-planner](forex-session-planner/SKILL.md)** | Plan FX trades around sessions, rate differentials, and calendar events. | `medium` |
| 32 | **[futures-roll-and-specs](futures-roll-and-specs/SKILL.md)** | Explain and compute futures contract specs, margin, roll dates and continuous-contract adjustments. | `medium` |
| 33 | **[sec-filing-watcher](sec-filing-watcher/SKILL.md)** | Monitor new SEC filings (8-K, 4, 13D/G, 13F) for a watchlist and summarise material changes. | `medium` |
| 34 | **[trading-tutor](trading-tutor/SKILL.md)** | Teach trading concepts step by step to beginners with examples and quizzes. | `low` |
| 35 | **[agent-builder](agent-builder/SKILL.md)** | Scaffold a paper-trading agent: data tools, Astra analysis, risk layer, approvals, journal. | `xhigh` |
| 36 | **[mcp-tool-planner](mcp-tool-planner/SKILL.md)** | Given connected MCP servers, plan which tools to call and in what order for a trading question; minimise calls. | `low` |
| 37 | **[research-report-writer](research-report-writer/SKILL.md)** | Produce a professional equity/crypto research note (thesis, valuation, catalysts, risks) as a document. | `xhigh` |

## How to use a skill

| Where | How |
|---|---|
| **Codex** | Copy a skill folder into your Codex skills folder (for example `~/.codex/skills/premarket-brief/`), then ask for the task by name |
| **ChatGPT** | Open a project, paste the `SKILL.md` into the project instructions, pick GPT-6.3 Astra |
| **API** | Send the file as the `developer` message ([agent.py](../agents/reference-agent/agent.py) does this) |

Each skill lists its inputs, steps, output format, rules and the recommended `reasoning.effort`. Skills never invent prices: they ask for data from tools, files or the code interpreter.


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
