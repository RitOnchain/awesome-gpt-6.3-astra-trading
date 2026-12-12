# Using MCP servers in ChatGPT

ChatGPT can talk to **remote** MCP servers (an `https://` URL), not local `uvx`/`npx` ones.

1. Pick a server with a hosted endpoint from [mcp/README.md](../README.md), or host one yourself (for example behind a tunnel).
2. In ChatGPT: **Settings → Apps & Connectors → Advanced → Developer mode** (availability depends on your plan and workspace admin).
3. **Create** a connector, paste the server URL, choose the auth method the server needs.
4. In a chat, pick GPT-6.3 Astra, open the **+** menu, enable the connector, then ask.
5. Keep order tools off, or approve each call by hand. ChatGPT shows write actions for confirmation; never auto-approve them.

Local servers (Alpaca, yfinance, EDGAR) work in Codex CLI and other MCP clients: see [codex-config.toml](codex-config.toml) and [mcp-servers.json](mcp-servers.json).
