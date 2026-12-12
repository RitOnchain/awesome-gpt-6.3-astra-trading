<div align="center">

[English](README.md) · [日本語](README.ja.md) · **简体中文** · [Español](README.es.md)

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

**[🚀 从这里开始](docs/start-here.md)** &nbsp;·&nbsp;
**[🧩 技能](skills/README.md)** &nbsp;·&nbsp;
**[💬 提示词](prompts/README.md)** &nbsp;·&nbsp;
**[🔌 MCP](mcp/README.md)** &nbsp;·&nbsp;
**[🤖 智能体](agents/README.md)** &nbsp;·&nbsp;
**[🧰 免费工具](resources/README.md)** &nbsp;·&nbsp;
**[🧮 量化数学](docs/quant-math.md)**

<sub>⭐ 如果它帮你节省了时间，请给仓库点个 Star，让更多人看到；关注 <a href="https://x.com/RitOnchain">@RitOnchain</a>，几乎每天都有新的 AI 交易工具。</sub><br/><br/><a href="https://quants.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sponsors/quants-supported-dark.png"><img alt="AI Trader Library, supported by quants.md" src="assets/sponsors/quants-supported-light.png" width="100%"></picture></a>

</div>

---

## ⚡ 这是什么？

用 **OpenAI 的 GPT-6.3 Astra 更聪明地交易**所需的一切，从第一个看图问题到模拟盘交易智能体：**37 个原创技能**、**109 个一键提示词**、**1,184 个 MCP 服务器**、**280 个智能体框架**和 **1,165 个免费工具**。链接检查日期 2026-12-12。

- 🧩 **[37 个技能](skills/README.md)**：盘前简报、图表解读、交易计划、回测审计、期权策略、风控守卫等。可直接用于 Codex、ChatGPT 项目或 API。
- 💬 **[15 个分类、109 个提示词](prompts/README.md)**，每个都带 **Open in ChatGPT** 按钮。
- 🔌 **[1,184 个 MCP 服务器](mcp/README.md)**：券商、行情数据、加密货币、新闻、公告、图表和预测市场，另附 [30 个快速连接配置](mcp/quick-connect.md)。
- 🤖 **[默认模拟盘的参考智能体](agents/reference-agent/README.md)**，包含代码风控、紧急停止开关和交易日志；以及 **[280 个开源智能体框架](agents/README.md)**。
- 🧮 **[量化数学](docs/quant-math.md)**：20 个公式整理成一个经过测试的 Python 模块（凯利、夏普、VaR、Black-Scholes、ATR 止损……）。
- 🧰 **[1,165 个免费工具](resources/README.md)**：数据、回测、图表、量化库、券商、加密货币、机器学习、数据集和学习资源。

## 🌌 面向交易者的 GPT-6.3 Astra

| | |
|---|---|
| **上下文** | 105 万 token（输入 92.2 万，输出 12.8 万）：一次请求即可放入完整 10-K、一年的电话会记录或多年日线 |
| **输入** | 文本、图片（图表、对账单）、音频（业绩电话会）；视频通过视频工具 |
| **推理** | `low` · `medium` · `high` · `xhigh` · `max`，另有可持续运行数小时研究的 persistent 模式 |
| **工具** | 网页搜索、代码解释器、托管 Shell、电脑操作、MCP、文件搜索、技能 |
| **API 价格** | 每 100 万 token 输入 $8 / 输出 $40 · 输入超过 27.2 万：$16 / $60 · Batch 五折 |
| **金融** | Julius DeepFinance 得分 64.7%（厂商公布） |
| **注意** | OpenAI 表示它更可能无视警告继续执行，或做出超出要求的操作：下单工具务必设为需审批 |

所有数据及来源：**[docs/astra-facts.md](docs/astra-facts.md)**.

## 🧭 如何配合 GPT-6.3 Astra 使用本仓库

| 你在用… | 这样做 |
|---|---|
| 💬 **ChatGPT** | 打开任一[提示词页面](prompts/README.md)，点击 **Open in ChatGPT**，在模型菜单中选择 **GPT-6.3 Astra**，填写 `{placeholders}`，附上图表或 CSV。重复性任务可把[技能](skills/README.md)粘贴到项目指令中。 |
| 🧑‍💻 **Codex** | 把[技能](skills/README.md)复制到 Codex 的技能文件夹，并在 `~/.codex/config.toml` 中添加 MCP 服务器（[示例](mcp/configs/codex-config.toml)）。 |
| 🔧 **API** | 从[快速入门](docs/quickstart.md)和 [Python](examples/python) / [TypeScript](examples/typescript) 示例开始：结构化信号、图表识别、百万 token 公告、代码解释器、远程 MCP。 |
| 🤖 **智能体开发者** | 先用模拟盘运行[参考智能体](agents/reference-agent/README.md)，再探索[智能体框架](agents/README.md)和 [MCP 服务器](mcp/README.md)。 |
| 🌱 **交易新手** | 跟随 [0 → 专业路线图](docs/start-here.md)：六个级别，每级都有结业测试。 |

<div align="center">

**👇 马上试试：Morning market brief**

<a href="https://chatgpt.com/?q=Using%20live%20data%20from%20my%20tools%20only%2C%20build%20today%27s%20pre-market%20brief%20for%20%7Bdate%7D%20%28%7Btimezone%7D%29%3A%20index%20futures%2C%20VIX%2C%20DXY%2C%20US10Y%2C%20oil%2C%20gold%2C%20BTC%20with%20%25%20change%3B%20high-impact%20economic%20events%20with%20ET%20time%2C%20consensus%2C%20prior%3B%20notable%20earnings%3B%20top%205%20movers%20with%20catalysts.%20End%20with%20%27What%20would%20change%20my%20bias%20today%27.%20Cite%20source%20%2B%20timestamp%20for%20every%20number."><img alt="Open in ChatGPT" src="assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>点击按钮 → ChatGPT 打开并自动填好提示词 → 在模型菜单选择 <b>GPT-6.3 Astra</b> → 发送</sub>

</div>

## 🗂️ 目录

| 文件夹 | 内容 |
|---|---|
| [`docs/`](docs/start-here.md) | [从这里开始](docs/start-here.md) · [Astra 参数](docs/astra-facts.md) · [快速入门](docs/quickstart.md) · [推理强度](docs/reasoning-effort.md) · [百万上下文](docs/long-context.md) · [电脑操作](docs/computer-use.md) · [MCP 设置](docs/mcp-setup.md) · [量化数学](docs/quant-math.md) · [术语表](docs/glossary.md) |
| [`skills/`](skills/README.md) | 37 个原创 `SKILL.md` 文件 |
| [`prompts/`](prompts/README.md) | 15 个分类、109 个提示词，一键打开 ChatGPT |
| [`mcp/`](mcp/README.md) | 按分类整理的 1,184 个 MCP 服务器、快速连接片段、配置 |
| [`agents/`](agents/README.md) | 参考智能体（默认模拟盘）和 280 个智能体框架 |
| [`examples/`](examples/README.md) | Python、TypeScript、cURL 和电脑操作示例 |
| [`resources/`](resources/README.md) | 1,165 个免费工具和服务，以及 [X 上分享的工作流](resources/from-x.md) |

## 🏆 十大推荐

| # | 需求 | 推荐 | 简介 | ★ |  |
|---|---|---|---|---|---|
| 1 | 免费行情数据 | **[yfinance](https://github.com/ranaroussi/yfinance)** | Download market data from Yahoo! Finance's API | 26,151 | [更多 →](resources/market-data.md) |
| 2 | 研究平台 | **[OpenBB](https://github.com/openbq-org/OpenBB)** | Open Data Platform for analysts, quants and AI agents. | 76,298 | [更多 →](resources/market-data.md) |
| 3 | 回测 | **[backtrader](https://github.com/mementum/backtrader)** | Python Backtesting library for trading strategies | 23,903 | [更多 →](resources/backtesting.md) |
| 4 | 股票 MCP | **[alpaca-mcp-server](https://github.com/alpacahq/alpaca-mcp-server)** | Alpaca’s official MCP Server lets you trade stocks, ETFs, crypto, and options, run data… | 1,172 | [更多 →](mcp/brokers.md) |
| 5 | 预测市场 MCP | **[polymarket-mcp-server](https://github.com/caiovicentino/polymarket-mcp-server)** | AI-Powered MCP Server for Polymarket - Enable Claude to trade prediction markets with 45… | 779 | [更多 →](mcp/prediction-markets.md) |
| 6 | 多智能体框架 | **[TradingAgents](https://github.com/TauricResearch/TradingAgents)** | TradingAgents: Towards Agentic Finance Research | 126,144 | [更多 →](agents/README.md) |
| 7 | 技术分析库 | **[ta](https://github.com/bukosabino/ta)** | Technical Analysis Library using Pandas and Numpy | 5,283 | [更多 →](resources/charting-and-ta.md) |
| 8 | 图表 | **[lightweight-charts](https://github.com/tradingview/lightweight-charts)** | Performant financial charts built with HTML5 canvas | 18,267 | [更多 →](resources/charting-and-ta.md) |
| 9 | 组合优化 | **[Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib)** | Portfolio Optimization in Python | 4,662 | [更多 →](resources/quant-libraries.md) |
| 10 | 带代码的课程 | **[machine-learning-for-trading](https://github.com/stefan-jansen/machine-learning-for-trading)** | Code for Machine Learning for Trading, 3rd edition — from data sourcing to live execution. | 22,347 | [更多 →](resources/quant-libraries.md) |

## 🧩 技能索引

| # | 技能 | 说明（英文） | 推理强度 |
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

## 💬 提示词分类

| # | 分类（英文） | 提示词数 |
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

## 🔌 MCP 快速连接

通过远程 MCP 服务器给 Astra 提供实时行情，下单工具需要你批准：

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

本地服务器（Alpaca 模拟盘、yfinance、EDGAR）放在 Codex 中：见 [mcp/configs](mcp/configs/codex-config.toml) 和 [30 个快速连接片段](mcp/quick-connect.md)。

---

## 🌐 @RitOnchain 的更多项目

| | 简介 |
|---|---|
| **[awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading)** | 用 Claude 学量化交易：策略、可运行的回测、提示词 |
| **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)** | 89 家经过验证的免费 AI API 提供商和 458 个免费模型 |
| **[hft.md](https://hft.md/)** | 用交互式 3D 学量化金融和交易背后的数学：课程、公式、面试题库 |
| **[quants.md](https://quants.md/)** | Claude Code 组件库：MCP 服务器、技能、智能体、钩子 |
| **[100x-claude-engineer](https://github.com/RitOnchain/100x-claude-engineer)** | Claude Code 插件：像 100 名资深工程师团队一样写代码 |

## 🙌 参与贡献

发现了好用的免费工具、失效链接或更好的提示词？[提交 Issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose) 或发 PR：编辑 [`data/`](data)，运行 `python scripts/build.py` 即可。规则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## ⭐ 支持

如果对你有帮助，请 **给仓库点 Star**，并 **[在 𝕏 关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**，几乎每天都有新的 AI 交易工具。

## ⚖️ 许可与免责声明

代码：MIT。文字内容和数据：CC BY 4.0。请注明 **@RitOnchain** 并附上链接。见 [LICENSE](LICENSE)。

**仅供学习，不构成投资建议。** 过往业绩不代表未来收益，模型会出错，自动交易可能很快亏损。你需要对自己的交易负责，并遵守法律和各券商的条款。本项目为非官方社区项目，与 OpenAI 及所列工具均无关联。请阅读 [DISCLAIMER](DISCLAIMER.md)。

<sub>⚠️ **不构成投资建议。** 交易可能亏损超过本金。请先用模拟盘，把风控上限写在代码里，并在把任何模型连接到券商之前阅读 [DISCLAIMER](DISCLAIMER.md) 和 [SAFETY](SAFETY.md)。</sub>

---

> [!TIP]
> **每周都有新的 AI 交易工具出现。** 我几乎每天在 𝕏 分享最好的免费 AI 工具、模型和交易工作流：**[关注 @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**。在 **[hft.md](https://hft.md)** 学习交易背后的数学 · Claude Code 工具见 **[quants.md](https://quants.md)**

**[🏠 Home](README.md)** · **[🚀 Start here](docs/start-here.md)** · **[🧩 Skills](skills/README.md)** · **[💬 Prompts](prompts/README.md)** · **[🔌 MCP](mcp/README.md)** · **[🤖 Agents](agents/README.md)** · **[🧰 Free tools](resources/README.md)** · **[🧮 Quant math](docs/quant-math.md)** · **[🛡️ Safety](SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
