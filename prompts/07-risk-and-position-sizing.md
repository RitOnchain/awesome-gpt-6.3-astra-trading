**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 💬 Risk & position sizing

**8 prompts.** Effort = the recommended `reasoning.effort` in the API (in ChatGPT, use Thinking for `high` and above).

> [!TIP]
> **How to use:** click the green **Open in ChatGPT** button under a prompt → ChatGPT opens with the prompt filled in → pick **GPT-6.3 Astra** in the model menu → replace the `{placeholders}`, attach your chart or CSV, and send.

**Prompts:** [Size this trade](#size-this-trade) · [Portfolio heat](#portfolio-heat) · [Kelly sanity](#kelly-sanity) · [Drawdown recovery plan](#drawdown-recovery-plan) · [ATR stop calculator](#atr-stop-calculator) · [Correlation check](#correlation-check) · [Risk rulebook](#risk-rulebook) · [Stress my book](#stress-my-book)

## Size this trade

`#7.1` · effort **`low`**

```text
Equity {E}, risk {r}%, entry {entry}, stop {stop}, instrument {specs}. Compute size, notional, margin, leverage, % equity at risk. Show the formula.
```

<a href="https://chatgpt.com/?q=Equity%20%7BE%7D%2C%20risk%20%7Br%7D%25%2C%20entry%20%7Bentry%7D%2C%20stop%20%7Bstop%7D%2C%20instrument%20%7Bspecs%7D.%20Compute%20size%2C%20notional%2C%20margin%2C%20leverage%2C%20%25%20equity%20at%20risk.%20Show%20the%20formula."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Portfolio heat

`#7.2` · effort **`medium`**

```text
Here are my open positions with stops. Compute total open risk (portfolio heat) in $ and % equity, correlation clusters, and whether I can take a new trade under a 6% heat cap.
```

<a href="https://chatgpt.com/?q=Here%20are%20my%20open%20positions%20with%20stops.%20Compute%20total%20open%20risk%20%28portfolio%20heat%29%20in%20%24%20and%20%25%20equity%2C%20correlation%20clusters%2C%20and%20whether%20I%20can%20take%20a%20new%20trade%20under%20a%206%25%20heat%20cap."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Kelly sanity

`#7.3` · effort **`medium`**

```text
My stats: win rate {p}, avg win {W}, avg loss {L}. Compute full Kelly, half and quarter Kelly, expectancy, and risk of ruin for a 50% drawdown. Recommend a fraction.
```

<a href="https://chatgpt.com/?q=My%20stats%3A%20win%20rate%20%7Bp%7D%2C%20avg%20win%20%7BW%7D%2C%20avg%20loss%20%7BL%7D.%20Compute%20full%20Kelly%2C%20half%20and%20quarter%20Kelly%2C%20expectancy%2C%20and%20risk%20of%20ruin%20for%20a%2050%25%20drawdown.%20Recommend%20a%20fraction."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Drawdown recovery plan

`#7.4` · effort **`medium`**

```text
I'm in a {x}% drawdown. Compute the gain needed to recover, propose a size-down schedule and conditions to size back up.
```

<a href="https://chatgpt.com/?q=I%27m%20in%20a%20%7Bx%7D%25%20drawdown.%20Compute%20the%20gain%20needed%20to%20recover%2C%20propose%20a%20size-down%20schedule%20and%20conditions%20to%20size%20back%20up."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## ATR stop calculator

`#7.5` · effort **`low`**

```text
Compute ATR(14) from these bars and suggest 1.5× and 2× ATR stops for long and short from {entry}; show resulting position sizes for {risk}.
```

<a href="https://chatgpt.com/?q=Compute%20ATR%2814%29%20from%20these%20bars%20and%20suggest%201.5%C3%97%20and%202%C3%97%20ATR%20stops%20for%20long%20and%20short%20from%20%7Bentry%7D%3B%20show%20resulting%20position%20sizes%20for%20%7Brisk%7D."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Correlation check

`#7.6` · effort **`medium`**

```text
Compute 60-day rolling correlations among {tickers} and tell me which positions are effectively the same bet.
```

<a href="https://chatgpt.com/?q=Compute%2060-day%20rolling%20correlations%20among%20%7Btickers%7D%20and%20tell%20me%20which%20positions%20are%20effectively%20the%20same%20bet."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Risk rulebook

`#7.7` · effort **`high`**

```text
Write me a one-page risk rulebook (per-trade risk, daily/weekly loss limits, max positions, news rules, leverage) for a {style} trader with {equity} account.
```

<a href="https://chatgpt.com/?q=Write%20me%20a%20one-page%20risk%20rulebook%20%28per-trade%20risk%2C%20daily%2Fweekly%20loss%20limits%2C%20max%20positions%2C%20news%20rules%2C%20leverage%29%20for%20a%20%7Bstyle%7D%20trader%20with%20%7Bequity%7D%20account."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Stress my book

`#7.8` · effort **`high`**

```text
Stress test my portfolio {positions} against 2008, Covid March 2020, 2022 rate shock and a −10% overnight gap using historical returns (code). Output P/L per scenario.
```

<a href="https://chatgpt.com/?q=Stress%20test%20my%20portfolio%20%7Bpositions%7D%20against%202008%2C%20Covid%20March%202020%2C%202022%20rate%20shock%20and%20a%20%E2%88%9210%25%20overnight%20gap%20using%20historical%20returns%20%28code%29.%20Output%20P%2FL%20per%20scenario."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
