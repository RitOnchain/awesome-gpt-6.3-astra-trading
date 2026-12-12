"""Computer use, paper only: Astra drives a TradingView chart in a local browser you can watch.

    pip install openai playwright && playwright install chromium
    python examples/computer-use/tradingview_paper.py

The loop stops if the page leaves the allowlist. Never point this at a live broker. Rules: safety_allowlist.md
"""
import base64
from openai import OpenAI
from playwright.sync_api import sync_playwright

ALLOWED = ("tradingview.com", "app.alpaca.markets")  # paper only
client = OpenAI()

def shot(page):
    return base64.b64encode(page.screenshot()).decode()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto("https://www.tradingview.com/chart/")
    resp = client.responses.create(
        model="gpt-6.3-astra",
        reasoning={"effort": "medium"},
        tools=[{"type": "computer"}],
        input="On the open TradingView chart: set symbol NASDAQ:NVDA, timeframe 4h, add RSI and 50/200 EMA, then describe the setup. Do NOT open any order panel.",
    )
    for _ in range(30):
        calls = [o for o in resp.output if o.type == "computer_call"]
        if not calls:
            print(resp.output_text); break
        call = calls[0]
        for a in call.actions:
            if not any(d in page.url for d in ALLOWED):
                raise SystemExit("Blocked: left allowlist")
            if a.type == "type" and any(w in a.text.lower() for w in ("buy", "sell", "order")):
                raise SystemExit("Blocked: typing order words")
            if a.type == "click": page.mouse.click(a.x, a.y, button=getattr(a, "button", "left"))
            elif a.type == "type": page.keyboard.type(a.text)
            elif a.type == "keypress": [page.keyboard.press(k) for k in a.keys]
            elif a.type == "scroll": page.mouse.wheel(getattr(a, "scroll_x", 0), getattr(a, "scroll_y", 0))
            elif a.type == "wait": page.wait_for_timeout(1000)
        resp = client.responses.create(
            model="gpt-6.3-astra", tools=[{"type": "computer"}], previous_response_id=resp.id,
            input=[{"type": "computer_call_output", "call_id": call.call_id,
                    "output": {"type": "computer_screenshot", "image_url": f"data:image/png;base64,{shot(page)}", "detail": "original"}}],
        )
