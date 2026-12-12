**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 💬 Pre-market & daily

**8 prompts.** Effort = the recommended `reasoning.effort` in the API (in ChatGPT, use Thinking for `high` and above).

> [!TIP]
> **How to use:** click the green **Open in ChatGPT** button under a prompt → ChatGPT opens with the prompt filled in → pick **GPT-6.3 Astra** in the model menu → replace the `{placeholders}`, attach your chart or CSV, and send.

**Prompts:** [Morning market brief](#morning-market-brief) · [Watchlist levels](#watchlist-levels) · [Gap scanner explanation](#gap-scanner-explanation) · [End-of-day recap](#end-of-day-recap) · [Weekly game plan](#weekly-game-plan) · [Event-day playbook](#event-day-playbook) · [Sector rotation snapshot](#sector-rotation-snapshot) · [Calendar to my timezone](#calendar-to-my-timezone)

## Morning market brief

`#1.1` · effort **`medium`**

```text
Using live data from my tools only, build today's pre-market brief for {date} ({timezone}): index futures, VIX, DXY, US10Y, oil, gold, BTC with % change; high-impact economic events with ET time, consensus, prior; notable earnings; top 5 movers with catalysts. End with 'What would change my bias today'. Cite source + timestamp for every number.
```

<a href="https://chatgpt.com/?q=Using%20live%20data%20from%20my%20tools%20only%2C%20build%20today%27s%20pre-market%20brief%20for%20%7Bdate%7D%20%28%7Btimezone%7D%29%3A%20index%20futures%2C%20VIX%2C%20DXY%2C%20US10Y%2C%20oil%2C%20gold%2C%20BTC%20with%20%25%20change%3B%20high-impact%20economic%20events%20with%20ET%20time%2C%20consensus%2C%20prior%3B%20notable%20earnings%3B%20top%205%20movers%20with%20catalysts.%20End%20with%20%27What%20would%20change%20my%20bias%20today%27.%20Cite%20source%20%2B%20timestamp%20for%20every%20number."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Watchlist levels

`#1.2` · effort **`medium`**

```text
For {tickers}, give prior-day high/low/close, weekly high/low, 20/50/200-day SMA, ATR(14), and pre-market gap %. Compute in code from the bars I provide. Output one table, then 1 line per ticker on what matters today.
```

<a href="https://chatgpt.com/?q=For%20%7Btickers%7D%2C%20give%20prior-day%20high%2Flow%2Fclose%2C%20weekly%20high%2Flow%2C%2020%2F50%2F200-day%20SMA%2C%20ATR%2814%29%2C%20and%20pre-market%20gap%20%25.%20Compute%20in%20code%20from%20the%20bars%20I%20provide.%20Output%20one%20table%2C%20then%201%20line%20per%20ticker%20on%20what%20matters%20today."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Gap scanner explanation

`#1.3` · effort **`medium`**

```text
Here are today's top pre-market gappers {table}. For each, classify the catalyst (earnings, guidance, M&A, analyst, sector sympathy, no news), float/liquidity risk, and whether gap-and-go or gap-fill is historically more common for that catalyst type. Flag low-float names as high risk.
```

<a href="https://chatgpt.com/?q=Here%20are%20today%27s%20top%20pre-market%20gappers%20%7Btable%7D.%20For%20each%2C%20classify%20the%20catalyst%20%28earnings%2C%20guidance%2C%20M%26A%2C%20analyst%2C%20sector%20sympathy%2C%20no%20news%29%2C%20float%2Fliquidity%20risk%2C%20and%20whether%20gap-and-go%20or%20gap-fill%20is%20historically%20more%20common%20for%20that%20catalyst%20type.%20Flag%20low-float%20names%20as%20high%20risk."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## End-of-day recap

`#1.4` · effort **`low`**

```text
Summarise today's session for {indices/tickers}: performance, breadth, sector leaders/laggards, volume vs average, notable news. 150 words max, then 3 bullets for tomorrow.
```

<a href="https://chatgpt.com/?q=Summarise%20today%27s%20session%20for%20%7Bindices%2Ftickers%7D%3A%20performance%2C%20breadth%2C%20sector%20leaders%2Flaggards%2C%20volume%20vs%20average%2C%20notable%20news.%20150%20words%20max%2C%20then%203%20bullets%20for%20tomorrow."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Weekly game plan

`#1.5` · effort **`high`**

```text
Using the last 4 weeks of data for {tickers} and next week's calendar, produce a weekly plan: market regime, key events per day, levels per ticker, which setups I should focus on and which to avoid given volatility.
```

<a href="https://chatgpt.com/?q=Using%20the%20last%204%20weeks%20of%20data%20for%20%7Btickers%7D%20and%20next%20week%27s%20calendar%2C%20produce%20a%20weekly%20plan%3A%20market%20regime%2C%20key%20events%20per%20day%2C%20levels%20per%20ticker%2C%20which%20setups%20I%20should%20focus%20on%20and%20which%20to%20avoid%20given%20volatility."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Event-day playbook

`#1.6` · effort **`high`**

```text
Tomorrow is {event} (e.g., CPI/FOMC/NFP). Explain historically how {assets} behaved around the release (use data I provide), typical first-hour volatility, and give me a 3-scenario playbook (hot/inline/cool) with levels and position-size adjustments.
```

<a href="https://chatgpt.com/?q=Tomorrow%20is%20%7Bevent%7D%20%28e.g.%2C%20CPI%2FFOMC%2FNFP%29.%20Explain%20historically%20how%20%7Bassets%7D%20behaved%20around%20the%20release%20%28use%20data%20I%20provide%29%2C%20typical%20first-hour%20volatility%2C%20and%20give%20me%20a%203-scenario%20playbook%20%28hot%2Finline%2Fcool%29%20with%20levels%20and%20position-size%20adjustments."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Sector rotation snapshot

`#1.7` · effort **`medium`**

```text
Compute 1W/1M/3M relative performance of the 11 SPDR sector ETFs vs SPY from the data given; rank them; describe rotation (defensive vs cyclical) in 5 bullets.
```

<a href="https://chatgpt.com/?q=Compute%201W%2F1M%2F3M%20relative%20performance%20of%20the%2011%20SPDR%20sector%20ETFs%20vs%20SPY%20from%20the%20data%20given%3B%20rank%20them%3B%20describe%20rotation%20%28defensive%20vs%20cyclical%29%20in%205%20bullets."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Calendar to my timezone

`#1.8` · effort **`low`**

```text
Convert this week's economic calendar {table} to Asia/Kolkata time and highlight events that fall during my trading hours {hours}.
```

<a href="https://chatgpt.com/?q=Convert%20this%20week%27s%20economic%20calendar%20%7Btable%7D%20to%20Asia%2FKolkata%20time%20and%20highlight%20events%20that%20fall%20during%20my%20trading%20hours%20%7Bhours%7D."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
