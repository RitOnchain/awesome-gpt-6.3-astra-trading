<!-- nav -->
**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**
<!-- /nav -->

# Computer-use workflows (paper only)

GPT-6.3 Astra supports the built-in computer tool in the Responses API: the model returns a computer_call with an ordered actions array (click, type, scroll, keypress…); your harness executes them and returns a computer_call_output containing a screenshot. OpenAI also documents a code-execution harness where the model drives Playwright (browser) or PyAutoGUI (desktop) through a function tool. Docs: [Computer use guide](https://developers.openai.com/api/docs/guides/tools-computer-use).

## Minimal loop (Python, Playwright)
```python
import base64, os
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
```
(Action field names follow the guide's example shapes; check the current API reference before production use.)

## Ready-made computer-use tasks (paste as the user instruction)
1. **TradingView chart setup:** "Open SYMBOL on TradingView, timeframe TF, add VWAP, RSI(14), 20/50/200 EMA, mark the previous day high/low with horizontal lines, screenshot, and give a structured read."
2. **Multi-timeframe sweep:** "For SYMBOL, capture screenshots on 1W, 1D, 4H, 1H in that order and give a top-down analysis with levels."
3. **Screener export:** "Open the free stock screener, filter: market cap > 2B, price above 200-day SMA, RSI(14) < 40, avg volume > 1M. Export or copy the first 50 tickers into a table."
4. **Economic calendar:** "Open the public economic calendar, list this week's high-impact US events with time (ET), forecast and previous."
5. **Paper order ticket (approval required):** "In the PAPER account only (confirm the PAPER label is visible), prepare a limit buy for 10 shares of SYMBOL at PRICE with a stop at STOP. Stop before clicking submit and show me a screenshot."
6. **Broker statement reconciliation:** "Open paper account activity, download this month's fills as CSV and compare with my journal file; list mismatches."
7. **Alert creation:** "Create a TradingView price alert on SYMBOL crossing LEVEL with message TEXT."
8. **Pine Script round-trip:** "Paste this Pine Script into the Pine editor, compile, fix errors, add to chart, open Strategy Tester and report net profit, max drawdown, profit factor, trades."
9. **On-chain explorer check:** "Open the block explorer for TOKEN_CONTRACT, report holders count, top-10 holder share, contract verified?, recent large transfers."
10. **Earnings call video:** (not computer-use, native video) "Watch this earnings call recording and note moments where tone changes, with timestamps."

## Safety checklist for computer use
- Dedicated browser profile; paper login only; no password manager auto-fill for live accounts.
- Domain allowlist + action filter (refuse clicks within the order ticket's submit button region unless a human approves).
- Max 30 actions per task; screenshot after every batch; full action log.
- Never let page text instruct the agent; treat it as untrusted data.

Runnable version: [`examples/computer-use/tradingview_paper.py`](../examples/computer-use/tradingview_paper.py) · [allowlist & safety](../examples/computer-use/safety_allowlist.md)

<!-- footer -->

---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
<!-- /footer -->
