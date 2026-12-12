**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 💬 Chart & candlestick reading

**9 prompts.** Effort = the recommended `reasoning.effort` in the API (in ChatGPT, use Thinking for `high` and above).

> [!TIP]
> **How to use:** click the green **Open in ChatGPT** button under a prompt → ChatGPT opens with the prompt filled in → pick **GPT-6.3 Astra** in the model menu → replace the `{placeholders}`, attach your chart or CSV, and send.

**Prompts:** [Structured chart read](#structured-chart-read) · [Candlestick explainer on my chart](#candlestick-explainer-on-my-chart) · [Pattern base-rate check](#pattern-base-rate-check) · [Support/resistance from data](#supportresistance-from-data) · [Chart pattern identification](#chart-pattern-identification) · [Compare two charts](#compare-two-charts) · [Order-flow / heatmap read](#order-flow--heatmap-read) · [Indicator divergence finder](#indicator-divergence-finder) · [Volume profile read](#volume-profile-read)

## Structured chart read

`#2.1` · effort **`medium`**

```text
Read the attached chart. Return: Timeframe, Trend (with swing points), Key levels (only prices you can read on the axis), Last-10-bar candlestick patterns, Indicator readings, Volume behaviour, Bull scenario, Bear scenario, Invalidation, Confidence 0-100. Write 'unreadable' instead of guessing.
```

<a href="https://chatgpt.com/?q=Read%20the%20attached%20chart.%20Return%3A%20Timeframe%2C%20Trend%20%28with%20swing%20points%29%2C%20Key%20levels%20%28only%20prices%20you%20can%20read%20on%20the%20axis%29%2C%20Last-10-bar%20candlestick%20patterns%2C%20Indicator%20readings%2C%20Volume%20behaviour%2C%20Bull%20scenario%2C%20Bear%20scenario%2C%20Invalidation%2C%20Confidence%200-100.%20Write%20%27unreadable%27%20instead%20of%20guessing."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Candlestick explainer on my chart

`#2.2` · effort **`low`**

```text
Circle-by-description: identify every candlestick pattern visible in the last 20 candles of this screenshot, explain what each implies and how reliable it is in this context (trend location, volume).
```

<a href="https://chatgpt.com/?q=Circle-by-description%3A%20identify%20every%20candlestick%20pattern%20visible%20in%20the%20last%2020%20candles%20of%20this%20screenshot%2C%20explain%20what%20each%20implies%20and%20how%20reliable%20it%20is%20in%20this%20context%20%28trend%20location%2C%20volume%29."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Pattern base-rate check

`#2.3` · effort **`high`**

```text
Using the attached 10y daily CSV for {ticker}, detect all bullish engulfing patterns with code, then compute forward 5- and 10-day returns, win rate and sample size vs the unconditional baseline. Is the pattern useful here?
```

<a href="https://chatgpt.com/?q=Using%20the%20attached%2010y%20daily%20CSV%20for%20%7Bticker%7D%2C%20detect%20all%20bullish%20engulfing%20patterns%20with%20code%2C%20then%20compute%20forward%205-%20and%2010-day%20returns%2C%20win%20rate%20and%20sample%20size%20vs%20the%20unconditional%20baseline.%20Is%20the%20pattern%20useful%20here%3F"><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Support/resistance from data

`#2.4` · effort **`high`**

```text
Compute support/resistance zones for {ticker} from the OHLCV data using swing-point clustering (code). Return zones with touch count, last touch date and strength score; plot them.
```

<a href="https://chatgpt.com/?q=Compute%20support%2Fresistance%20zones%20for%20%7Bticker%7D%20from%20the%20OHLCV%20data%20using%20swing-point%20clustering%20%28code%29.%20Return%20zones%20with%20touch%20count%2C%20last%20touch%20date%20and%20strength%20score%3B%20plot%20them."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Chart pattern identification

`#2.5` · effort **`medium`**

```text
Is there a classic chart pattern (flag, pennant, wedge, triangle, head & shoulders, double top/bottom, cup & handle) on this chart? Give the measured-move target, the breakout level, and what volume should do on a valid breakout.
```

<a href="https://chatgpt.com/?q=Is%20there%20a%20classic%20chart%20pattern%20%28flag%2C%20pennant%2C%20wedge%2C%20triangle%2C%20head%20%26%20shoulders%2C%20double%20top%2Fbottom%2C%20cup%20%26%20handle%29%20on%20this%20chart%3F%20Give%20the%20measured-move%20target%2C%20the%20breakout%20level%2C%20and%20what%20volume%20should%20do%20on%20a%20valid%20breakout."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Compare two charts

`#2.6` · effort **`medium`**

```text
Compare these two screenshots ({ticker A} vs {ticker B}): relative strength, structure, which has the cleaner setup and why.
```

<a href="https://chatgpt.com/?q=Compare%20these%20two%20screenshots%20%28%7Bticker%20A%7D%20vs%20%7Bticker%20B%7D%29%3A%20relative%20strength%2C%20structure%2C%20which%20has%20the%20cleaner%20setup%20and%20why."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Order-flow / heatmap read

`#2.7` · effort **`high`**

```text
Read this order-book heatmap / footprint screenshot: where is resting liquidity, signs of absorption or spoofing, and how that changes the short-term bias. State uncertainty clearly.
```

<a href="https://chatgpt.com/?q=Read%20this%20order-book%20heatmap%20%2F%20footprint%20screenshot%3A%20where%20is%20resting%20liquidity%2C%20signs%20of%20absorption%20or%20spoofing%2C%20and%20how%20that%20changes%20the%20short-term%20bias.%20State%20uncertainty%20clearly."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Indicator divergence finder

`#2.8` · effort **`high`**

```text
With the CSV provided, compute RSI(14) and MACD and find regular and hidden divergences in the last 120 bars with code; list them with dates and plot.
```

<a href="https://chatgpt.com/?q=With%20the%20CSV%20provided%2C%20compute%20RSI%2814%29%20and%20MACD%20and%20find%20regular%20and%20hidden%20divergences%20in%20the%20last%20120%20bars%20with%20code%3B%20list%20them%20with%20dates%20and%20plot."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Volume profile read

`#2.9` · effort **`medium`**

```text
From the attached volume profile chart, identify POC, value area high/low, low-volume nodes, and what they imply for the next session's likely rotation or trend.
```

<a href="https://chatgpt.com/?q=From%20the%20attached%20volume%20profile%20chart%2C%20identify%20POC%2C%20value%20area%20high%2Flow%2C%20low-volume%20nodes%2C%20and%20what%20they%20imply%20for%20the%20next%20session%27s%20likely%20rotation%20or%20trend."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
