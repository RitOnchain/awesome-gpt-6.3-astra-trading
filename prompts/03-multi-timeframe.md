**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 💬 Multi-timeframe analysis

**7 prompts.** Effort = the recommended `reasoning.effort` in the API (in ChatGPT, use Thinking for `high` and above).

> [!TIP]
> **How to use:** click the green **Open in ChatGPT** button under a prompt → ChatGPT opens with the prompt filled in → pick **GPT-6.3 Astra** in the model menu → replace the `{placeholders}`, attach your chart or CSV, and send.

**Prompts:** [Top-down 4 TF](#top-down-4-tf) · [Conflict resolver](#conflict-resolver) · [Intraday plan from higher TF](#intraday-plan-from-higher-tf) · [Swing vs day classification](#swing-vs-day-classification) · [Trend strength scoring](#trend-strength-scoring) · [Weekly open/close bias](#weekly-openclose-bias) · [Higher-timeframe liquidity map](#higher-timeframe-liquidity-map)

## Top-down 4 TF

`#3.1` · effort **`high`**

```text
Do a top-down analysis of {ticker} using these 4 screenshots/CSVs (1W, 1D, 4H, 1H). Table per timeframe, then an aligned plan: bias, trigger, stop, targets, R:R, what cancels it.
```

<a href="https://chatgpt.com/?q=Do%20a%20top-down%20analysis%20of%20%7Bticker%7D%20using%20these%204%20screenshots%2FCSVs%20%281W%2C%201D%2C%204H%2C%201H%29.%20Table%20per%20timeframe%2C%20then%20an%20aligned%20plan%3A%20bias%2C%20trigger%2C%20stop%2C%20targets%2C%20R%3AR%2C%20what%20cancels%20it."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Conflict resolver

`#3.2` · effort **`high`**

```text
My daily chart says uptrend but my 1H says downtrend on {ticker}. Using the data, explain the conflict, which timeframe should govern my holding period of {period}, and a rule set for entries in this situation.
```

<a href="https://chatgpt.com/?q=My%20daily%20chart%20says%20uptrend%20but%20my%201H%20says%20downtrend%20on%20%7Bticker%7D.%20Using%20the%20data%2C%20explain%20the%20conflict%2C%20which%20timeframe%20should%20govern%20my%20holding%20period%20of%20%7Bperiod%7D%2C%20and%20a%20rule%20set%20for%20entries%20in%20this%20situation."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Intraday plan from higher TF

`#3.3` · effort **`medium`**

```text
Given daily levels {levels}, build an intraday plan for {ticker} for the open: opening range rules, VWAP behaviour, which levels are targets vs entries.
```

<a href="https://chatgpt.com/?q=Given%20daily%20levels%20%7Blevels%7D%2C%20build%20an%20intraday%20plan%20for%20%7Bticker%7D%20for%20the%20open%3A%20opening%20range%20rules%2C%20VWAP%20behaviour%2C%20which%20levels%20are%20targets%20vs%20entries."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Swing vs day classification

`#3.4` · effort **`medium`**

```text
Based on ATR, trend strength and upcoming events for {tickers}, classify each as better for day trading, swing trading or neither this week. Explain.
```

<a href="https://chatgpt.com/?q=Based%20on%20ATR%2C%20trend%20strength%20and%20upcoming%20events%20for%20%7Btickers%7D%2C%20classify%20each%20as%20better%20for%20day%20trading%2C%20swing%20trading%20or%20neither%20this%20week.%20Explain."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Trend strength scoring

`#3.5` · effort **`high`**

```text
For {tickers} compute ADX(14), slope of 50 SMA, % above 200 SMA, and higher-high count over 60 bars in code; combine into a 0-100 trend score and rank.
```

<a href="https://chatgpt.com/?q=For%20%7Btickers%7D%20compute%20ADX%2814%29%2C%20slope%20of%2050%20SMA%2C%20%25%20above%20200%20SMA%2C%20and%20higher-high%20count%20over%2060%20bars%20in%20code%3B%20combine%20into%20a%200-100%20trend%20score%20and%20rank."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Weekly open/close bias

`#3.6` · effort **`medium`**

```text
Analyse how {ticker} behaved after weekly closes above/below the prior week's high/low over the last 5 years (code). Report probabilities and sample sizes.
```

<a href="https://chatgpt.com/?q=Analyse%20how%20%7Bticker%7D%20behaved%20after%20weekly%20closes%20above%2Fbelow%20the%20prior%20week%27s%20high%2Flow%20over%20the%20last%205%20years%20%28code%29.%20Report%20probabilities%20and%20sample%20sizes."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Higher-timeframe liquidity map

`#3.7` · effort **`high`**

```text
Mark equal highs/lows, prior week/month highs/lows and untested gaps for {ticker} on daily and weekly data; explain likely liquidity targets.
```

<a href="https://chatgpt.com/?q=Mark%20equal%20highs%2Flows%2C%20prior%20week%2Fmonth%20highs%2Flows%20and%20untested%20gaps%20for%20%7Bticker%7D%20on%20daily%20and%20weekly%20data%3B%20explain%20likely%20liquidity%20targets."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
