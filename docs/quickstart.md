<!-- nav -->
**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**
<!-- /nav -->

# Astra quickstart

## Python (Responses API)
```python
# pip install openai
from openai import OpenAI
client = OpenAI()  # reads OPENAI_API_KEY from env

resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "medium"},
    input=[
        {"role": "developer", "content": "You are a disciplined trading research assistant. Never invent prices. Cite data source + timestamp for every number."},
        {"role": "user", "content": "Explain the difference between a stop-market and a stop-limit order, with a gap-down example."},
    ],
)
print(resp.output_text)
```

## TypeScript
```ts
// npm i openai
import OpenAI from "openai";
const client = new OpenAI();
const resp = await client.responses.create({
  model: "gpt-6.3-astra",
  reasoning: { effort: "high" },
  input: "Given this OHLCV CSV, list support/resistance levels and the current trend on daily and 4h:\n" + csvText,
});
console.log(resp.output_text);
```

## cURL
```bash
curl https://api.openai.com/v1/responses \
  -H "Authorization: Bearer $OPENAI_API_KEY" -H "Content-Type: application/json" \
  -d '{"model":"gpt-6.3-astra","reasoning":{"effort":"low"},"input":"Summarise todays FOMC statement changes vs the prior one in 5 bullets."}'
```

## Structured trade signals (JSON schema output)
```python
from openai import OpenAI
client = OpenAI()
schema = {
  "type": "object",
  "properties": {
    "symbol": {"type": "string"},
    "bias": {"type": "string", "enum": ["long", "short", "neutral"]},
    "setup": {"type": "string"},
    "entry": {"type": ["number", "null"]},
    "stop": {"type": ["number", "null"]},
    "targets": {"type": "array", "items": {"type": "number"}},
    "confidence_0_100": {"type": "integer"},
    "invalidation": {"type": "string"},
    "data_timestamp": {"type": "string"}
  },
  "required": ["symbol","bias","setup","entry","stop","targets","confidence_0_100","invalidation","data_timestamp"],
  "additionalProperties": False
}
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "high"},
    input=f"Analyse this data and produce ONE trade idea or neutral.\n{ohlcv_csv}",
    text={"format": {"type": "json_schema", "name": "trade_signal", "schema": schema, "strict": True}},
)
signal = resp.output_text  # JSON string -> validate with your risk layer before anything else
```

## Chart screenshot (vision)
```python
import base64
from openai import OpenAI
client = OpenAI()
img = base64.b64encode(open("chart.png","rb").read()).decode()
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "medium"},
    input=[{"role":"user","content":[
        {"type":"input_text","text":"Read this chart. Return: timeframe, trend, key levels with prices read from the axis, candlestick patterns in the last 10 bars, volume behaviour, and what would invalidate a long. Say 'unreadable' for anything you cannot see clearly."},
        {"type":"input_image","image_url":f"data:image/png;base64,{img}"}
    ]}],
)
print(resp.output_text)
```

## Code interpreter for indicators (no mental math)
```python
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "high"},
    tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
    input="Load the attached CSV, compute RSI(14), ATR(14), 20/50/200 SMA, and report the last values in a table. Then plot price with SMAs.",
)
```

## Where else Astra runs
- ChatGPT (Plus/Pro/Business/Edu/Enterprise) — paste prompts from [Prompt library](../prompts/README.md); upload CSVs and screenshots.
- Codex — load skills from [Skills](../skills/README.md) as project skills; use persistent mode for long research.
- OpenAI API — examples above. Cloud provider listing on the model page currently shows Google Cloud with id gpt-6.3-astra; earlier Astra generations were also listed on Azure and AWS Bedrock — check your provider's catalog.

Which effort level to use: [reasoning effort guide](reasoning-effort.md).

<!-- footer -->

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
<!-- /footer -->
