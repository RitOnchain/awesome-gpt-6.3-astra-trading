"""Give Astra live market data through a remote MCP server, with order tools gated behind approval.

    export MCP_URL=https://YOUR-MCP-HOST/mcp     # e.g. a hosted Alpaca or market-data MCP server (mcp/README.md)
    export MCP_TOKEN=...                         # if the server needs one
    python examples/python/06_mcp_alpaca_paper.py

Use a PAPER account. Order tools require your approval: the response returns an approval request instead of trading.
"""
import os

from openai import OpenAI

client = OpenAI()
tool = {
    "type": "mcp",
    "server_label": "market",
    "server_description": "Quotes, bars, positions and (paper) orders.",
    "server_url": os.environ["MCP_URL"],
    "require_approval": {"always": {"tool_names": ["place_order", "cancel_order", "close_position", "transfer"]}},
}
if os.getenv("MCP_TOKEN"):
    tool["authorization"] = "Bearer " + os.environ["MCP_TOKEN"]

resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "medium"},
    tools=[tool],
    input="Get the last 60 daily bars for SPY and QQQ and compare their trend strength. Do not place any orders.",
)
print(resp.output_text)
for item in resp.output:
    if item.type == "mcp_approval_request":
        print(f"\nApproval requested for {item.name}: {item.arguments} (not approved by this script)")
