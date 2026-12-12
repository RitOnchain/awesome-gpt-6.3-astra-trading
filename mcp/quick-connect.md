**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# ⚡ Quick-connect: the 30 most-starred trading MCP servers

Paste a block into `~/.codex/config.toml`. These are generic launch patterns: **check the exact package name and start command in each server's README** before you run it, and use paper keys.

### 1. [QuantDinger](https://github.com/OpenByteInc/QuantDinger)

The most complete open-source, self-hosted Agentic Trading OS—AI research, Python strategies, factor discovery, backtes…

```toml
[mcp_servers.QuantDinger]
command = "uvx"
args = ["--from", "git+https://github.com/OpenByteInc/QuantDinger", "QuantDinger"]
```

### 2. [binance-trading-bot](https://github.com/chrisleekr/binance-trading-bot)

Automated Binance trading bot with pluggable strategies, historical backtesting, a live dashboard, and connect an AI ag…

```toml
[mcp_servers.binance_trading_bot]
command = "npx"
args = ["-y", "github:chrisleekr/binance-trading-bot"]
```

### 3. [tradingmcp](https://github.com/atilaahmettaner/tradingmcp)

MCP server for market analysis in AI assistants: quotes, options, smart-money analysis, walk-forward backtests and news…

```toml
[mcp_servers.tradingmcp]
command = "uvx"
args = ["--from", "git+https://github.com/atilaahmettaner/tradingmcp", "tradingmcp"]
```

### 4. [Financial-API](https://github.com/Hithink-Tech-Org/Financial-API)

Chinese- or Japanese-language project; see the repo README.

```toml
[mcp_servers.Financial_API]
# build per README, then:
command = "/path/to/Financial-API"
```

### 5. [solana-mcp-vybe](https://github.com/vybenetwork/solana-mcp-vybe)

Public Solana MCP registry metadata for Vybe Solana API

```toml
[mcp_servers.solana_mcp_vybe]
# build per README, then:
command = "/path/to/solana-mcp-vybe"
```

### 6. [stock-api](https://github.com/zhangxiangliang/stock-api)

Chinese- or Japanese-language project; see the repo README.

```toml
[mcp_servers.stock_api]
command = "npx"
args = ["-y", "github:zhangxiangliang/stock-api"]
```

### 7. [aktools](https://github.com/akfamily/aktools)

HTTP API and MCP server for AKShare: fetch financial data from any programming language or AI assistant (Claude, Cursor)

```toml
[mcp_servers.aktools]
command = "uvx"
args = ["--from", "git+https://github.com/akfamily/aktools", "aktools"]
```

### 8. [tradememory-protocol](https://github.com/mnemox-ai/tradememory-protocol)

Decision audit trail + persistent memory for AI trading agents. Outcome-weighted recall, tamper-evident SHA-256 chain w…

```toml
[mcp_servers.tradememory_protocol]
command = "uvx"
args = ["--from", "git+https://github.com/mnemox-ai/tradememory-protocol", "tradememory-protocol"]
```

### 9. [mcp-server](https://github.com/financial-datasets/mcp-server)

An MCP server for interacting with the Financial Datasets stock market API.

```toml
[mcp_servers.mcp_server]
command = "uvx"
args = ["--from", "git+https://github.com/financial-datasets/mcp-server", "mcp-server"]
```

### 10. [CNEquity](https://github.com/rootSunc/CNEquity)

Chinese- or Japanese-language project; see the repo README.

```toml
[mcp_servers.CNEquity]
command = "uvx"
args = ["--from", "git+https://github.com/rootSunc/CNEquity", "CNEquity"]
```

### 11. [alpaca-mcp-server](https://github.com/alpacahq/alpaca-mcp-server)

Alpaca’s official MCP Server lets you trade stocks, ETFs, crypto, and options, run data analysis, and build strategies …

```toml
[mcp_servers.alpaca_mcp_server]
command = "uvx"
args = ["--from", "git+https://github.com/alpacahq/alpaca-mcp-server", "alpaca-mcp-server"]
```

### 12. [ai-trader](https://github.com/whchien/ai-trader)

Backtrader-powered backtesting framework for algorithmic trading, featuring 20+ strategies, multi-market support, CLI t…

```toml
[mcp_servers.ai_trader]
command = "uvx"
args = ["--from", "git+https://github.com/whchien/ai-trader", "ai-trader"]
```

### 13. [awesome-trading-agents](https://github.com/LLMQuant/awesome-trading-agents)

Curated list of LLM-driven trading agents, MCP servers, and agent skills for market research, strategy, and execution.

```toml
[mcp_servers.awesome_trading_agents]
# build per README, then:
command = "/path/to/awesome-trading-agents"
```

### 14. [tickdb-unified-realtime-marketdata-api](https://github.com/TickDB/tickdb-unified-realtime-marketdata-api)

TickDB: AI-native real time stock API and market data API for US/HK/CN stocks, forex, futures, crypto, indices and comm…

```toml
[mcp_servers.tickdb_unified_realtime_marketdata_api]
command = "uvx"
args = ["--from", "git+https://github.com/TickDB/tickdb-unified-realtime-marketdata-api", "tickdb-unified-realtime-marketdata-api"]
```

### 15. [kraken-cli](https://github.com/krakenfx/kraken-cli)

Trade crypto, tokenized stocks, forex and futures on Kraken from your terminal or your AI agent. Built-in MCP server fo…

```toml
[mcp_servers.kraken_cli]
# build per README, then:
command = "/path/to/kraken-cli"
```

### 16. [FinanceMCP](https://github.com/guangxiangdebizi/FinanceMCP)

Chinese- or Japanese-language project; see the repo README.

```toml
[mcp_servers.FinanceMCP]
command = "npx"
args = ["-y", "github:guangxiangdebizi/FinanceMCP"]
```

### 17. [metatrader-mcp-server](https://github.com/ariadng/metatrader-mcp-server)

Model Context Protocol (MCP) to enable AI LLMs to trade using MetaTrader platform

```toml
[mcp_servers.metatrader_mcp_server]
command = "uvx"
args = ["--from", "git+https://github.com/ariadng/metatrader-mcp-server", "metatrader-mcp-server"]
```

### 18. [yahoo-finance2](https://github.com/gadicc/yahoo-finance2)

Unofficial API for Yahoo Finance with CLI, MCP and Agent Skill

```toml
[mcp_servers.yahoo_finance2]
# build per README, then:
command = "/path/to/yahoo-finance2"
```

### 19. [WyckoffTradingAgent](https://github.com/YoungCan-Wang/WyckoffTradingAgent)

Open-source Wyckoff trading agent and AI stock screener for volume-price analysis, A-share screening, CLI workflows, an…

```toml
[mcp_servers.WyckoffTradingAgent]
command = "uvx"
args = ["--from", "git+https://github.com/YoungCan-Wang/WyckoffTradingAgent", "WyckoffTradingAgent"]
```

### 20. [polymarket-mcp-server](https://github.com/caiovicentino/polymarket-mcp-server)

AI-Powered MCP Server for Polymarket - Enable Claude to trade prediction markets with 45 tools, real-time monitoring, a…

```toml
[mcp_servers.polymarket_mcp_server]
command = "uvx"
args = ["--from", "git+https://github.com/caiovicentino/polymarket-mcp-server", "polymarket-mcp-server"]
```

### 21. [maverick-mcp](https://github.com/wshobson/maverick-mcp)

Stock market MCP server for Yahoo Finance data, technical analysis, portfolio tracking, and Python backtesting. Runs lo…

```toml
[mcp_servers.maverick_mcp]
command = "uvx"
args = ["--from", "git+https://github.com/wshobson/maverick-mcp", "maverick-mcp"]
```

### 22. [alphasift](https://github.com/ZhuLinsen/alphasift)

Chinese- or Japanese-language project; see the repo README.

```toml
[mcp_servers.alphasift]
command = "uvx"
args = ["--from", "git+https://github.com/ZhuLinsen/alphasift", "alphasift"]
```

### 23. [borsa-mcp](https://github.com/saidsurucu/borsa-mcp)

MCP Server for Turkish & American Stock Exchange and Fund Data

```toml
[mcp_servers.borsa_mcp]
command = "uvx"
args = ["--from", "git+https://github.com/saidsurucu/borsa-mcp", "borsa-mcp"]
```

### 24. [rustunnel](https://github.com/joaoh82/rustunnel)

Self-hosted, secure tunnel server in Rust. Expose local HTTP/HTTPS/TCP/UDP services to the public internet via TLS-encr…

```toml
[mcp_servers.rustunnel]
# build per README, then:
command = "/path/to/rustunnel"
```

### 25. [kalshi-ai-trading-bot](https://github.com/ryanfrigo/kalshi-ai-trading-bot)

The honest edge layer for Kalshi prediction markets - an agent-native toolkit (CLI, MCP server, Claude skill) that meas…

```toml
[mcp_servers.kalshi_ai_trading_bot]
command = "uvx"
args = ["--from", "git+https://github.com/ryanfrigo/kalshi-ai-trading-bot", "kalshi-ai-trading-bot"]
```

### 26. [zeus-options-terminal](https://github.com/jackson-cmd/zeus-options-terminal)

Self-hosted, all-in-one options trading terminal: live positions & Greeks, P/L and risk, exit alerts, paper trading, st…

```toml
[mcp_servers.zeus_options_terminal]
command = "uvx"
args = ["--from", "git+https://github.com/jackson-cmd/zeus-options-terminal", "zeus-options-terminal"]
```

### 27. [Get-Started-with-Web3](https://github.com/beihaili/Get-Started-with-Web3)

Open-source bilingual AI-native Web3 curriculum: wallets, Bitcoin, Ethereum, DeFi, L2, DAO, smart accounts, llms.txt an…

```toml
[mcp_servers.Get_Started_with_Web3]
command = "npx"
args = ["-y", "github:beihaili/Get-Started-with-Web3"]
```

### 28. [oracle3-prediction-market-agent](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent)

Oracle3: open-source trading engine and MCP server for prediction markets. Finds fee-adjusted no-arbitrage violations a…

```toml
[mcp_servers.oracle3_prediction_market_agent]
command = "uvx"
args = ["--from", "git+https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent", "oracle3-prediction-market-agent"]
```

### 29. [risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)

AI trading agents for US stocks with news backtesting that can't see the future: a public LLM trading agent leaderboard…

```toml
[mcp_servers.risk_aware_trading_agents]
command = "uvx"
args = ["--from", "git+https://github.com/jackson-cmd/risk-aware-trading-agents", "risk-aware-trading-agents"]
```

### 30. [agent-trade-kit](https://github.com/okx/agent-trade-kit)

OKX trading MCP server — connect AI agents to spot, swap, futures, options & grid bots via the Model Context Protocol.

```toml
[mcp_servers.agent_trade_kit]
command = "npx"
args = ["-y", "github:okx/agent-trade-kit"]
```


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
