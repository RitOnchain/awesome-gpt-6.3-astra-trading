**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 🔌 MCP servers for trading

**1,184 free and open-source MCP servers** that give GPT-6.3 Astra live quotes, charts, filings, on-chain data and (paper) execution. Ranked by GitHub stars within each category.

## Categories

| Category | Servers | Most starred |
|---|---|---|
| 🏦 **[Brokers and stock trading](brokers.md)** | 232 | [tradememory-protocol](https://github.com/mnemox-ai/tradememory-protocol), [alpaca-mcp-server](https://github.com/alpacahq/alpaca-mcp-server), [tickdb-unified-realtime-marketdata-api](https://github.com/TickDB/tickdb-unified-realtime-marketdata-api) |
| 📈 **[Market data, fundamentals and macro](market-data.md)** | 235 | [mcp-server](https://github.com/financial-datasets/mcp-server), [stock-api](https://github.com/zhangxiangliang/stock-api), [yahoo-finance2](https://github.com/gadicc/yahoo-finance2) |
| 🪙 **[Crypto exchanges, on-chain and DeFi](crypto-onchain.md)** | 409 | [binance-trading-bot](https://github.com/chrisleekr/binance-trading-bot), [solana-mcp-vybe](https://github.com/vybenetwork/solana-mcp-vybe), [CNEquity](https://github.com/rootSunc/CNEquity) |
| 📰 **[News, filings, earnings and sentiment](news-filings.md)** | 97 | [tradingmcp](https://github.com/atilaahmettaner/tradingmcp), [yahoo-finance-mcp](https://github.com/Alex2Yang97/yahoo-finance-mcp), [AI-Kline](https://github.com/QuantMLResearch/AI-Kline) |
| 🕯️ **[Charting, technical analysis and quant](charting-ta.md)** | 159 | [QuantDinger](https://github.com/OpenByteInc/QuantDinger), [Financial-API](https://github.com/Hithink-Tech-Org/Financial-API), [aktools](https://github.com/akfamily/aktools) |
| 🎯 **[Prediction markets](prediction-markets.md)** | 52 | [polymarket-mcp-server](https://github.com/caiovicentino/polymarket-mcp-server), [kalshi-ai-trading-bot](https://github.com/ryanfrigo/kalshi-ai-trading-bot), [oracle3-prediction-market-agent](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent) |
| ⚡ **[Quick-connect snippets](quick-connect.md)** | 30 | Copy-paste Codex config for the 30 most-starred servers |

## Connect a server in 3 ways

| Where | How | Example |
|---|---|---|
| **Responses API** | `tools=[{"type": "mcp", "server_url": …}]` for remote (HTTP) servers | [responses-api-examples.py](configs/responses-api-examples.py) |
| **Codex CLI / IDE** | `[mcp_servers.NAME]` in `~/.codex/config.toml` for local servers | [codex-config.toml](configs/codex-config.toml) |
| **ChatGPT** | Developer-mode connector with the server's `https://` URL | [chatgpt-connectors.md](configs/chatgpt-connectors.md) |
| **Other MCP clients** | `mcpServers` JSON | [mcp-servers.json](configs/mcp-servers.json) |

Full guide: [docs/mcp-setup.md](../docs/mcp-setup.md).

> [!WARNING]
> Broker and exchange servers can place real orders. Start with **paper or testnet keys**, list order tools under `require_approval`, and read [SAFETY.md](../SAFETY.md).


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
