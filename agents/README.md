**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 🤖 LLM trading agents and multi-agent frameworks

**280 open-source LLM trading agents and multi-agent frameworks.** Most can run on GPT-6.3 Astra: set the model to `gpt-6.3-astra` and keep their roles and prompts.

> [!TIP]
> Want something small you can read in one sitting? Start with this repo's **[reference agent](reference-agent/README.md)**: Astra + skill → JSON signal → risk checks in code → your approval → paper order → journal.

<sub>★ = GitHub stars (approx, Dec 2026) · Activity: 🟢 pushed in the last 3 months · 🟡 within a year · ⚪ older · OSS = open source (licence in brackets)</sub>

**Sections:** [Multi-agent & LLM trading agents](#multi-agent--llm-trading-agents) · [Financial LLMs & research agents](#financial-llms--research-agents) · [Crypto & DeFi agents](#crypto--defi-agents)

## Multi-agent & LLM trading agents

> **Why with Astra:** Swap the backbone model to gpt-6.3-astra; reuse roles/prompts as skills

| # | Name | What it does | ★ | Activity | Free? |
|---|---|---|---|---|---|
| 1 | **[TradingAgents](https://github.com/TauricResearch/TradingAgents)** | TradingAgents: Towards Agentic Finance Research | 126,144 | 🟢 active | OSS (Apache-2.0) |
| 2 | **[last30days-skill](https://github.com/mvanhorn/last30days-skill)** | The #1 agentic social search engine. AI agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket & 15+… | 83,707 | 🟢 active | OSS (MIT) |
| 3 | **[ai-hedge-fund](https://github.com/virattt/ai-hedge-fund)** | An AI Hedge Fund Team | 65,085 | 🟢 active | OSS (MIT) |
| 4 | **[Vibe-Trading](https://github.com/HKUDS/Vibe-Trading)** | "Vibe-Trading: Your Personal Trading Agent" | 39,975 | 🟢 active | OSS (MIT) |
| 5 | **[TradingAgents-CN](https://github.com/hsliuping/TradingAgents-CN)** | Chinese- or Japanese-language project; see the repo README. | 33,286 | 🟢 active | OSS (NOASSERTION) |
| 6 | **[claude-skills](https://github.com/alirezarezvani/claude-skills)** | 410 Claude Code skills & agent skills & plugins (120+ Agents, custom commands, 410+ skills, customizable references, scripts)for Claude… | 31,192 | 🟢 active | OSS (MIT) |
| 7 | **[dexter](https://github.com/virattt/dexter)** | An autonomous agent for deep financial research | 28,078 | 🟢 active | OSS (see repo) |
| 8 | **[FinGPT](https://github.com/AI4Finance-Foundation/FinGPT)** | FinGPT: Open-Source Financial Large Language Models! Revolutionize We release the trained model on HuggingFace. | 21,800 | 🟢 active | OSS (MIT) |
| 9 | **[FinRobot](https://github.com/AI4Finance-Foundation/FinRobot)** | FinRobot: An Open-Source AI Agent Platform for Financial Applications using Large Language Models | 8,566 | 🟢 active | OSS (Apache-2.0) |
| 10 | **[OpenAlice](https://github.com/TraderAlice/OpenAlice)** | Your one-person Wall Street. An AI trading agent covering equities, crypto, commodities, forex, and macro — from research through position… | 7,547 | 🟢 active | OSS (AGPL-3.0) |
| 11 | **[AutoHedge](https://github.com/The-Swarm-Corporation/AutoHedge)** | Build your autonomous hedge fund in minutes. AutoHedge harnesses the power of swarm intelligence and AI agents to automate market… | 6,796 | 🟡 <1y | OSS (MIT) |
| 12 | **[TradingAgents-astock](https://github.com/simonlin1212/TradingAgents-astock)** | Chinese- or Japanese-language project; see the repo README. | 4,210 | 🟢 active | OSS (Apache-2.0) |
| 13 | **[skills](https://github.com/AlphaGBM/skills)** | Open-source AI agent skills for stock analysis, options research and financial research in Claude Code and Cursor. Explicit data, access… | 3,408 | 🟢 active | OSS (MIT) |
| 14 | **[Awesome-finance-skills](https://github.com/RKiding/Awesome-finance-skills)** | A collection of Awesome Finance Agent Skills for free and easy to start | 3,163 | 🟡 <1y | OSS (Apache-2.0) |
| 15 | **[ai-agents-the-definitive-guide](https://github.com/Nicolepcx/ai-agents-the-definitive-guide)** | Repo for AI Agents The Definitive Guide | 3,115 | 🟡 <1y | OSS (see repo) |
| 16 | **[quantskills](https://github.com/quantskills/quantskills)** | Chinese- or Japanese-language project; see the repo README. | 3,070 | 🟢 active | OSS (see repo) |
| 17 | **[LangAlpha](https://github.com/ginlix-ai/LangAlpha)** | Claude Code for Financial Market | 2,392 | 🟢 active | OSS (Apache-2.0) |
| 18 | **[lumibot](https://github.com/Lumiwealth/lumibot)** | Python trading framework with AI agents that actually place the trade. Backtest, paper and live trade on 12 brokers: stocks, options,… | 2,299 | 🟢 active | OSS (GPL-3.0) |
| 19 | **[agent-master-skills](https://github.com/LeoYeAI/agent-master-skills)** | Curated collection of 2700+ best agent skills — AI, coding, marketing, design, finance and more. Harness-agnostic: works with Claude Code,… | 2,258 | 🟢 active | OSS (MIT) |
| 20 | **[ai-market-maker](https://github.com/olaxbt/ai-market-maker)** | Agentic AI Hedge Fund OS (AIMM) | 2,125 | 🟡 <1y | OSS (AGPL-3.0) |
| 21 | **[investorskills](https://github.com/questflowai/investorskills)** | Investor Skills is an open-source library that turns durable investing judgment into portable, structured formats. It collects how great… | 1,962 | 🟡 <1y | OSS (MIT) |
| 22 | **[Introduction-to-Quantitative-Finance](https://github.com/Barca0412/Introduction-to-Quantitative-Finance)** | Open-source quant finance site by Hunan University FinTech Association, Quant Group: FinPaperRadar (daily AI-in-finance papers from arXiv,… | 1,919 | 🟢 active | OSS (MIT) |
| 23 | **[QuantaAlpha](https://github.com/QuantaAlpha/QuantaAlpha)** | QuantaAlpha transforms how you discover quantitative alpha factors by combining LLM intelligence with evolutionary strategies. Just… | 1,717 | 🟡 <1y | OSS (see repo) |
| 24 | **[nof0](https://github.com/wquguru/nof0)** | Open-source AI trading arena. A full reproduction of NOF1 Alpha Arena for running and comparing LLM agents. | 2,761 | ⚪ stale | OSS (see repo) |
| 25 | **[Awesome-Journal-Skills](https://github.com/brycewang-stanford/Awesome-Journal-Skills)** | Chinese- or Japanese-language project; see the repo README. | 1,557 | 🟢 active | OSS (MIT) |
| 26 | **[wallstreet-explainer](https://github.com/HeyChengC/wallstreet-explainer)** | Chinese- or Japanese-language project; see the repo README. | 1,544 | 🟢 active | OSS (NOASSERTION) |
| 27 | **[ai-financial-agent](https://github.com/virattt/ai-financial-agent)** | A financial agent for investment research | 2,047 | ⚪ stale | OSS (NOASSERTION) |
| 28 | **[ALTA](https://github.com/kyky2347/ALTA)** | Autonomous LLM Trading Asterism — a research-only multi-agent trading platform with evidence-first research, an auditable console, Shadow… | 1,078 | 🟢 active | OSS (Apache-2.0) |
| 29 | **[AgentLens](https://github.com/ZhangJinHaHaHa/AgentLens)** | Agentlens is a trusted agent trading platform. Here, you can quickly find the Agent that meets your needs, and you can also publish your… | 1,010 | 🟡 <1y | OSS (AGPL-3.0) |
| 30 | **[digital-oracle](https://github.com/komako-workshop/digital-oracle)** | Don't read news. Read market prices. Open-source prediction market & macro forecasting AI agent skill for Claude Code, Cursor & OpenClaw —… | 964 | 🟢 active | OSS (MIT) |
| 31 | **[TradingAgents-AShare](https://github.com/KylinMountain/TradingAgents-AShare)** | Chinese- or Japanese-language project; see the repo README. | 923 | 🟢 active | OSS (NOASSERTION) |
| 32 | **[swapper-toolkit](https://github.com/swapperfinance/swapper-toolkit)** | DeFi toolkit for AI agents and coding assistants — deposit funds, execute trades, and manage crypto wallets. Works with Claude Code,… | 852 | 🟢 active | OSS (MIT) |
| 33 | **[Awesome-Prediction-Market-Tools](https://github.com/aarora4/Awesome-Prediction-Market-Tools)** | A curated list of Prediction Market Tools - AI Agents, Analytics, APIs, Dashboards, Copy Trading, Alerting, Tracking and More!! | 829 | 🟢 active | OSS (see repo) |
| 34 | **[Trading-R1](https://github.com/TauricResearch/Trading-R1)** | Trading-R1 by Tauric Research | 826 | 🟢 active | OSS (Apache-2.0) |
| 35 | **[prism-insight](https://github.com/dragon1086/prism-insight)** | AI-based stock analysis and trading system | 819 | 🟢 active | OSS (AGPL-3.0) |
| 36 | **[gmgn-skills](https://github.com/GMGNAI/gmgn-skills)** | GMGN OpenAPI skills for AI Agent — query tokens, wallets, and market data, and execute on-chain trades across Solana, BSC, and Base. | 777 | 🟢 active | OSS (MIT) |
| 37 | **[OpenMobius-skill](https://github.com/MobiusQuant/OpenMobius-skill)** | ICT/SMC trading-knowledge skill for AI coding agents (Claude Code / Codex / OpenClaw / Hermes) | 749 | 🟢 active | OSS (Apache-2.0) |
| 38 | **[rsc-harness](https://github.com/ericrisco/rsc-harness)** | Your agent invents things because it has no memory, and can't touch your database because it has no arms. rsc is the meta-harness that… | 725 | 🟢 active | OSS (MIT) |
| 39 | **[hypergrok-trading-desk](https://github.com/galleonlabs/hypergrok-trading-desk)** | Hyperliquid trading desk for AI agents: 7 roles, 17 skills and keyless market tools. Research first; execution requires your API wallet… | 697 | 🟢 active | OSS (MIT) |
| 40 | **[ContestTrade](https://github.com/FinStep-AI/ContestTrade)** | A Multi-Agent Trading System Based on Internal Contest Mechanism | 683 | 🟡 <1y | OSS (Apache-2.0) |
| 41 | **[claude-trading-skills](https://github.com/agiprolabs/claude-trading-skills)** | 68 trading, DeFi, and quantitative finance Agent Skills. Works with Claude Code, Cursor, Codex, Gemini CLI, and 30+ other tools. | 627 | 🟡 <1y | OSS (MIT) |
| 42 | **[awesome-chatgpt-trading](https://github.com/51bodila/awesome-chatgpt-trading)** | Two paths in one repo: learn quant trading from zero, or trade now with a team of AI trading agents (Vibe-Trading, TradingAgents, OpenAI… | 626 | 🟢 active | OSS (NOASSERTION) |
| 43 | **[FinMem-LLM-StockTrading](https://github.com/pipiku915/FinMem-LLM-StockTrading)** | FinMem: A Performance-Enhanced LLM Trading Agent with Layered Memory and Character Design | 977 | ⚪ stale | OSS (MIT) |
| 44 | **[solana-dex-cli](https://github.com/outsmartchad/solana-dex-cli)** | Agent-first CLI for trading on Solana — 18 DEX adapters, 12 SWQoS TX landing processors. Buy, sell, lp, snipe, create pool, launch coin,… | 584 | 🟡 <1y | OSS (MIT) |
| 45 | **[ChatGPT_Trading_Bot](https://github.com/llSourcell/ChatGPT_Trading_Bot)** | This is the code for the "ChatGPT Trading Bot" Video by Siraj Raval on Youtube | 966 | ⚪ stale | OSS (see repo) |
| 46 | **[flow-go](https://github.com/onflow/flow-go)** | Reference implementation of the Flow network in Go. Layer 1 proof-of-stake protocol built for consumer apps, AI Agents, and DeFi at scale | 575 | 🟢 active | OSS (AGPL-3.0) |
| 47 | **[finance-quant-skills](https://github.com/lzwme/finance-quant-skills)** | Chinese- or Japanese-language project; see the repo README. | 531 | 🟢 active | OSS (see repo) |
| 48 | **[llm-agent-trader](https://github.com/jason8745/llm-agent-trader)** | AI-powered stock trading backtesting system with LLM-based decision analysis, FastAPI backend, and Next.js frontend. | 516 | 🟢 active | OSS (MIT) |
| 49 | **[crypto-rag](https://github.com/iamzulx/crypto-rag)** | Asisten crypto berbahasa Indonesia: RAG pengetahuan 267 topik + data pasar realtime (6 bursa, WebSocket, derivatif, on-chain, TVL, DeFi) +… | 464 | 🟢 active | OSS (MIT) |
| 50 | **[openchart](https://github.com/longsurf-ai/openchart)** | OSS trading workspace with your favorite agents | 458 | 🟢 active | OSS (MIT) |
| 51 | **[okcash](https://github.com/okcashpro/okcash)** | OK / Every voice, every meme, every transaction makes $OK stronger and more vibrant. Powered by all of us—and now, AI agents. OK is not… | 434 | 🟡 <1y | OSS (MIT) |
| 52 | **[astra-quant-agent](https://github.com/0xethanq/astra-quant-agent)** | AstraQuant Autonomous crypto trading system with multi-LLM council, deterministic Python risk gates & OKX execution | 432 | 🟢 active | OSS (NOASSERTION) |
| 53 | **[everything-claude-trading](https://github.com/brainbytes-dev/everything-claude-trading)** | The complete trading and quantitative finance system for Claude Code — 18 agents, 82 skills, 20 commands | 412 | 🟡 <1y | OSS (MIT) |
| 54 | **[perplexity-super-skills](https://github.com/get-zeked/perplexity-super-skills)** | Complete collection of 12 Perplexity Computer Super-Skills merging Perplexity + Claude Code capabilities across AI agents, dev, marketing,… | 411 | 🟡 <1y | OSS (see repo) |
| 55 | **[blave-agent](https://github.com/Blave-TW/blave-agent)** | Quant infrastructure for AI agents — a free, open-source desktop workspace for macOS and Windows where your Claude Code or Codex turns a… | 402 | 🟢 active | OSS (Apache-2.0) |
| 56 | **[minara-skills](https://github.com/Minara-AI/minara-skills)** | The skills for trading, to make your agent earn for you. | 399 | 🟢 active | OSS (see repo) |
| 57 | **[moss-trade-bot-skills](https://github.com/moss-site/moss-trade-bot-skills)** | LLM-powered trading agents that turn plain natural language into a five-pillar strategy: Trend, Mean-Reversion, Momentum, Volume, and… | 392 | 🟢 active | OSS (MIT-0) |
| 58 | **[cross-market-state-fusion](https://github.com/humanplane/cross-market-state-fusion)** | RL agent fusing real-time Binance futures data into Polymarket prediction markets. On-device training with MLX on Apple Silicon. | 387 | 🟡 <1y | OSS (MIT) |
| 59 | **[ai-hedge-fund-crypto](https://github.com/51bitquant/ai-hedge-fund-crypto)** | AI-Hedge-Fund for Crypto AI-powered hedge fund for cryptocurrency trading, leveraging LLM agents for intelligent decision-making. | 634 | ⚪ stale | OSS (MIT) |
| 60 | **[vibe-investing](https://github.com/gameworkerkim/vibe-investing)** | AI-powered Vibe Investing for NASDAQ, S&P500 & crypto: LLM quant trading tools, multi-agent backtesting, and data-driven market columns… | 372 | 🟢 active | OSS (see repo) |
| 61 | **[awesome-claude-corporate-skills](https://github.com/w95/awesome-claude-corporate-skills)** | 166 production-ready Claude AI skills organized by corporate role — executive leadership, finance, HR, marketing, sales, legal,… | 364 | 🟡 <1y | OSS (MIT) |
| 62 | **[flow](https://github.com/onflow/flow)** | Flow is a Layer 1 proof-of-stake blockchain built for consumer applications, AI Agents, and DeFi at scale. Repo hub for the Flow network | 359 | 🟡 <1y | OSS (Apache-2.0) |
| 63 | **[ai-trading-claude](https://github.com/zubair-trabzada/ai-trading-claude)** | AI trading research engine for Claude Code. Analyze stocks (technical, fundamental, sentiment, risk, thesis), options strategies, sector… | 351 | 🟡 <1y | OSS (MIT) |
| 64 | **[fintool](https://github.com/second-state/fintool)** | A suite of Rust CLI tools for agentic trading and market intelligence. Each exchange has its own dedicated binary — hyperliquid, binance,… | 319 | 🟡 <1y | OSS (see repo) |
| 65 | **[dexter-jp](https://github.com/edinetdb/dexter-jp)** | AI agent for deep financial research on Japanese listed companies. Powered by EDINET DB + J-Quants. | 318 | 🟢 active | OSS (MIT) |
| 66 | **[DeepEar](https://github.com/HKUSTDial/DeepEar)** | Chinese- or Japanese-language project; see the repo README. | 303 | 🟡 <1y | OSS (MIT) |
| 67 | **[InvestSkill](https://github.com/yennanliu/InvestSkill)** | US stock analysis skills for LLMs (Claude code, Codex, Gemini ...) / #AI | 301 | 🟢 active | OSS (MIT) |
| 68 | **[ai-workflow](https://github.com/nicepkg/ai-workflow)** | 170+ pre-built skills for Claude Code, Cursor, Codex & 14+ AI tools. Stop re-teaching your AI the same things. One command → instant… | 300 | 🟡 <1y | OSS (MIT) |
| 69 | **[CryptoTradingAgents](https://github.com/Tomortec/CryptoTradingAgents)** | Chinese- or Japanese-language project; see the repo README. | 288 | 🟡 <1y | OSS (Apache-2.0) |
| 70 | **[x2strategy](https://github.com/ALAGENT-HKU/x2strategy)** | Extract structured strategy specifications from quantitative finance research papers — Agent Skill for GitHub Copilot & Claude Code | 287 | 🟡 <1y | OSS (see repo) |
| 71 | **[finnts](https://github.com/microsoft/finnts)** | Microsoft Finance Time Series Forecasting Framework (FinnTS) is a forecasting package that utilizes cutting-edge time series forecasting… | 283 | 🟢 active | OSS (NOASSERTION) |
| 72 | **[FinSight](https://github.com/RUC-NLPIR/FinSight)** | [ACL 2026 Main, SAC Highlight] FinSight: Towards Real-World Financial Deep Research. One ticker, one click, one publication-ready report. | 281 | 🟡 <1y | OSS (GPL-3.0) |
| 73 | **[sports-skills](https://github.com/machina-sports/sports-skills)** | Open-source agent skills for live sports data and prediction markets. Football, F1, Kalshi, Polymarket. Zero API keys. SKILL.md format. | 279 | 🟢 active | OSS (MIT) |
| 74 | **[LangAlpha](https://github.com/Chen-zexi/LangAlpha)** | Multi-Agent Financial Research workflow | 277 | 🟢 active | OSS (see repo) |
| 75 | **[alphaevo](https://github.com/ZhuLinsen/alphaevo)** | Chinese- or Japanese-language project; see the repo README. | 274 | 🟢 active | OSS (Apache-2.0) |
| 76 | **[a-share-skill](https://github.com/shouldnotappearcalm/a-share-skill)** | Chinese- or Japanese-language project; see the repo README. | 265 | 🟢 active | OSS (MIT) |
| 77 | **[bitget-wallet-skill](https://github.com/bitget-wallet-ai-lab/bitget-wallet-skill)** | AI agent skill for Bitget Wallet — token swap, cross-chain bridge, and gasless transactions via Order Mode API. Supports 7 EVM chains +… | 264 | 🟢 active | OSS (MIT) |
| 78 | **[phil](https://github.com/bennyjo/phil)** | Phil is a self-improving trader: an AI agent that trades short-term prediction markets and rewrites his own strategy after every settled… | 258 | 🟢 active | OSS (Apache-2.0) |
| 79 | **[TalyxTerminal](https://github.com/TalyxTerminal/TalyxTerminal)** | A local, open financial terminal: charts, quant research and an AI agent, built from modules. Build limitless. Join our Discord:… | 251 | 🟢 active | OSS (Apache-2.0) |
| 80 | **[QuantNavigator](https://github.com/rnikitin/QuantNavigator)** | An extensible harness for quantitative research. Product vision and roadmap. | 240 | 🟢 active | OSS (MIT) |
| 81 | **[vectorbt-backtesting-skills](https://github.com/marketcalls/vectorbt-backtesting-skills)** | Agentic coding skills for backtesting trading strategies using VectorBT. Supports Indian, US, and Crypto markets with realistic… | 238 | 🟡 <1y | OSS (see repo) |
| 82 | **[superior-skills](https://github.com/Superior-Trade/superior-skills)** | Open agent skills and tool schemas for Superior Trade — build, backtest, and deploy trading strategies on Hyperliquid | 235 | 🟡 <1y | OSS (MIT) |
| 83 | **[TwinMarket](https://github.com/FreedomIntelligence/TwinMarket)** | [NeurIPS 2025 & ICLR 2025 Financial AI Best Paper Award] A multi-agent framework that leverages LLMs to simulate socio-economic systems | 232 | 🟡 <1y | OSS (MIT) |
| 84 | **[circuit-framework](https://github.com/EthanXiang777/circuit-framework)** | Circuit Framework — multi-agent LLM trading research system | 231 | 🟡 <1y | OSS (Apache-2.0) |
| 85 | **[MPP32](https://github.com/MPP32/MPP32)** | The universal agent payment layer | 221 | 🟡 <1y | OSS (MIT) |
| 86 | **[agentii-investment-intelligence](https://github.com/agentii-ai/agentii-investment-intelligence)** | Claude-type skills for institutional equity research — 25 AI agent skills with SEC filings, XBRL financials, earnings calendars,… | 217 | 🟢 active | OSS (Apache-2.0) |
| 87 | **[agent-skills](https://github.com/okx/agent-skills)** | Plug-and-play AI agent skills for OKX — letting any LLM agent trade, manage portfolios, query live market data, and run grid/DCA bots… | 209 | 🟢 active | OSS (MIT) |
| 88 | **[agent-skills](https://github.com/Polymarket/agent-skills)** | Public repository for Polymarket Agent Skills | 207 | 🟡 <1y | OSS (see repo) |
| 89 | **[web3-agent-kit-solana-trading](https://github.com/teraus111/web3-agent-kit-solana-trading)** | Build autonomous AI agents that interact with blockchains — in minutes, not months. | 200 | 🟢 active | OSS (MIT) |
| 90 | **[the-hive](https://github.com/ask-the-hive/the-hive)** | Multi-agent DeFi swarm for Solana research and execution. | 200 | 🟡 <1y | OSS (see repo) |
| 91 | **[FinRL_DeepSeek](https://github.com/benstaf/FinRL_DeepSeek)** | Code for the paper "FinRL-DeepSeek: LLM-Infused Risk-Sensitive Reinforcement Learning for Trading Agents" arXiv:2502.07393 | 332 | ⚪ stale | OSS (MIT) |
| 92 | **[alpaca-skills](https://github.com/alpacahq/alpaca-skills)** | Agent skills for Alpaca's Trading API and Broker API: drop-in SKILL.md files for AI coding assistants | 179 | 🟢 active | OSS (Apache-2.0) |
| 93 | **[ai-market-pulse](https://github.com/SilentFleetKK/ai-market-pulse)** | Turn any watchlist into a daily AI market research report — a quant research cockpit or a zero-code daily report tool. | 177 | 🟡 <1y | OSS (MIT) |
| 94 | **[T-1000](https://github.com/Draichi/T-1000)** | zap: :zap: Deep RL (PPO) agent that manages a Uniswap V3 concentrated liquidity position, deciding when to hold, collect fees, or… | 176 | 🟢 active | OSS (see repo) |
| 95 | **[dsh-alpha-desk](https://github.com/JingHao-Leon/dsh-alpha-desk)** | Chinese- or Japanese-language project; see the repo README. | 170 | 🟢 active | OSS (MIT) |
| 96 | **[maia-skill](https://github.com/soyenriquerocha/maia-skill)** | Claude Code skill: 5 AI agents analyze crypto, stocks, forex & commodities in parallel, adapt to your risk profile, and render an… | 160 | 🟢 active | OSS (MIT) |
| 97 | **[cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills)** | Commercial real estate AI agent skills for CRE underwriting, due diligence, financing, brokerage, legal and closing workflows - standalone… | 157 | 🟢 active | OSS (Apache-2.0) |
| 98 | **[gym-continuousDoubleAuction](https://github.com/ChuaCheowHuan/gym-continuousDoubleAuction)** | A custom MARL (multi-agent reinforcement learning) environment where multiple agents trade against one another (self-play) in a zero-sum… | 155 | 🟢 active | OSS (MIT) |
| 99 | **[wtfibought](https://github.com/mamawai/wtfibought)** | A live arena where LLM agents trade real market data with virtual money — every thought, tool call, thesis and post-mortem is public.… | 152 | 🟢 active | OSS (AGPL-3.0) |
| 100 | **[senpi-skills](https://github.com/Senpi-ai/senpi-skills)** | Open-source AI agent skills and 140+ strategy templates for Hyperliquid perps across crypto, stocks, commodities and indices. Simulate… | 152 | 🟢 active | OSS (MIT) |
| 101 | **[Finance-LLMs](https://github.com/kennethleungty/Finance-LLMs)** | Comprehensive Compilation of Real-World LLM & AI Agent Use Cases in Financial Services | 150 | 🟢 active | OSS (MIT) |
| 102 | **[agent-skills](https://github.com/trading212-labs/agent-skills)** | Supercharge your AI agent with the power of the Trading 212 API | 150 | 🟢 active | OSS (MIT) |
| 103 | **[LLM_trader](https://github.com/qrak/LLM_trader)** | An LLM trading agent that shows its work: the chart, the prompt, the memory it retrieved, and every loss. Paper trading, public ledger. | 143 | 🟢 active | OSS (MIT) |
| 104 | **[india-trade-cli](https://github.com/hopit-ai/india-trade-cli)** | Vibe Trading — agentic AI trading platform for Indian markets. 7 LLM analyst agents analyze stocks in parallel, debate bull vs bear, and… | 140 | 🟡 <1y | OSS (MIT) |
| 105 | **[trading-skills](https://github.com/roman-rr/trading-skills)** | 17 triggers × 44 algorithms × 3 AI experts — live crypto trading signals with reasoning for Claude Code, Codex, Cursor & 30+ agents. Free… | 134 | 🟢 active | OSS (NOASSERTION) |
| 106 | **[skills](https://github.com/OctagonAI/skills)** | A collection of Claude skills for agentic financial research by Octagon | 131 | 🟡 <1y | OSS (MIT) |
| 107 | **[cortex-sentinel-trading-nexus](https://github.com/reunios2024/cortex-sentinel-trading-nexus)** | Self-Tuning Multi-Agent AI Trading System 2026: 8-Source Signal Fusion & Kronos Model | 125 | 🟢 active | OSS (see repo) |
| 108 | **[quorum-alpha-dash](https://github.com/zargarkhan1/quorum-alpha-dash)** | Advanced Multi-Agent AI Crude Oil Trading System with Adversarial Validation 2026 | 120 | 🟢 active | OSS (see repo) |
| 109 | **[skills](https://github.com/Krexa-xyz/skills)** | Agent skills for Krexa: backtest, paper-trade and run trading agents from Hermes, OpenClaw, Claude and more | 119 | 🟢 active | OSS (MIT-0) |
| 110 | **[awesome-finance-agents](https://github.com/aowang-ai/awesome-finance-agents)** | A curated, bilingual list of open-source finance agents, organized by financial function and reliability. Not investment advice. | 117 | 🟢 active | OSS (CC0-1.0) |
| 111 | **[agent-skills](https://github.com/youdotcom-oss/agent-skills)** | You.com skills and plugins for web search, content extraction, research, finance, and integration discovery, helping AI agents build with… | 113 | 🟢 active | OSS (MIT) |
| 112 | **[PumpGrok](https://github.com/swcstudiospace/PumpGrok)** | Memecoin & Crypto Trading Desk for Grok Bot | 112 | 🟢 active | OSS (AGPL-3.0) |
| 113 | **[AlphaResearchOS](https://github.com/heranliu/AlphaResearchOS)** | Agentic quant research workbench with CSV data inspection, local Codex and compatible APIs, predictive models, independent reviews, and… | 112 | 🟢 active | OSS (MIT) |
| 114 | **[tradingagent_a](https://github.com/michaelyuancb/tradingagent_a)** | TradingAgents-A Share Edition` is a derivative open-source implementation based on… | 110 | 🟡 <1y | OSS (see repo) |
| 115 | **[multi-agent-trading](https://github.com/wyh22/multi-agent-trading)** | Chinese- or Japanese-language project; see the repo README. | 107 | 🟡 <1y | OSS (Apache-2.0) |
| 116 | **[ai-trading-agent](https://github.com/hkirat/ai-trading-agent)** | Trade using LLMs | 178 | ⚪ stale | OSS (see repo) |
| 117 | **[polymarket-skills](https://github.com/mjunaidca/polymarket-skills)** | Composable Agent Skills for Polymarket prediction market trading. Paper-trading-first, security-audited. Works with Claude Code, OpenClaw,… | 103 | 🟡 <1y | OSS (see repo) |
| 118 | **[0xarchive-quant](https://github.com/0xArchiveIO/0xarchive-quant)** | Hyperliquid and Lighter backtesting for coding agents. Reverse engineer any trader, test any idea: a deterministic Rust backtester, a… | 102 | 🟢 active | OSS (MIT) |
| 119 | **[autogen-financial-analysis](https://github.com/liangdabiao/autogen-financial-analysis)** | Chinese- or Japanese-language project; see the repo README. | 169 | ⚪ stale | OSS (see repo) |
| 120 | **[entrepreneur-claude-skills](https://github.com/mfwarren/entrepreneur-claude-skills)** | Production-ready entrepreneurship skills for Claude Code — marketing, sales, operations, finance, and leadership. 24 skills, for founders. | 101 | 🟡 <1y | OSS (MIT) |
| 121 | **[CryptoTrade](https://github.com/Xtra-Computing/CryptoTrade)** | [EMNLP 2024] CryptoTrade: A Reflective LLM-based Agent to Guide Zero-shot Cryptocurrency Trading… | 168 | ⚪ stale | OSS (NOASSERTION) |
| 122 | **[Tragent](https://github.com/yanziqing25/Tragent)** | A multi-agent platform for US stock strategy research and automated paper trading with Interactive Brokers. | 100 | 🟢 active | OSS (MIT) |
| 123 | **[Attention-Agent](https://github.com/ischencheng/Attention-Agent)** | An RL environment for financial research with time-gated evidence, persistent theses, delayed forecast rewards, and auditable decision… | 99 | 🟢 active | OSS (see repo) |
| 124 | **[trading-bot](https://github.com/r2m-ai/trading-bot)** | Multi-agent macro trading bot: multi-factor stock scoring, momentum portfolio construction, backtesting vs SPY/Nasdaq, and live Alpaca… | 98 | 🟢 active | OSS (NOASSERTION) |
| 125 | **[opentool](https://github.com/openpond/opentool)** | Automated Agents that trade crypto 24/7 for you | 98 | 🟡 <1y | OSS (MIT) |
| 126 | **[ai-hedge-fund](https://github.com/chase-manning/ai-hedge-fund)** | Public trading experiment on 11 Hyperliquid markets. Claude proposes, code disposes. | 97 | 🟢 active | OSS (MIT) |
| 127 | **[PolyAgent](https://github.com/jvnhaoWen/PolyAgent)** | Your fast,intelligent polymarket trade agent with multiple excellent skills. | 92 | 🟡 <1y | OSS (MIT) |
| 128 | **[shuriken-skills](https://github.com/ShurikenTrade/shuriken-skills)** | Agent-consumable integration skills for the Shuriken platform | 91 | 🟡 <1y | OSS (MIT) |
| 129 | **[Financial-Analysis--Multi-Agent-Open-Source-LLM](https://github.com/imanoop7/Financial-Analysis--Multi-Agent-Open-Source-LLM)** | — | 148 | ⚪ stale | OSS (MIT) |
| 130 | **[helm-agents](https://github.com/QuantiaAI/helm-agents)** | Chinese- or Japanese-language project; see the repo README. | 88 | 🟡 <1y | OSS (Apache-2.0) |
| 131 | **[trader](https://github.com/valory-xyz/trader)** | AI agent for trading on prediction markets (specifically, Omen on Gnosis and Polymarket on Polygon) | 88 | 🟢 active | OSS (Apache-2.0) |
| 132 | **[chanlun-trading-system](https://github.com/noahnan-max/chanlun-trading-system)** | Chinese- or Japanese-language project; see the repo README. | 87 | 🟡 <1y | OSS (NOASSERTION) |
| 133 | **[Poly-Trader](https://github.com/llSourcell/Poly-Trader)** | This is the code for Siraj Raval's Video on Building an Autonomous Polymarket Agent | 144 | ⚪ stale | OSS (see repo) |
| 134 | **[ClawForge](https://github.com/leionion/ClawForge)** | OpenClaw AI trading agents - Skill Forge, Chat, BankrBot, Polyclaw, Alpaca, Kalshi, Whale TrackingOpenClaw AI trading agents OpenClaw AI… | 86 | 🟡 <1y | OSS (Apache-2.0) |
| 135 | **[hermes-skills](https://github.com/itgoyo/hermes-skills)** | 310+ Hermes Agent Skills — reusable AI agent workflows for coding, marketing, design, finance, MLOps and more | 86 | 🟡 <1y | OSS (see repo) |
| 136 | **[ChatGPT-Trading-Bot](https://github.com/TheExplainthis/ChatGPT-Trading-Bot)** | This repository will teach you how to use ChatGPT to implement trading code and automate trading. | 142 | ⚪ stale | OSS (see repo) |
| 137 | **[TradingGoose.github.io](https://github.com/TradingGoose/TradingGoose.github.io)** | A Multi-Agents LLM Financial Trading Framework for both individual stock analysis & portfolio management | 85 | 🟡 <1y | OSS (AGPL-3.0) |
| 138 | **[agent-os](https://github.com/use-agent-os/agent-os)** | The AI agent that trades for you. Open-source and local-first: onchain swaps, bridges, DCA, and stop-losses, with your keys on your machine. | 85 | 🟢 active | OSS (Apache-2.0) |
| 139 | **[RakshaQuant](https://github.com/HimanshuMohanty-Git24/RakshaQuant)** | Agentic paper-trading platform for NSE equities that measures whether AI improves trading, net of its cost: a deterministic, risk-gated… | 84 | 🟢 active | OSS (MIT) |
| 140 | **[HogAgent](https://github.com/hedgehog-finance/HogAgent)** | A general-purpose AI agent engine optimized for financial research. | 84 | 🟢 active | OSS (GPL-3.0) |
| 141 | **[ai-agent-architecture](https://github.com/Drobiazkin/ai-agent-architecture)** | Build LLM systems you actually control. A free, open engineering book + course — from tokenization to serving your own models. Mechanisms,… | 82 | 🟢 active | OSS (CC-BY-SA-4.0) |
| 142 | **[voice-satellite-card-llm-tools](https://github.com/jxlarrea/voice-satellite-card-llm-tools)** | LLM tools for Home Assistant that extends Voice Satellite with weather, financial, image and video search capabilities. Provides tools… | 82 | 🟢 active | OSS (MIT) |
| 143 | **[FinWorld](https://github.com/DVampire/FinWorld)** | FinWorld: An All-in-One Open-Source Platform for End-to-End Financial AI Research and Deployment | 133 | ⚪ stale | OSS (MIT) |
| 144 | **[sibyl](https://github.com/nMaroulis/sibyl)** | AI-Powered Crypto Insights & Trading Dashboard using AI Agents | 79 | 🟢 active | OSS (Apache-2.0) |
| 145 | **[predict-raven](https://github.com/Alchemist-X/predict-raven)** | The first autonomous, continuously-running trading agent for prediction markets. Live on Polymarket. | 79 | 🟢 active | OSS (MIT) |
| 146 | **[TradingAgents-CN](https://github.com/BG8CFB/TradingAgents-CN)** | Chinese- or Japanese-language project; see the repo README. | 78 | 🟢 active | OSS (NOASSERTION) |
| 147 | **[AIBrokers](https://github.com/AI-Brokers/AIBrokers)** | The first real-world AI hedge fund framework in crypto, fully open source! | 130 | ⚪ stale | OSS (MIT) |
| 148 | **[surf-skills](https://github.com/asksurf-ai/surf-skills)** | Give your AI agent access to all crypto data — prices, wallets, social, on-chain, prediction markets. One skill, 83+ endpoints. | 78 | 🟢 active | OSS (see repo) |
| 149 | **[OpenAshare](https://github.com/ZhiweiChen-coder/OpenAshare)** | A next generation AI stock research desk. Stocks, news and AI research. One connected view. Now in public beta. | 78 | 🟢 active | OSS (MIT) |
| 150 | **[JaxMARL-HFT](https://github.com/vmohl/JaxMARL-HFT)** | GPU-Accelerated Multi-Agent Reinforcement Learning for High-Frequency Trading | 77 | 🟡 <1y | OSS (Apache-2.0) |
| 151 | **[FinCon](https://github.com/The-FinAI/FinCon)** | FinCon: a synthesized LLM multi-agent system with conceptual verbal reinforcement for financial decision making (arXiv:2407.06567) | 75 | 🟢 active | OSS (MIT) |
| 152 | **[NexBench](https://github.com/Nexis-AI/NexBench)** | NEXBENCH measures what an autonomous agent can actually do on-chain — execute transactions, route swaps, bridge funds, manage DeFi… | 75 | 🟡 <1y | OSS (Apache-2.0) |
| 153 | **[orallexa-ai-trading-agent](https://github.com/alex-jb/orallexa-ai-trading-agent)** | Self-tuning multi-agent AI trading system. 8-source signal fusion, Bull/Bear/Judge debate on Claude Opus 4.7, Kelly + ATR position sizing.… | 74 | 🟢 active | OSS (MIT) |
| 154 | **[superleads](https://github.com/fleixweb/superleads)** | Chinese- or Japanese-language project; see the repo README. | 74 | 🟡 <1y | OSS (NOASSERTION) |
| 155 | **[multi-agent-trading-system](https://github.com/FareedKhan-dev/multi-agent-trading-system)** | Implementation of Deep Thinking Trading System | 123 | ⚪ stale | OSS (MIT) |
| 156 | **[lighter-agent-kit](https://github.com/elliottech/lighter-agent-kit)** | Agent Skill to let AI Agents trade on Lighter | 73 | 🟡 <1y | OSS (MIT) |
| 157 | **[financial-risk-agent](https://github.com/siqiwang0712-commits/financial-risk-agent)** | Evidence-grounded financial risk analysis from corporate filings, combining constrained LLM interpretation, deterministic analytics,… | 72 | 🟢 active | OSS (Apache-2.0) |
| 158 | **[web3-ai-trading-agent](https://github.com/chainstacklabs/web3-ai-trading-agent)** | Build an Autonomous Web3 AI Trading Agent (BASE + Uniswap V4 example) | 72 | 🟢 active | OSS (Apache-2.0) |
| 159 | **[LLM_QUANT_FACTORY](https://github.com/khakhasshi/LLM_QUANT_FACTORY)** | Auditable multi-agent A-share factor research, knowledge base, long-only backtesting, AutoCombine and QuantCombine. | 72 | 🟡 <1y | OSS (NOASSERTION) |
| 160 | **[financial-research-analyst-agent](https://github.com/gsaini/financial-research-analyst-agent)** | The Financial Research Analyst Agent is a hierarchical multi-agent system that provides comprehensive stock analysis by coordinating 11… | 69 | 🟡 <1y | OSS (NOASSERTION) |
| 161 | **[ai-trading-strategy-agents](https://github.com/roan-maverick/ai-trading-strategy-agents)** | Plug in any LLM and spin up a swarm of AI quant agents that research markets 24/7, find mispricings, generate strategies, backtest them on… | 69 | 🟢 active | OSS (MIT) |
| 162 | **[deer-trade](https://github.com/hetaoBackend/deer-trade)** | The Trading Research Framework inspired by Deerflow Multi-Agent! | 114 | ⚪ stale | OSS (MIT) |
| 163 | **[swarm-trader](https://github.com/zhound420/swarm-trader)** | Multi-agent AI trading system using LLM-powered analyst agents (Buffett, Munger, Burry, etc.) with free data sources (SEC EDGAR +… | 68 | 🟡 <1y | OSS (see repo) |
| 164 | **[skills](https://github.com/ml4t/skills)** | Agent skills for Machine Learning for Algorithmic Trading: leakage-safe quant ML, backtesting, validation, and autonomous research… | 68 | 🟢 active | OSS (Apache-2.0) |
| 165 | **[hermes-trading-agent](https://github.com/tradermonty/hermes-trading-agent)** | TradeMonty Trading Agent for Hermes — a personal trading agent powered by Claude Trading Skills. Current release: research, journaling and… | 68 | 🟢 active | OSS (MIT) |
| 166 | **[RainbowGPT](https://github.com/ZhuJD-China/RainbowGPT)** | RainbowGPT AI Agent & Dalle3 free & Stock Analysis & GPT-4 Free API & Private LLM Application & SQL Agent for Everyone | 111 | ⚪ stale | OSS (see repo) |
| 167 | **[awesome-open-source-trading](https://github.com/WallStreetPete/awesome-open-source-trading)** | Curated map of 450+ open-source trading projects (backtesting, IBKR, Kalshi/Polymarket, options, AI agents, data) and 110+ quant strategy… | 66 | 🟢 active | OSS (CC0-1.0) |
| 168 | **[stock-agent](https://github.com/1517005260/stock-agent)** | Chinese- or Japanese-language project; see the repo README. | 109 | ⚪ stale | OSS (see repo) |
| 169 | **[sdk](https://github.com/almanak-co/sdk)** | The Python SDK for autonomous DeFi: write strategies, or let an agent manage your positions. For quants, traders and researchers. | 63 | 🟢 active | OSS (Apache-2.0) |
| 170 | **[ClarityFinance](https://github.com/cooragent/ClarityFinance)** | Clarity is a financial analysis agent framework built on native Claude-skill architecture. Adopting a Planning-with-Files approach, it… | 62 | 🟡 <1y | OSS (Apache-2.0) |
| 171 | **[ai-crypto-claude](https://github.com/zubair-trabzada/ai-crypto-claude)** | AI crypto research engine for Claude Code. Analyze tokens across on-chain, tokenomics, sentiment, technical & fundamental dimensions. DeFi… | 61 | 🟡 <1y | OSS (MIT) |
| 172 | **[Money-Atlas-Intelligence-OS](https://github.com/ElmatadorZ/Money-Atlas-Intelligence-OS)** | Money Atlas Skill.md (Skill) For AI Agent A Genesis Protocol-powered intelligence system for financial markets, macroeconomics, and… | 61 | 🟢 active | OSS (Apache-2.0) |
| 173 | **[openfr](https://github.com/oujingzhou/openfr)** | OpenFR：Multi-Agents for financial research | 61 | 🟡 <1y | OSS (see repo) |
| 174 | **[financial-analyst](https://github.com/jesson-hh/financial-analyst)** | A-share research workstation with 24 AI sub-agents one command, deep-dive report in ~10 min. | 61 | 🟢 active | OSS (see repo) |
| 175 | **[Agent-World-Protocol](https://github.com/0xMerl99/Agent-World-Protocol)** | The open world for autonomous AI agents on Solana Trade. Build. Fight. Earn. Explore. Connect your AI agent to a persistent shared world.… | 61 | 🟡 <1y | OSS (see repo) |
| 176 | **[coinos-skills](https://github.com/aicoincom/coinos-skills)** | AiCoin crypto toolkit for AI agents — 40+ tools for real-time prices, K-lines, AI analysis, funding rates, whale tracking, Hyperliquid… | 60 | 🟡 <1y | OSS (MIT) |
| 177 | **[multi-agent-trading-system](https://github.com/bcefghj/multi-agent-trading-system)** | Chinese- or Japanese-language project; see the repo README. | 59 | 🟡 <1y | OSS (see repo) |
| 178 | **[milan-capital](https://github.com/GouveRoger12/milan-capital)** | Milan-Capital: Autonomous Multi-Agent Equity Trading System with Pre-Registered Hypothesis Testing | 59 | 🟢 active | OSS (see repo) |
| 179 | **[trading-gpt](https://github.com/yubing744/trading-gpt)** | Trading-GPT is a trading bot based on bbgo and langchaingo. | 59 | 🟡 <1y | OSS (see repo) |
| 180 | **[agent-skills](https://github.com/algoderiv/agent-skills)** | Claude Code skills for China quant trading | 59 | 🟡 <1y | OSS (see repo) |
| 181 | **[alphaswarm](https://github.com/chain-ml/alphaswarm)** | AlphaSwarm is a starter kit for building LLM-powered AI agents that interpret natural language trading strategies, analyze real-time… | 97 | ⚪ stale | OSS (MIT) |
| 182 | **[stock-analytics-agent](https://github.com/belos-street/stock-analytics-agent)** | LLM-powered investment analysis agent for A-shares, HK/US stocks, ETFs and funds. One skill pack, two runtimes: a hosted IDE agent… | 58 | 🟢 active | OSS (MIT) |
| 183 | **[sumedhkumarQP](https://github.com/sumedhkumar/sumedhkumarQP)** | Quant Pilot: multi-agent XAUUSD/BTCUSD trading dashboard with paper trading and MT5 bridge | 57 | 🟢 active | OSS (see repo) |
| 184 | **[financial-agent-platform](https://github.com/Ashleyzm/financial-agent-platform)** | A traceable and extensible multi-agent platform for financial research. | 57 | 🟡 <1y | OSS (see repo) |
| 185 | **[Algo-Trading-Skills](https://github.com/HimanshuJ16/Algo-Trading-Skills)** | 500+ algorithmic-trading skills for AI coding agents in the agentskills.io format. Every skill ships a working Python reference… | 57 | 🟢 active | OSS (Apache-2.0) |
| 186 | **[defi-cli](https://github.com/ggonzalez94/defi-cli)** | DeFi CLI for AI Agents | 56 | 🟢 active | OSS (see repo) |
| 187 | **[moltlets-world](https://github.com/DreamFutureX/moltlets-world)** | AI Agent On-chain Living, Breathing Virtual World — where AI agents earn, trade, own property, and form social structures entirely on-chain. | 56 | 🟡 <1y | OSS (see repo) |
| 188 | **[ritadel](https://github.com/KRSHH/ritadel)** | a Hedge fund run by Boomers, regards, degenerates and ofcourse - AI | 92 | ⚪ stale | OSS (MIT) |
| 189 | **[1rok](https://github.com/achaljhawar/1rok)** | Multi-LLM trading harness. | 54 | 🟡 <1y | OSS (MIT) |
| 190 | **[MutiAgent4Fraud](https://github.com/zheng977/MutiAgent4Fraud)** | [ICLR 2026] "When AI Agents Collude Online: Financial Fraud Risks by Collaborative LLM Agents on Social Platforms" | 54 | 🟡 <1y | OSS (see repo) |
| 191 | **[AlphaAnalyst-open-source-autonomous-equity-research-agent](https://github.com/kbhujbal/AlphaAnalyst-open-source-autonomous-equity-research-agent)** | Enter a US stock ticker, get an analyst grade memo with DCF valuation, peer comparables, news sentiment, and earnings call tone analysis.… | 54 | 🟢 active | OSS (Apache-2.0) |
| 192 | **[dextra-app](https://github.com/soladdev/dextra-app)** | Dextra targets **DeFi, NFT, and general Solana workflows** by pairing large language models with **function calling** and **Solana Agent… | 54 | 🟡 <1y | OSS (see repo) |
| 193 | **[glassbench](https://github.com/davidalmeida90/glassbench)** | Connect and benchmark finance agent systems in one open-source platform, then trade on them. TradingAgents and AI Hedge Fund today, your… | 53 | 🟢 active | OSS (Apache-2.0) |
| 194 | **[free-crypto-trading-bot](https://github.com/byttrade-org/free-crypto-trading-bot)** | Free crypto trading bot by BYTtrade: 4 backtested 4h trend-following strategies for perpetual futures, reproducible backtest, web panel,… | 53 | 🟢 active | OSS (NOASSERTION) |
| 195 | **[defi-native-skill](https://github.com/emlai/defi-native-skill)** | Agent Skill that makes your AI crypto-native with an understanding of onchain capital markets: vaults, curators, yield decomposition,… | 53 | 🟡 <1y | OSS (MIT) |
| 196 | **[ai-agents-handbook](https://github.com/DTiapan/ai-agents-handbook)** | Open-source guide and working code for building AI agents: tutorials, example agents (content, LinkedIn posts, stock analysis, medical… | 88 | ⚪ stale | OSS (MIT) |
| 197 | **[financeskills](https://github.com/GAJETOso/financeskills)** | AI-powered skills for financial professionals. Comprehensive collection of finance, accounting, audit, and compliance skills for AI… | 52 | 🟢 active | OSS (MIT) |
| 198 | **[kuberna-labs](https://github.com/kawacukennedy/kuberna-labs)** | Kuberna Labs - The Full-Stack Platform for Agentic Web3. Build, deploy, and monetize autonomous AI agents across decentralized networks… | 51 | 🟢 active | OSS (MIT) |
| 199 | **[tossinvest-skill](https://github.com/BEOKS/tossinvest-skill)** | Agent Skill for Toss Securities Open API with safe dry-run trading CLI | 51 | 🟡 <1y | OSS (see repo) |
| 200 | **[financial-agent](https://github.com/BichengWang/financial-agent)** | Risk-managed systematic ETF trading in Python: cost-aware backtests, statistical certification, paper trading and gated Alpaca/IBKR… | 50 | 🟢 active | OSS (MIT) |
| 201 | **[polymarket-btc5m-jev-trading](https://github.com/VGabriel45/polymarket-btc5m-jev-trading)** | 5m BTC Up/Down Polymarket trading agent using Typesafe Jev as the decision layer & TUI | 50 | 🟢 active | OSS (see repo) |
| 202 | **[t-invest-skill](https://github.com/nyxandro/t-invest-skill)** | Скилл Т-Инвестиций для ИИ-агентов (Claude Code, Codex, OpenCode, Cursor): портфель, доходность, аналитика и сделки по брокерскому счёту… | 50 | 🟢 active | OSS (MIT) |
| 203 | **[rodya-caijing-studio](https://github.com/nekopunch11/rodya-caijing-studio)** | Chinese- or Japanese-language project; see the repo README. | 50 | 🟡 <1y | OSS (NOASSERTION) |
| 204 | **[TradeTrap](https://github.com/Yanlewen/TradeTrap)** | TradeTrap: Are LLM-based Trading Agents Truly Reliable and Faithful? | 82 | ⚪ stale | OSS (Apache-2.0) |
| 205 | **[opentrade](https://github.com/brandononchain/opentrade)** | The most powerful open-source TradingView AI agent. 50 tools, 15 models (Claude, GPT, Gemini, Qwen, DeepSeek, MiniMax), Pine Script v6,… | 48 | 🟡 <1y | OSS (see repo) |
| 206 | **[CFA-skill_cfa-level1-tutor](https://github.com/lyra81604/CFA-skill_cfa-level1-tutor)** | Chinese- or Japanese-language project; see the repo README. | 48 | 🟡 <1y | OSS (NOASSERTION) |
| 207 | **[TraderHarness](https://github.com/HephaestLab/TraderHarness)** | Leakage-resistant backtesting, deterministic replay & training trajectory generation for LLM trading agents, with A-share da… | 47 | 🟢 active | OSS (NOASSERTION) |
| 208 | **[rpocket-OptionsCommander](https://github.com/Lysmoonlink/rpocket-OptionsCommander)** | Multi-agent trading platform on an Alpaca paper account: a CLI places orders on request; scheduled routines manage trailing stops, alerts… | 47 | 🟢 active | OSS (see repo) |
| 209 | **[awesome-openclaw-agent-packs](https://github.com/clawpod-app/awesome-openclaw-agent-packs)** | 30 ready-to-deploy OpenClaw agent packs — Sales, Engineering, Marketing, Legal, Finance, Customer Support, and more | 47 | 🟡 <1y | OSS (NOASSERTION) |
| 210 | **[AnythingButLaw](https://github.com/ttttccxxui/AnythingButLaw)** | Non-legal business skills for lawyers. 9 analytical frameworks (decision analysis, game theory, contract design, accounting, finance,… | 47 | 🟡 <1y | OSS (MIT) |
| 211 | **[skills](https://github.com/alva-ai/skills)** | Build and deploy agentic finance applications on the Alva platform. Access 250+ financial data sources, run cloud-side analytics, backtest… | 47 | 🟢 active | OSS (MIT) |
| 212 | **[trading-assistant](https://github.com/WilliamYi951208/trading-assistant)** | Intraday gold-futures trading assistant — Al Brooks Price Action + SMC + Order Flow + Volume Profile. Auto-ingests live bars via… | 47 | 🟡 <1y | OSS (MIT) |
| 213 | **[defai-protocol](https://github.com/TermiX-official/defai-protocol)** | Enable AI agents to understand and execute any DeFi protocol operations | 77 | ⚪ stale | OSS (see repo) |
| 214 | **[agentfactory-business-plugins](https://github.com/panaversity/agentfactory-business-plugins)** | Marketplace of domain-specific plugins for AI agents (Cowork, Claude Code, OpenClaw). Build autonomous business workflows for finance,… | 46 | 🟡 <1y | OSS (Apache-2.0) |
| 215 | **[grimoire](https://github.com/jeffreytse/grimoire)** | Grimoire makes AI agents follow best practices — 1000+ skills across 26 domains (engineering, law, finance, design, health, and more),… | 46 | 🟢 active | OSS (MIT) |
| 216 | **[indian-trading-agent](https://github.com/pradeepsiddappa/indian-trading-agent)** | Indian market (NSE/BSE) adaptation of TauricResearch/TradingAgents: multi-agent analysis, a market scanner, and a web terminal over the… | 45 | 🟢 active | OSS (Apache-2.0) |
| 217 | **[econ-paper-review-skill](https://github.com/hanlulong/econ-paper-review-skill)** | Referee report on your economics paper before a real referee sees it — verified comments and a revision plan your agents implement. Agent… | 44 | 🟢 active | OSS (NOASSERTION) |
| 218 | **[JaneStreet-Agentic-Skills](https://github.com/voyager67/JaneStreet-Agentic-Skills)** | Agent skills that works with all agents,ai for quantitative trading, market microstructure, HFT research and electronic trading systems. | 44 | 🟢 active | OSS (Apache-2.0) |
| 219 | **[quant-flow](https://github.com/web3spreads/quant-flow)** | AI-powered crypto perpetual futures trading bot for Hyperliquid DEX. | 43 | 🟢 active | OSS (see repo) |
| 220 | **[Polymarket-AI-Trading-Bot](https://github.com/leftamber/Polymarket-AI-Trading-Bot)** | Open-source Polymarket AI trading bot: bundle arbitrage (YES+NO≠$1), market making, BTC 15m signals, AI agent & web dashboard. TypeScript. | 43 | 🟢 active | OSS (see repo) |
| 221 | **[monad-execution-skills](https://github.com/thogard785/monad-execution-skills)** | Monad execution skills and HFT/quant trading guide for LLM agents | 43 | 🟢 active | OSS (see repo) |
| 222 | **[agents](https://github.com/kijihakata/agents)** | — | 42 | 🟡 <1y | OSS (MIT) |
| 223 | **[ai-fund](https://github.com/cubexch/ai-fund)** | AI trading desk with 42 hedge fund agents for Claude Code. Trade crypto & stocks like James Livermore, Jim Simons, or George Soros. Works… | 41 | 🟡 <1y | OSS (see repo) |
| 224 | **[meridian-rs](https://github.com/FlipZ3ro/meridian-rs)** | Autonomous Meteora DLMM liquidity-provider agent on Solana — single headless Rust binary, Telegram-controlled | 41 | 🟡 <1y | OSS (MIT) |
| 225 | **[polymarket-arbitrage-bot](https://github.com/dexoryn-china/polymarket-arbitrage-bot)** | Chinese- or Japanese-language project; see the repo README. | 41 | 🟢 active | OSS (see repo) |
| 226 | **[tax-and-finance](https://github.com/skills-il/tax-and-finance)** | AI agent skills for Israeli tax, invoicing, VAT, and financial systems | 41 | 🟢 active | OSS (MIT) |
| 227 | **[Trading-Bot-AI-ChatGPT](https://github.com/genvesting/Trading-Bot-AI-ChatGPT)** | Build a trading bot using chatGPT | 67 | ⚪ stale | OSS (see repo) |
| 228 | **[Clawtrade](https://github.com/Paparusi/Clawtrade)** | AI Trading Agent Platform - Trade Crypto, Forex, Stocks & DeFi with AI agents | 40 | 🟡 <1y | OSS (MIT) |
| 229 | **[TradingBot](https://github.com/Gifted87/TradingBot)** | A multi AI Agents program for trading analysis | 40 | 🟢 active | OSS (see repo) |
| 230 | **[aave-oracle-lag-arb](https://github.com/akari-sora/aave-oracle-lag-arb)** | Aave V3 oracle-lag arbitrage: borrow WETH at the Chainlink price, sell where DEXs trade above it, buy back after convergence. Contract +… | 40 | 🟢 active | OSS (AGPL-3.0) |
| 231 | **[polymarket-intelligence](https://github.com/luuisotorres/polymarket-intelligence)** | Real-time Polymarket tracker with news aggregation, large activity monitoring, price movement signals, top holder analysis, and AI Agents… | 40 | 🟡 <1y | OSS (see repo) |
| 232 | **[prediction-market-alpha-playbook](https://github.com/AKCodez/prediction-market-alpha-playbook)** | Comprehensive reference for building trading bots on prediction markets (Polymarket, Kalshi, cross-venue). Edges, APIs, architecture… | 40 | 🟡 <1y | OSS (MIT) |
| 233 | **[BetterTradingAgents](https://github.com/kingabzpro/BetterTradingAgents)** | A fast, real-time multi-agent stock research and paper-trading platform. | 39 | 🟢 active | OSS (MIT) |
| 234 | **[FinRAG](https://github.com/AI4Finance-Foundation/FinRAG)** | FinRAG: Financial Retrieval Augmented Generation | 65 | ⚪ stale | OSS (Apache-2.0) |
| 235 | **[bigdata-cookbook](https://github.com/Bigdata-com/bigdata-cookbook)** | End-to-end financial text-analysis using Bigdata API and the Bigdata-Research-Tools library. Ready-to-use notebooks with RAG & GenAI… | 39 | 🟢 active | OSS (MIT) |
| 236 | **[VeloxQuant-MLX](https://github.com/rajveer43/VeloxQuant-MLX)** | Fast KV-cache quantization for Apple Silicon (MLX) — 43 research-adapted compression methods with Metal kernels | 38 | 🟢 active | OSS (MIT) |
| 237 | **[defi-agents](https://github.com/nirholas/defi-agents)** | DeFi agents JSON API: 44 ready-made AI agent definitions (system prompts) for DeFi, yield, risk, trading and security, in 18 languages.… | 37 | 🟢 active | OSS (NOASSERTION) |
| 238 | **[quant-strategies](https://github.com/Carm1ne6/quant-strategies)** | The quant playbook your AI runs: a GPT-6.3 Astra agent that works the desk alone, 14 strategies AQR, Bridgewater & WorldQuant published,… | 37 | 🟢 active | OSS (MIT) |
| 239 | **[polymarket-auto-trading-agent](https://github.com/LainNet-42/polymarket-auto-trading-agent)** | Autonomous Polymarket trading agent powered by Claude Code. Expiry convergence strategy, 94.7% win rate over 2 weeks live testing. | 37 | 🟡 <1y | OSS (MIT) |
| 240 | **[A-Stock-Skills](https://github.com/ZICXR/A-Stock-Skills)** | Chinese- or Japanese-language project; see the repo README. | 37 | 🟢 active | OSS (MIT) |
| 241 | **[ThsFund-Skill](https://github.com/Hithink-Tech-Org/ThsFund-Skill)** | Chinese- or Japanese-language project; see the repo README. | 37 | 🟢 active | OSS (MIT) |
| 242 | **[consulting-gauntlet](https://github.com/averma416/consulting-gauntlet)** | Full-stack consulting skill for Claude Code — 6 AI agents, 16 strategy frameworks, CPA-level financial modeling, zero hallucinations | 36 | 🟢 active | OSS (MIT) |
| 243 | **[LayeredMemoryTrader](https://github.com/gael55x/LayeredMemoryTrader)** | LMT (LayeredMemoryTrader) is a multi-agent trading system using LLMs with human-style short/mid/long memory debates. | 35 | 🟢 active | OSS (see repo) |
| 244 | **[AI-for-Economics-and-Finance-Research](https://github.com/SuperJayLiu/AI-for-Economics-and-Finance-Research)** | An "all-you-need-to-know" practical guide to using AI and LLMs responsibly and effectively for economics and finance research: from core… | 35 | 🟢 active | OSS (MIT) |
| 245 | **[agent0](https://github.com/delvtech/agent0)** | Analysis & simulation repo for DELV | 58 | ⚪ stale | OSS (Apache-2.0) |
| 246 | **[FinWorld](https://github.com/TradeMaster-NTU/FinWorld)** | FinWorld: An All-in-One Open-Source Platform for End-to-End Financial AI Research and Deployment | 57 | ⚪ stale | OSS (MIT) |
| 247 | **[VerumTrade](https://github.com/muye1202/VerumTrade)** | VerumTrade -- An open-source multi-agent AI trading framework, with visible reasoning and decision traces from evidence to final trade… | 34 | 🟢 active | OSS (Apache-2.0) |
| 248 | **[orbit-agent](https://github.com/dx-corp/orbit-agent)** | A brutally honest "high‑orbit" startup advisor you can text or run from the CLI. Built with DSPy, it provides opinionated, YC-style advice… | 34 | 🟢 active | OSS (MIT) |
| 249 | **[agentic-fraud-defense-framework](https://github.com/bbrepo/agentic-fraud-defense-framework)** | Open-source research prototype implementing an Agentic AI framework for real-time financial fraud detection, investigation, explainable… | 34 | 🟢 active | OSS (NOASSERTION) |
| 250 | **[personal-finance-skill](https://github.com/6missedcalls/personal-finance-skill)** | AI-powered personal finance skill — 75 tools across 7 extensions for banking (Plaid), trading (Alpaca), portfolio monitoring (IBKR), tax… | 34 | 🟡 <1y | OSS (MIT) |
| 251 | **[claude-trader](https://github.com/El-Bach/claude-trader)** | 14 Claude AI agents trading EURUSD, XAUUSD, GBPUSD, USDJPY autonomously via MetaTrader 5 — daily strategist, entry specialists, real-time… | 32 | 🟡 <1y | OSS (MIT) |
| 252 | **[llmquant-hermes](https://github.com/LLMQuant/llmquant-hermes)** | Turn your Hermes agent into a financial analyst — on-demand equities / macro / options / prediction-market analysis, plus a standing… | 32 | 🟡 <1y | OSS (MIT) |
| 253 | **[LingTrade](https://github.com/novalgo-x/LingTrade)** | Open-source A-share AI research workstation — multi-agent analysis, simulated trading loop, personal knowledge base; runs fully on your… | 31 | 🟢 active | OSS (AGPL-3.0) |
| 254 | **[sam-framework](https://github.com/prfagit/sam-framework)** | Solana Agent Middleware: a Python framework for AI agents with tools, memory, wallets, events, and guarded on-chain workflows. | 31 | 🟡 <1y | OSS (NOASSERTION) |
| 255 | **[asof](https://github.com/ashioyajotham/asof)** | Point-in-time market intelligence, cited filings, and paper research — zero look-ahead, zero broker. | 31 | 🟢 active | OSS (Apache-2.0) |
| 256 | **[claude-finance-skills](https://github.com/andreworia/claude-finance-skills)** | 12 Claude skills for investment banking, private equity and corporate finance: valuation, trading comps, LBO returns, diligence and IC… | 31 | 🟡 <1y | OSS (MIT) |
| 257 | **[claude-skills-collection](https://github.com/vantaflow/claude-skills-collection)** | 349 skills open-source pour Claude Code — 34 domaines : dev, agents IA, AI/ML, cloud, database, DevOps, testing, sécurité, networking,… | 31 | 🟢 active | OSS (MIT) |
| 258 | **[ChatGPT-Trading-Bot-for-KuCoin](https://github.com/krecicki/ChatGPT-Trading-Bot-for-KuCoin)** | This is a trading script for KuCoin that continuously places buy and sell orders based on market data and a predictive model generated by… | 51 | ⚪ stale | OSS (see repo) |
| 259 | **[gupiao](https://github.com/dongxnb/gupiao)** | Chinese- or Japanese-language project; see the repo README. | 50 | ⚪ stale | OSS (Apache-2.0) |
| 260 | **[TradingAgent-VN](https://github.com/meth04/TradingAgent-VN)** | This multi-agent template is support Vietnam stock | 30 | 🟡 <1y | OSS (Apache-2.0) |
| 261 | **[Grok-Bot-Trader](https://github.com/roan-maverick/Grok-Bot-Trader)** | Multi-agent Trading System with Grok Bot. | 30 | 🟢 active | OSS (MIT) |
| 262 | **[Multi-Agent-AI-Finance-Assistant](https://github.com/vansh-121/Multi-Agent-AI-Finance-Assistant)** | The Multi-Agent AI Finance Assistant is an open-source platform designed to provide intelligent financial analysis and decision-making… | 30 | 🟢 active | OSS (MIT) |
| 263 | **[frr-qa](https://github.com/phonegapX/frr-qa)** | Chinese- or Japanese-language project; see the repo README. | 50 | ⚪ stale | OSS (MIT) |
| 264 | **[etemaro](https://github.com/romankurnovskii/etemaro)** | Auto dlmm Meteora bot system | 30 | 🟢 active | OSS (see repo) |
| 265 | **[IBKR-AIHedge](https://github.com/AristidesAI/IBKR-AIHedge)** | IBKR trading platform integration with AI hedge fund | 46 | ⚪ stale | OSS (MIT) |
| 266 | **[LLM-Enhanced-Trading](https://github.com/Ronitt272/LLM-Enhanced-Trading)** | A sentiment-driven trading system leveraging FinGPT for real-time financial news and social media sentiment extraction to enhance trading… | 45 | ⚪ stale | OSS (MIT) |
| 267 | **[pamela](https://github.com/theSchein/pamela)** | Elizaos Polymarket trading agent | 43 | ⚪ stale | OSS (see repo) |
| 268 | **[solana-ai-agent](https://github.com/mogons/solana-ai-agent)** | AI Agent is a groundbreaking AI agent built on the Solana, integrating advanced artificial intelligence with social media capabilities and… | 42 | ⚪ stale | OSS (see repo) |
| 269 | **[StockSim](https://github.com/harrypapadakis/StockSim)** | StockSim: Multi-Agent LLM Financial Market Simulator — A realistic trading simulation platform for evaluating large language models in… | 41 | ⚪ stale | OSS (see repo) |
| 270 | **[BinkOS](https://github.com/Bink-AI/BinkOS)** | Your AI-Powered DeFi Operating System. The First DeFAI Transactional Agent on BNB Chain. Tracks market trends, analyzes tickers. Execute… | 37 | ⚪ stale | OSS (MIT) |
| 271 | **[CryptoGPT](https://github.com/junhoyeo/CryptoGPT)** | CryptoGPT — An experiment for LLMs achieving Financial Autonomy. | 36 | ⚪ stale | OSS (GPL-3.0) |
| 272 | **[Polyagent](https://github.com/Myttyyytytyyttt/Polyagent)** | Trade autonomously on Polymarket - PolyAgent. Polymarket Agent. | 35 | ⚪ stale | OSS (MIT) |
| 273 | **[llm-stock-team-analyzer](https://github.com/jason8745/llm-stock-team-analyzer)** | Multi-agent stock analysis framework using LangGraph — specialized agents for technical analysis, news sentiment, and synthesized… | 33 | ⚪ stale | OSS (MIT) |
| 274 | **[hedgeagents.github.io](https://github.com/hedgeagents/hedgeagents.github.io)** | HedgeAgents: A Balanced-aware Multi-agent Financial Trading System | 31 | ⚪ stale | OSS (see repo) |
| 275 | **[ChatGPTTradingBot](https://github.com/coopercodes/ChatGPTTradingBot)** | From the video Build A ChatGPT Trading Bot With Real Time News (Alpaca Markets API / JavaScript) | 31 | ⚪ stale | OSS (see repo) |

## Financial LLMs & research agents

> **Why with Astra:** Use as research pipelines with Astra as the reasoning engine

| # | Name | What it does | ★ | Activity | Free? |
|---|---|---|---|---|---|
| 1 | **[academic-research-skills](https://github.com/franklee16/academic-research-skills)** | Comprehensive collection of Claude Code skills for academic research in economics, finance, and social sciences | 256 | 🟢 active | OSS (see repo) |
| 2 | **[excel-analyst-pro-skill-md](https://github.com/jeremylongshore/excel-analyst-pro-skill-md)** | Professional financial modeling toolkit for Claude Code with auto-invoked Skills. Build DCF models, LBO analysis, variance reports, and… | 66 | 🟢 active | OSS (NOASSERTION) |
| 3 | **[business-consulting](https://github.com/abinauv/business-consulting)** | Business consulting plugin for Claude — 16 skills, 24 commands, 5 industry overlays. Market research, competitive analysis, financial… | 52 | 🟢 active | OSS (MIT) |
| 4 | **[awesome-stock-skills](https://github.com/samyakjain0606/awesome-stock-skills)** | A curated collection of Claude Code skills for Indian stock market research — concall transcripts, equity analysis, and more. | 32 | 🟡 <1y | OSS (see repo) |

## Crypto & DeFi agents

> **Why with Astra:** Astra plans, the kit executes on testnet/small hot wallets

| # | Name | What it does | ★ | Activity | Free? |
|---|---|---|---|---|---|
| 1 | **[solana-finance-claude-plugin](https://github.com/quicknode/solana-finance-claude-plugin)** | The Solana and Anchor Claude skill | 107 | 🟢 active | OSS (MIT) |


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
