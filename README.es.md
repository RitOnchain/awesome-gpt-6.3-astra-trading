<div align="center">

[English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · **Español**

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

**[🚀 Empieza aquí](docs/start-here.md)** &nbsp;·&nbsp;
**[🧩 Skills](skills/README.md)** &nbsp;·&nbsp;
**[💬 Prompts](prompts/README.md)** &nbsp;·&nbsp;
**[🔌 MCP](mcp/README.md)** &nbsp;·&nbsp;
**[🤖 Agentes](agents/README.md)** &nbsp;·&nbsp;
**[🧰 Herramientas gratis](resources/README.md)** &nbsp;·&nbsp;
**[🧮 Matemática cuant](docs/quant-math.md)**

<sub>⭐ Si te ahorra tiempo, dale una estrella al repo para que otros lo encuentren y sigue a <a href="https://x.com/RitOnchain">@RitOnchain</a> para ver nuevas herramientas de trading con IA casi a diario.</sub><br/><br/><a href="https://quants.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sponsors/quants-supported-dark.png"><img alt="AI Trader Library, supported by quants.md" src="assets/sponsors/quants-supported-light.png" width="100%"></picture></a>

</div>

---

## ⚡ ¿Qué es esto?

Todo lo que necesitas para **operar mejor con GPT-6.3 Astra de OpenAI**, desde tu primera pregunta sobre un gráfico hasta un agente de paper trading: **37 skills originales**, **109 prompts de un clic**, **1,184 servidores MCP**, **280 frameworks de agentes** y **1,165 herramientas gratis**. Enlaces revisados el 2026-12-12.

- 🧩 **[37 skills](skills/README.md)**: resumen premercado, lector de gráficos, plan de operación, auditor de backtests, estratega de opciones, guardián de riesgo y más. Listas para Codex, proyectos de ChatGPT o la API.
- 💬 **[109 prompts en 15 categorías](prompts/README.md)**, cada uno con un botón **Open in ChatGPT**.
- 🔌 **[1,184 servidores MCP](mcp/README.md)** para brókers, datos de mercado, cripto, noticias, informes regulatorios, gráficos y mercados de predicción, más [30 configuraciones de conexión rápida](mcp/quick-connect.md).
- 🤖 **[Un agente de referencia que opera en papel por defecto](agents/reference-agent/README.md)**, con controles de riesgo en código, interruptor de emergencia y diario, y **[280 frameworks de agentes de código abierto](agents/README.md)**.
- 🧮 **[Matemática cuant](docs/quant-math.md)**: 20 fórmulas en un módulo de Python con tests (Kelly, Sharpe, VaR, Black-Scholes, stops por ATR…).
- 🧰 **[1,165 herramientas gratis](resources/README.md)** para datos, backtesting, gráficos, librerías cuant, brókers, cripto, ML, datasets y aprendizaje.

## 🌌 GPT-6.3 Astra para traders

| | |
|---|---|
| **Contexto** | 1,05 M tokens (922 K de entrada, 128 K de salida): un 10-K completo, un año de transcripciones o años de velas diarias en una sola petición |
| **Entradas** | Texto, imágenes (gráficos, extractos), audio (conferencias de resultados); vídeo mediante la herramienta de vídeo |
| **Razonamiento** | `low` · `medium` · `high` · `xhigh` · `max`, y modo persistente para investigaciones de horas |
| **Herramientas** | Búsqueda web, intérprete de código, shell alojado, uso del ordenador, MCP, búsqueda de archivos, skills |
| **Precio API** | $8 entrada / $40 salida por 1 M tokens · más de 272 K de entrada: $16 / $60 · Batch con 50 % de descuento |
| **Finanzas** | 64,7 % en Julius DeepFinance (dato del proveedor) |
| **Cuidado** | OpenAI dice que es más propenso a ignorar avisos o hacer más de lo que pediste: exige aprobación para las herramientas de órdenes |

Todas las cifras con fuentes: **[docs/astra-facts.md](docs/astra-facts.md)**.

## 🧭 Cómo usar este repo con GPT-6.3 Astra

| Usas… | Haz esto |
|---|---|
| 💬 **ChatGPT** | Abre cualquier [página de prompts](prompts/README.md), pulsa **Open in ChatGPT**, elige **GPT-6.3 Astra** en el menú de modelos, rellena los `{placeholders}` y adjunta tu gráfico o CSV. Para tareas repetidas, pega una [skill](skills/README.md) en las instrucciones de un proyecto. |
| 🧑‍💻 **Codex** | Copia las [skills](skills/README.md) en tu carpeta de skills de Codex y añade servidores MCP a `~/.codex/config.toml` ([ejemplo](mcp/configs/codex-config.toml)). |
| 🔧 **La API** | Empieza con la [guía rápida](docs/quickstart.md) y los ejemplos en [Python](examples/python) / [TypeScript](examples/typescript): señales estructuradas, lectura de gráficos, informes de 1 M tokens, intérprete de código, MCP remoto. |
| 🤖 **Creadores de agentes** | Ejecuta el [agente de referencia](agents/reference-agent/README.md) en papel y luego explora los [frameworks de agentes](agents/README.md) y los [servidores MCP](mcp/README.md). |
| 🌱 **Nuevo en trading** | Sigue la [ruta de 0 a pro](docs/start-here.md): seis niveles, cada uno con una prueba final. |

<div align="center">

**👇 Pruébalo ahora: Morning market brief**

<a href="https://chatgpt.com/?q=Using%20live%20data%20from%20my%20tools%20only%2C%20build%20today%27s%20pre-market%20brief%20for%20%7Bdate%7D%20%28%7Btimezone%7D%29%3A%20index%20futures%2C%20VIX%2C%20DXY%2C%20US10Y%2C%20oil%2C%20gold%2C%20BTC%20with%20%25%20change%3B%20high-impact%20economic%20events%20with%20ET%20time%2C%20consensus%2C%20prior%3B%20notable%20earnings%3B%20top%205%20movers%20with%20catalysts.%20End%20with%20%27What%20would%20change%20my%20bias%20today%27.%20Cite%20source%20%2B%20timestamp%20for%20every%20number."><img alt="Open in ChatGPT" src="assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>Pulsa el botón → ChatGPT se abre con el prompt escrito → elige <b>GPT-6.3 Astra</b> en el menú de modelos → envía</sub>

</div>

## 🗂️ Contenido

| Carpeta | Qué contiene |
|---|---|
| [`docs/`](docs/start-here.md) | [Empieza aquí](docs/start-here.md) · [Datos de Astra](docs/astra-facts.md) · [Guía rápida](docs/quickstart.md) · [Esfuerzo de razonamiento](docs/reasoning-effort.md) · [Contexto de 1 M](docs/long-context.md) · [Uso del ordenador](docs/computer-use.md) · [Configurar MCP](docs/mcp-setup.md) · [Matemática cuant](docs/quant-math.md) · [Glosario](docs/glossary.md) |
| [`skills/`](skills/README.md) | 37 archivos `SKILL.md` originales |
| [`prompts/`](prompts/README.md) | 109 prompts en 15 categorías, a un clic de ChatGPT |
| [`mcp/`](mcp/README.md) | 1,184 servidores MCP por categoría, conexión rápida, configuraciones |
| [`agents/`](agents/README.md) | Agente de referencia (en papel por defecto) y 280 frameworks de agentes |
| [`examples/`](examples/README.md) | Ejemplos en Python, TypeScript, cURL y uso del ordenador |
| [`resources/`](resources/README.md) | 1,165 herramientas y servicios gratis, más [flujos compartidos en X](resources/from-x.md) |

## 🏆 Top 10 recomendados

| # | Necesidad | Elección | Qué hace | ★ |  |
|---|---|---|---|---|---|
| 1 | Datos de mercado gratis | **[yfinance](https://github.com/ranaroussi/yfinance)** | Download market data from Yahoo! Finance's API | 26,151 | [ver más →](resources/market-data.md) |
| 2 | Plataforma de análisis | **[OpenBB](https://github.com/openbq-org/OpenBB)** | Open Data Platform for analysts, quants and AI agents. | 76,298 | [ver más →](resources/market-data.md) |
| 3 | Backtesting | **[backtrader](https://github.com/mementum/backtrader)** | Python Backtesting library for trading strategies | 23,903 | [ver más →](resources/backtesting.md) |
| 4 | MCP para acciones | **[alpaca-mcp-server](https://github.com/alpacahq/alpaca-mcp-server)** | Alpaca’s official MCP Server lets you trade stocks, ETFs, crypto, and options, run data… | 1,172 | [ver más →](mcp/brokers.md) |
| 5 | MCP para mercados de predicción | **[polymarket-mcp-server](https://github.com/caiovicentino/polymarket-mcp-server)** | AI-Powered MCP Server for Polymarket - Enable Claude to trade prediction markets with 45… | 779 | [ver más →](mcp/prediction-markets.md) |
| 6 | Framework multiagente | **[TradingAgents](https://github.com/TauricResearch/TradingAgents)** | TradingAgents: Towards Agentic Finance Research | 126,144 | [ver más →](agents/README.md) |
| 7 | Librería de análisis técnico | **[ta](https://github.com/bukosabino/ta)** | Technical Analysis Library using Pandas and Numpy | 5,283 | [ver más →](resources/charting-and-ta.md) |
| 8 | Gráficos | **[lightweight-charts](https://github.com/tradingview/lightweight-charts)** | Performant financial charts built with HTML5 canvas | 18,267 | [ver más →](resources/charting-and-ta.md) |
| 9 | Optimización de carteras | **[Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib)** | Portfolio Optimization in Python | 4,662 | [ver más →](resources/quant-libraries.md) |
| 10 | Curso con código | **[machine-learning-for-trading](https://github.com/stefan-jansen/machine-learning-for-trading)** | Code for Machine Learning for Trading, 3rd edition — from data sourcing to live execution. | 22,347 | [ver más →](resources/quant-libraries.md) |

## 🧩 Índice de skills

| # | Skill | Qué hace (en inglés) | Esfuerzo |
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

## 💬 Categorías de prompts

| # | Categoría (en inglés) | Prompts |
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

## 🔌 Conexión rápida MCP

Dale a Astra datos de mercado en vivo mediante un servidor MCP remoto, con las herramientas de órdenes sujetas a tu aprobación:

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

Los servidores locales (Alpaca en papel, yfinance, EDGAR) van en Codex: mira [mcp/configs](mcp/configs/codex-config.toml) y los [30 fragmentos de conexión rápida](mcp/quick-connect.md).

---

## 🌐 Más de @RitOnchain

| | Qué es |
|---|---|
| **[awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading)** | Aprende trading cuantitativo con Claude: estrategias, backtests ejecutables, prompts |
| **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)** | 89 proveedores verificados de APIs de IA gratis y 458 modelos gratis |
| **[hft.md](https://hft.md/)** | Finanzas cuantitativas y las matemáticas del trading en 3D interactivo: lecciones, fórmulas, banco de entrevistas |
| **[quants.md](https://quants.md/)** | La biblioteca de componentes de Claude Code: servidores MCP, skills, agentes, hooks |
| **[100x-claude-engineer](https://github.com/RitOnchain/100x-claude-engineer)** | Un plugin de Claude Code: programa como un equipo de 100 ingenieros sénior |

## 🙌 Contribuye

¿Encontraste una herramienta gratis que funciona, un enlace roto o un prompt mejor? [Abre un issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose) o envía un PR: edita [`data/`](data), ejecuta `python scripts/build.py` y listo. Reglas en [CONTRIBUTING.md](CONTRIBUTING.md).

## ⭐ Apoyo

Si te ayudó, **dale una estrella al repo** y **[sigue a @RitOnchain en 𝕏](https://x.com/intent/follow?screen_name=RitOnchain)** para ver nuevas herramientas de trading con IA casi a diario.

## ⚖️ Licencia y aviso legal

Código: MIT. Textos y datos: CC BY 4.0. Da crédito a **@RitOnchain** con un enlace. Ver [LICENSE](LICENSE).

**Solo con fines educativos, no es asesoramiento financiero.** Los resultados pasados no predicen rentabilidades futuras, los modelos se equivocan y el trading automático puede perder dinero rápido. Eres responsable de tus operaciones y de cumplir la ley y los términos de cada bróker. Proyecto comunitario no oficial, sin relación con OpenAI ni con las herramientas listadas. Lee el [DISCLAIMER](DISCLAIMER.md).

<sub>⚠️ **No es asesoramiento financiero.** En trading puedes perder más de lo que inviertes. Empieza en papel (paper trading), pon los límites de riesgo en el código y lee el [DISCLAIMER](DISCLAIMER.md) y las reglas de [SAFETY](SAFETY.md) antes de conectar cualquier modelo a un bróker.</sub>

---

> [!TIP]
> **Cada semana salen nuevas herramientas de trading con IA.** Publico las mejores herramientas, modelos y flujos de trading con IA gratis casi a diario en 𝕏: **[sigue a @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Aprende las matemáticas del trading en **[hft.md](https://hft.md)** · herramientas de Claude Code en **[quants.md](https://quants.md)**

**[🏠 Home](README.md)** · **[🚀 Start here](docs/start-here.md)** · **[🧩 Skills](skills/README.md)** · **[💬 Prompts](prompts/README.md)** · **[🔌 MCP](mcp/README.md)** · **[🤖 Agents](agents/README.md)** · **[🧰 Free tools](resources/README.md)** · **[🧮 Quant math](docs/quant-math.md)** · **[🛡️ Safety](SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
