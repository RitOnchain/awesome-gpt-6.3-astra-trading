<!-- nav -->
**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**
<!-- /nav -->

# Connecting MCP servers to Astra

MCP (Model Context Protocol) servers expose tools (get quote, get bars, place order, read filing…) that the model can call. Three ways to connect:

## Remote MCP server in the Responses API
```python
from openai import OpenAI
client = OpenAI()
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "medium"},
    tools=[{
        "type": "mcp",
        "server_label": "market_data",
        "server_description": "Quotes, bars and fundamentals.",
        "server_url": "https://YOUR-MCP-HOST/mcp",
        "authorization": "Bearer " + MY_TOKEN,      # if the server needs it
        "require_approval": {"always": {"tool_names": ["place_order", "cancel_order"]}},  # keep orders gated
        # "allowed_tools": ["get_quote", "get_bars"],  # optionally restrict
    }],
    input="Get the last 60 daily bars for SPY and QQQ and compare their trend strength.",
)
print(resp.output_text)
```
For a local server (stdio, on your machine), either run it behind an HTTP/SSE bridge you control, or use OpenAI's Secure MCP Tunnel (tunnel_id instead of server_url; client at [openai/tunnel-client](https://github.com/openai/tunnel-client/releases/latest)). See [MCP guide](https://developers.openai.com/api/docs/guides/tools-connectors-mcp).

## Codex (CLI / IDE) — ~/.codex/config.toml
```toml
[mcp_servers.alpaca]
command = "uvx"
args = ["alpaca-mcp-server", "serve"]
env = { ALPACA_API_KEY = "...", ALPACA_SECRET_KEY = "...", ALPACA_PAPER_TRADE = "True" }

[mcp_servers.yfinance]
command = "uvx"
args = ["yfinance-mcp"]

[mcp_servers.tradingview]
command = "uvx"
args = ["tradingview-mcp-server"]
```
(Exact package names/commands differ per server — copy them from each server's README in [MCP directory](../mcp/README.md).)

## Generic stdio JSON (used by most MCP clients)
```json
{
  "mcpServers": {
    "alpaca": { "command": "uvx", "args": ["alpaca-mcp-server", "serve"], "env": { "ALPACA_API_KEY": "", "ALPACA_SECRET_KEY": "", "ALPACA_PAPER_TRADE": "True" } },
    "ccxt":   { "command": "npx", "args": ["-y", "@lazydino/ccxt-mcp"] },
    "edgar":  { "command": "uvx", "args": ["sec-edgar-mcp"], "env": { "SEC_EDGAR_USER_AGENT": "Your Name you@example.com" } }
  }
}
```

## ChatGPT
ChatGPT supports custom connectors/apps backed by remote MCP servers on eligible plans (developer mode). Host the server over HTTPS, add it as a connector, and keep write tools (orders) disabled or approval-gated.

## Recommended starter MCP stacks
| Trader type | Stack |
|---|---|
| US stocks beginner | Alpaca MCP (paper) + Yahoo Finance MCP + SEC EDGAR MCP + a TA MCP |
| Options | Alpaca/Tastytrade/IBKR MCP + options-chain MCP + Black-Scholes code interpreter |
| Crypto CEX | CCXT MCP + exchange MCP (Binance/Bybit/OKX/Kraken testnet) + CoinGecko MCP + TA MCP |
| On-chain / DeFi | DexScreener + DefiLlama + chain MCP (EVM/Solana) + explorer MCP |
| Perps | Hyperliquid MCP (testnet) + funding/OI data + risk layer |
| Prediction markets | Polymarket MCP + Kalshi MCP + news MCP |
| Macro | FRED MCP + news MCP + economic calendar |

Ready-made configs: [`mcp/configs/`](../mcp/configs/) · Directory of 1,200+ servers: [`mcp/`](../mcp/README.md)

<!-- footer -->

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
<!-- /footer -->
