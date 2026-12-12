"""Remote MCP server through the Responses API, with order tools gated behind approval.

    export MCP_URL=https://YOUR-MCP-HOST/mcp MCP_TOKEN=...
    python mcp/configs/responses-api-examples.py
"""
import os

from openai import OpenAI

MY_TOKEN = os.getenv("MCP_TOKEN", "")
client = OpenAI()
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "medium"},
    tools=[{
        "type": "mcp",
        "server_label": "market_data",
        "server_description": "Quotes, bars and fundamentals.",
        "server_url": os.environ["MCP_URL"],
        "authorization": "Bearer " + MY_TOKEN,      # if the server needs it
        "require_approval": {"always": {"tool_names": ["place_order", "cancel_order"]}},  # keep orders gated
        # "allowed_tools": ["get_quote", "get_bars"],  # optionally restrict
    }],
    input="Get the last 60 daily bars for SPY and QQQ and compare their trend strength.",
)
print(resp.output_text)
