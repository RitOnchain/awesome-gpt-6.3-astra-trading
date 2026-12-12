<div align="center">

**English** · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md)

<a href="https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="Awesome GPT-6.3 Astra Trading: skills, prompts, MCP servers, agents and free tools" src="assets/banner-light.png" width="100%">
  </picture>
</a>

<br/>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)
[![Stars](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=flat-square&logo=github&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/stargazers)
[![Skills](https://img.shields.io/badge/skills-37-10a37f?style=flat-square)](skills/README.md)
[![Prompts](https://img.shields.io/badge/prompts-109-10a37f?style=flat-square)](prompts/README.md)
[![MCP servers](https://img.shields.io/badge/MCP_servers-1184-10a37f?style=flat-square)](mcp/README.md)
[![Links checked](https://img.shields.io/badge/links_checked-2026--12--12-1f7a5a?style=flat-square)](.github/workflows/checks.yml)
[![Checks](https://img.shields.io/github/actions/workflow/status/RitOnchain/awesome-gpt-6.3-astra-trading/checks.yml?branch=main&style=flat-square&label=checks&logo=github)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/actions/workflows/checks.yml)
[![License](https://img.shields.io/badge/license-MIT_%2B_CC_BY_4.0-1F1E1D?style=flat-square)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-1F1E1D?style=flat-square)](CONTRIBUTING.md)

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)
[![Learn the maths](https://img.shields.io/badge/Learn_the_maths-hft.md-1f7a5a?style=for-the-badge)](https://hft.md)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🚀 Start here](docs/start-here.md)** &nbsp;·&nbsp;
**[🧩 Skills](skills/README.md)** &nbsp;·&nbsp;
**[💬 Prompts](prompts/README.md)** &nbsp;·&nbsp;
**[🔌 MCP](mcp/README.md)** &nbsp;·&nbsp;
**[🤖 Agents](agents/README.md)** &nbsp;·&nbsp;
**[🧰 Free tools](resources/README.md)** &nbsp;·&nbsp;
**[🧮 Quant math](docs/quant-math.md)**

<sub>⭐ If this saves you time, star the repo so others can find it, and follow <a href="https://x.com/RitOnchain">@RitOnchain</a> for new AI trading tools almost every day.</sub><br/><br/><a href="https://quants.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sponsors/quants-supported-dark.png"><img alt="AI Trader Library, supported by quants.md" src="assets/sponsors/quants-supported-light.png" width="100%"></picture></a>

</div>

---

## ⚡ What is this?

Everything you need to **trade smarter with OpenAI's GPT-6.3 Astra**, from your first chart question to a paper-trading agent: **37 original skills**, **109 one-click prompts**, **1,184 MCP servers**, **280 agent frameworks** and **1,165 free tools**. Links checked on 2026-12-12.

- 🧩 **[37 skills](skills/README.md)**: pre-market brief, chart reader, trade plan, backtest auditor, options strategist, risk guardian and more. Drop-in for Codex, ChatGPT projects or the API.
- 💬 **[109 prompts in 15 categories](prompts/README.md)**, each with an **Open in ChatGPT** button.
- 🔌 **[1,184 MCP servers](mcp/README.md)** for brokers, market data, crypto, news, filings, charting and prediction markets, plus [30 quick-connect configs](mcp/quick-connect.md).
- 🤖 **[A paper-first reference agent](agents/reference-agent/README.md)** with risk checks in code, a kill switch and a journal, and **[280 open-source agent frameworks](agents/README.md)**.
- 🧮 **[Quant math](docs/quant-math.md)**: 20 formulas as one tested Python module (Kelly, Sharpe, VaR, Black-Scholes, ATR stops…).
- 🧰 **[1,165 free tools](resources/README.md)** for data, backtesting, charting, quant libraries, brokers, crypto, ML, datasets and learning.

## 🌌 GPT-6.3 Astra for traders

| | |
|---|---|
| **Context** | 1.05M tokens (922K in, 128K out): a full 10-K, a year of call transcripts or years of daily bars in one request |
| **Inputs** | Text, images (charts, statements), audio (earnings calls); video through the video tool |
| **Reasoning** | `low` · `medium` · `high` · `xhigh` · `max`, plus persistent mode for research that runs for hours |
| **Tools** | Web search, code interpreter, hosted shell, computer use, MCP, file search, skills |
| **API price** | $8 in / $40 out per 1M tokens · above 272K input: $16 / $60 · Batch 50% off |
| **Finance** | 64.7% on Julius DeepFinance (vendor-reported) |
| **Watch out** | OpenAI says it is more likely to continue past warnings or take actions beyond what you asked: keep order tools approval-gated |

All numbers with sources: **[docs/astra-facts.md](docs/astra-facts.md)**.

## 🧭 How to use this repo with GPT-6.3 Astra

| You use… | Do this |
|---|---|
| 💬 **ChatGPT** | Open any [prompt page](prompts/README.md), click **Open in ChatGPT**, pick **GPT-6.3 Astra** in the model menu, fill the `{placeholders}`, attach your chart or CSV. For a repeat job, paste a [skill](skills/README.md) into a project's instructions. |
| 🧑‍💻 **Codex** | Copy the [skills](skills/README.md) into your Codex skills folder and add MCP servers to `~/.codex/config.toml` ([example](mcp/configs/codex-config.toml)). |
| 🔧 **The API** | Start with the [quickstart](docs/quickstart.md) and the [Python](examples/python) / [TypeScript](examples/typescript) examples: structured signals, chart vision, 1M-token filings, code interpreter, remote MCP. |
| 🤖 **Agent builders** | Run the [reference agent](agents/reference-agent/README.md) on paper, then explore the [agent frameworks](agents/README.md) and [MCP servers](mcp/README.md). |
| 🌱 **New to trading** | Follow the [0 → pro roadmap](docs/start-here.md): six levels, each with a graduation test. |

<div align="center">

**👇 Try one now: Morning market brief**

<a href="https://chatgpt.com/?q=Using%20live%20data%20from%20my%20tools%20only%2C%20build%20today%27s%20pre-market%20brief%20for%20%7Bdate%7D%20%28%7Btimezone%7D%29%3A%20index%20futures%2C%20VIX%2C%20DXY%2C%20US10Y%2C%20oil%2C%20gold%2C%20BTC%20with%20%25%20change%3B%20high-impact%20economic%20events%20with%20ET%20time%2C%20consensus%2C%20prior%3B%20notable%20earnings%3B%20top%205%20movers%20with%20catalysts.%20End%20with%20%27What%20would%20change%20my%20bias%20today%27.%20Cite%20source%20%2B%20timestamp%20for%20every%20number."><img alt="Open in ChatGPT" src="assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>Click the button → ChatGPT opens with the prompt filled in → pick <b>GPT-6.3 Astra</b> in the model menu → send</sub>

</div>

## 🗂️ Contents

| Folder | What's inside |
|---|---|
| [`docs/`](docs/start-here.md) | [Start here](docs/start-here.md) · [Astra facts](docs/astra-facts.md) · [Quickstart](docs/quickstart.md) · [Reasoning effort](docs/reasoning-effort.md) · [1M context](docs/long-context.md) · [Computer use](docs/computer-use.md) · [MCP setup](docs/mcp-setup.md) · [Quant math](docs/quant-math.md) · [Glossary](docs/glossary.md) |
| [`skills/`](skills/README.md) | 37 original `SKILL.md` files |
| [`prompts/`](prompts/README.md) | 109 prompts in 15 categories, one click to ChatGPT |
| [`mcp/`](mcp/README.md) | 1,184 MCP servers by category, quick-connect snippets, configs |
| [`agents/`](agents/README.md) | Reference agent (paper by default) and 280 agent frameworks |
| [`examples/`](examples/README.md) | Python, TypeScript, cURL and computer-use examples |
| [`resources/`](resources/README.md) | 1,165 free tools and services, plus [workflows shared on X](resources/from-x.md) |

## 🏆 Top 10 picks

| # | Need | Pick | What it does | ★ |  |
|---|---|---|---|---|---|
| 1 | Free market data | **[yfinance](https://github.com/ranaroussi/yfinance)** | Download market data from Yahoo! Finance's API | 26,151 | [more →](resources/market-data.md) |
| 2 | Research platform | **[OpenBB](https://github.com/openbq-org/OpenBB)** | Open Data Platform for analysts, quants and AI agents. | 76,298 | [more →](resources/market-data.md) |
| 3 | Backtesting | **[backtrader](https://github.com/mementum/backtrader)** | Python Backtesting library for trading strategies | 23,903 | [more →](resources/backtesting.md) |
| 4 | MCP for stocks | **[alpaca-mcp-server](https://github.com/alpacahq/alpaca-mcp-server)** | Alpaca’s official MCP Server lets you trade stocks, ETFs, crypto, and options, run data… | 1,172 | [more →](mcp/brokers.md) |
| 5 | MCP for prediction markets | **[polymarket-mcp-server](https://github.com/caiovicentino/polymarket-mcp-server)** | AI-Powered MCP Server for Polymarket - Enable Claude to trade prediction markets with 45… | 779 | [more →](mcp/prediction-markets.md) |
| 6 | Multi-agent framework | **[TradingAgents](https://github.com/TauricResearch/TradingAgents)** | TradingAgents: Towards Agentic Finance Research | 126,144 | [more →](agents/README.md) |
| 7 | TA library | **[ta](https://github.com/bukosabino/ta)** | Technical Analysis Library using Pandas and Numpy | 5,283 | [more →](resources/charting-and-ta.md) |
| 8 | Charting | **[lightweight-charts](https://github.com/tradingview/lightweight-charts)** | Performant financial charts built with HTML5 canvas | 18,267 | [more →](resources/charting-and-ta.md) |
| 9 | Portfolio optimisation | **[Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib)** | Portfolio Optimization in Python | 4,662 | [more →](resources/quant-libraries.md) |
| 10 | Course with code | **[machine-learning-for-trading](https://github.com/stefan-jansen/machine-learning-for-trading)** | Code for Machine Learning for Trading, 3rd edition — from data sourcing to live execution. | 22,347 | [more →](resources/quant-libraries.md) |

## 🧩 Skills index

| # | Skill | What it does | Effort |
|---|---|---|---|
| 1 | [premarket-brief](skills/premarket-brief/SKILL.md) | Build a concise pre-market brief: overnight moves, macro calendar, earnings, news catalysts… | `medium` |
| 2 | [chart-image-reader](skills/chart-image-reader/SKILL.md) | Read a chart screenshot and return a structured technical read: timeframe, trend, levels,… | `medium` |
| 3 | [candlestick-pattern-scanner](skills/candlestick-pattern-scanner/SKILL.md) | Detect candlestick patterns in OHLCV data with code (not by eye) and explain context | `high` |
| 4 | [multi-timeframe-analyst](skills/multi-timeframe-analyst/SKILL.md) | Top-down multi-timeframe analysis (weekly → daily → 4h → 1h) producing aligned bias, levels… | `high` |
| 5 | [trade-plan-builder](skills/trade-plan-builder/SKILL.md) | Turn an idea into a complete written trade plan with entry, stop, targets, size and checklist | `medium` |
| 6 | [position-sizer](skills/position-sizer/SKILL.md) | Compute position size for stocks, futures, options, forex and crypto (incl | `low` |
| 7 | [risk-guardian](skills/risk-guardian/SKILL.md) | Act as a risk manager that reviews every proposed order against hard limits and portfolio… | `medium` |
| 8 | [order-ticket-checker](skills/order-ticket-checker/SKILL.md) | Sanity-check an order ticket (side, qty, price, type, TIF, account) to catch fat-finger… | `low` |
| 9 | [earnings-teardown](skills/earnings-teardown/SKILL.md) | Analyse an earnings release, 10-Q/10-K and call transcript: beats/misses, guidance, margins,… | `xhigh` |
| 10 | [10k-deep-dive](skills/10k-deep-dive/SKILL.md) | Use the 1M context to read full 10-K(s) and produce a structured business and risk analysis. | `xhigh` |
| 11 | [options-strategist](skills/options-strategist/SKILL.md) | Design and compare options strategies for a view (direction, volatility, time) with payoff,… | `high` |
| 12 | [iv-surface-analyst](skills/iv-surface-analyst/SKILL.md) | Analyse implied volatility: IV rank/percentile, term structure, skew, and expected move… | `high` |
| 13 | [crypto-token-due-diligence](skills/crypto-token-due-diligence/SKILL.md) | Due-diligence a crypto token: tokenomics, unlocks, holders, liquidity, contract risk,… | `high` |
| 14 | [onchain-flow-analyst](skills/onchain-flow-analyst/SKILL.md) | Interpret on-chain flows: exchange in/outflows, whale moves, stablecoin supply, funding and OI. | `high` |
| 15 | [perp-funding-basis](skills/perp-funding-basis/SKILL.md) | Analyse perpetual futures funding, basis and open interest to find crowded positioning or… | `high` |
| 16 | [prediction-market-analyst](skills/prediction-market-analyst/SKILL.md) | Evaluate prediction-market contracts (Polymarket/Kalshi): implied probability vs your… | `high` |
| 17 | [macro-regime-detector](skills/macro-regime-detector/SKILL.md) | Classify the macro regime (growth/inflation quadrants, liquidity, risk-on/off) from free… | `high` |
| 18 | [news-sentiment-scorer](skills/news-sentiment-scorer/SKILL.md) | Score news headlines/articles for sentiment, relevance and novelty per ticker. | `low` |
| 19 | [backtest-generator](skills/backtest-generator/SKILL.md) | Write a correct, bias-free backtest for a described strategy in Python (backtesting.py /… | `xhigh` |
| 20 | [backtest-auditor](skills/backtest-auditor/SKILL.md) | Audit an existing backtest for look-ahead, survivorship, overfitting, data snooping,… | `xhigh` |
| 21 | [strategy-researcher](skills/strategy-researcher/SKILL.md) | Research a strategy idea end to end: hypothesis, literature, data, test design, results,… | `xhigh` |
| 22 | [pine-script-engineer](skills/pine-script-engineer/SKILL.md) | Write, convert or debug TradingView Pine Script v6 indicators and strategies. | `high` |
| 23 | [indicator-coder](skills/indicator-coder/SKILL.md) | Implement any technical indicator in Python (pandas/numpy) with tests against TA-Lib or… | `high` |
| 24 | [trade-journal-coach](skills/trade-journal-coach/SKILL.md) | Turn raw trades into journal entries and coach on behaviour and rule adherence. | `medium` |
| 25 | [performance-analyst](skills/performance-analyst/SKILL.md) | Compute performance stats from a trade list or equity curve and explain them. | `medium` |
| 26 | [trading-psychology-coach](skills/trading-psychology-coach/SKILL.md) | Help the trader handle tilt, FOMO, fear and discipline using CBT-style questions and rules. | `medium` |
| 27 | [watchlist-screener](skills/watchlist-screener/SKILL.md) | Screen a universe with explicit rules (trend, momentum, volume, fundamentals) using code and… | `medium` |
| 28 | [portfolio-optimizer](skills/portfolio-optimizer/SKILL.md) | Build a portfolio with mean-variance, risk parity, HRP or Black-Litterman and stress test it. | `xhigh` |
| 29 | [var-stress-tester](skills/var-stress-tester/SKILL.md) | Compute VaR/CVaR (historical, parametric, Monte Carlo) and scenario stress tests for a… | `high` |
| 30 | [pairs-stat-arb](skills/pairs-stat-arb/SKILL.md) | Find and test cointegrated pairs and design a mean-reversion pairs strategy. | `xhigh` |
| 31 | [forex-session-planner](skills/forex-session-planner/SKILL.md) | Plan FX trades around sessions, rate differentials, and calendar events. | `medium` |
| 32 | [futures-roll-and-specs](skills/futures-roll-and-specs/SKILL.md) | Explain and compute futures contract specs, margin, roll dates and continuous-contract… | `medium` |
| 33 | [sec-filing-watcher](skills/sec-filing-watcher/SKILL.md) | Monitor new SEC filings (8-K, 4, 13D/G, 13F) for a watchlist and summarise material changes. | `medium` |
| 34 | [trading-tutor](skills/trading-tutor/SKILL.md) | Teach trading concepts step by step to beginners with examples and quizzes. | `low` |
| 35 | [agent-builder](skills/agent-builder/SKILL.md) | Scaffold a paper-trading agent: data tools, Astra analysis, risk layer, approvals, journal. | `xhigh` |
| 36 | [mcp-tool-planner](skills/mcp-tool-planner/SKILL.md) | Given connected MCP servers, plan which tools to call and in what order for a trading… | `low` |
| 37 | [research-report-writer](skills/research-report-writer/SKILL.md) | Produce a professional equity/crypto research note (thesis, valuation, catalysts, risks) as a… | `xhigh` |

## 💬 Prompt categories

| # | Category | Prompts |
|---|---|---|
| 1 | [Pre-market & daily](prompts/01-premarket-and-daily.md) | 8 |
| 2 | [Chart & candlestick reading](prompts/02-chart-and-candlestick-reading.md) | 9 |
| 3 | [Multi-timeframe analysis](prompts/03-multi-timeframe.md) | 7 |
| 4 | [Earnings, 10-K & fundamentals](prompts/04-earnings-and-filings.md) | 9 |
| 5 | [Options](prompts/05-options.md) | 8 |
| 6 | [Crypto & on-chain](prompts/06-crypto-and-onchain.md) | 8 |
| 7 | [Risk & position sizing](prompts/07-risk-and-position-sizing.md) | 8 |
| 8 | [Backtest generation](prompts/08-backtest-generation.md) | 8 |
| 9 | [Journaling & review](prompts/09-journaling-and-review.md) | 7 |
| 10 | [Psychology](prompts/10-psychology.md) | 6 |
| 11 | [Strategy research](prompts/11-strategy-research.md) | 8 |
| 12 | [Quant math](prompts/12-quant-math.md) | 8 |
| 13 | [Macro & news](prompts/13-macro-and-news.md) | 6 |
| 14 | [Forex & futures](prompts/14-forex-and-futures.md) | 5 |
| 15 | [Prediction markets](prompts/15-prediction-markets.md) | 4 |

## 🔌 MCP quick connect

Give Astra live market data through a remote MCP server, with order tools gated behind your approval:

```python
from openai import OpenAI

client = OpenAI()
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "medium"},
    tools=[{
        "type": "mcp",
        "server_label": "market",
        "server_url": "https://YOUR-MCP-HOST/mcp",
        "require_approval": {"always": {"tool_names": ["place_order", "cancel_order"]}},
    }],
    input="Get the last 60 daily bars for SPY and QQQ and compare their trend strength.",
)
print(resp.output_text)
```

Local servers (Alpaca paper, yfinance, EDGAR) go in Codex: see [mcp/configs](mcp/configs/codex-config.toml) and the [30 quick-connect snippets](mcp/quick-connect.md).

---

## 🌐 More from @RitOnchain

| | What it is |
|---|---|
| **[awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading)** | Learn quant trading with Claude: strategies, runnable backtests, prompts |
| **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)** | 89 verified free AI API providers and 458 free models |
| **[hft.md](https://hft.md/)** | Quant finance and the maths behind trading in interactive 3D: lessons, formulas, interview bank |
| **[quants.md](https://quants.md/)** | The library of Claude Code components: MCP servers, skills, agents, hooks |
| **[100x-claude-engineer](https://github.com/RitOnchain/100x-claude-engineer)** | A Claude Code plugin: code like a team of 100 senior engineers |

## 🙌 Contribute

Found a free tool that works, a dead link or a better prompt? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose) or send a PR: edit [`data/`](data), run `python scripts/build.py`, done. Rules in [CONTRIBUTING.md](CONTRIBUTING.md).

## ⭐ Support

If this helped you, **star the repo** and **[follow @RitOnchain on 𝕏](https://x.com/intent/follow?screen_name=RitOnchain)** for new AI trading tools almost every day.

## ⚖️ License & disclaimer

Code: MIT. Written content and data: CC BY 4.0. Credit **@RitOnchain** with a link back. See [LICENSE](LICENSE).

**Education only, not financial advice.** Past results do not predict future returns, models make mistakes, and automated trading can lose money fast. You are responsible for your trades and for following the law and each broker's terms. Unofficial community project, not affiliated with OpenAI or any tool listed. Read the [DISCLAIMER](DISCLAIMER.md).

<sub>⚠️ **Not financial advice.** Trading can lose more than you put in. Paper trade first, keep risk limits in code, and read the [DISCLAIMER](DISCLAIMER.md) and [SAFETY](SAFETY.md) rules before you connect any model to a broker.</sub>

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](README.md)** · **[🚀 Start here](docs/start-here.md)** · **[🧩 Skills](skills/README.md)** · **[💬 Prompts](prompts/README.md)** · **[🔌 MCP](mcp/README.md)** · **[🤖 Agents](agents/README.md)** · **[🧰 Free tools](resources/README.md)** · **[🧮 Quant math](docs/quant-math.md)** · **[🛡️ Safety](SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
