"""Read a chart screenshot with Astra's vision.

    python examples/python/03_chart_image.py chart.png
"""
import base64
import sys

from openai import OpenAI

client = OpenAI()
path = sys.argv[1] if len(sys.argv) > 1 else "chart.png"
img = base64.b64encode(open(path, "rb").read()).decode()
resp = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "medium"},
    input=[{"role": "user", "content": [
        {"type": "input_text", "text": "Read this chart. Return: timeframe, trend, key levels with prices read from the axis, candlestick patterns in the last 10 bars, volume behaviour, and what would invalidate a long. Say 'unreadable' for anything you cannot see clearly."},
        {"type": "input_image", "image_url": f"data:image/png;base64,{img}"},
    ]}],
)
print(resp.output_text)
