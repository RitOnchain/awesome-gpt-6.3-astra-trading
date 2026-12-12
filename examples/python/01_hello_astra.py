"""Your first GPT-6.3 Astra call (Responses API).

    pip install openai
    export OPENAI_API_KEY=...
    python examples/python/01_hello_astra.py
"""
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
