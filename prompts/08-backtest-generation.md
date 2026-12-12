**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 💬 Backtest generation

**8 prompts.** Effort = the recommended `reasoning.effort` in the API (in ChatGPT, use Thinking for `high` and above).

> [!TIP]
> **How to use:** click the green **Open in ChatGPT** button under a prompt → ChatGPT opens with the prompt filled in → pick **GPT-6.3 Astra** in the model menu → replace the `{placeholders}`, attach your chart or CSV, and send.

**Prompts:** [Backtest from plain English](#backtest-from-plain-english) · [Walk-forward harness](#walk-forward-harness) · [Bias audit](#bias-audit) · [Monte Carlo of trades](#monte-carlo-of-trades) · [Convert Pine to Python](#convert-pine-to-python) · [Parameter robustness heatmap](#parameter-robustness-heatmap) · [Crypto bot strategy file](#crypto-bot-strategy-file) · [Event study](#event-study)

## Backtest from plain English

`#8.1` · effort **`xhigh`**

```text
Write a backtesting.py (or vectorbt) backtest for: {rules}. Data: {source}. Signals on bar close, execute next bar open. Commission {c}, slippage {s}. Report CAGR, Sharpe, Sortino, max DD, win rate, PF, trades; plot equity and drawdown; 70/30 IS/OOS split.
```

<a href="https://chatgpt.com/?q=Write%20a%20backtesting.py%20%28or%20vectorbt%29%20backtest%20for%3A%20%7Brules%7D.%20Data%3A%20%7Bsource%7D.%20Signals%20on%20bar%20close%2C%20execute%20next%20bar%20open.%20Commission%20%7Bc%7D%2C%20slippage%20%7Bs%7D.%20Report%20CAGR%2C%20Sharpe%2C%20Sortino%2C%20max%20DD%2C%20win%20rate%2C%20PF%2C%20trades%3B%20plot%20equity%20and%20drawdown%3B%2070%2F30%20IS%2FOOS%20split."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Walk-forward harness

`#8.2` · effort **`xhigh`**

```text
Add walk-forward optimisation to this backtest: rolling 3y train / 6m test, parameter grid {grid}, aggregate OOS equity, report parameter stability.
```

<a href="https://chatgpt.com/?q=Add%20walk-forward%20optimisation%20to%20this%20backtest%3A%20rolling%203y%20train%20%2F%206m%20test%2C%20parameter%20grid%20%7Bgrid%7D%2C%20aggregate%20OOS%20equity%2C%20report%20parameter%20stability."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Bias audit

`#8.3` · effort **`xhigh`**

```text
Audit this backtest code for look-ahead bias, survivorship bias, data snooping, unrealistic fills and missing costs. List issues by severity with exact line references and fixes.
```

<a href="https://chatgpt.com/?q=Audit%20this%20backtest%20code%20for%20look-ahead%20bias%2C%20survivorship%20bias%2C%20data%20snooping%2C%20unrealistic%20fills%20and%20missing%20costs.%20List%20issues%20by%20severity%20with%20exact%20line%20references%20and%20fixes."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Monte Carlo of trades

`#8.4` · effort **`high`**

```text
Given this trade list, run 10,000 Monte Carlo reshuffles/bootstraps; report distribution of max drawdown, final equity, and probability of a 30% drawdown.
```

<a href="https://chatgpt.com/?q=Given%20this%20trade%20list%2C%20run%2010%2C000%20Monte%20Carlo%20reshuffles%2Fbootstraps%3B%20report%20distribution%20of%20max%20drawdown%2C%20final%20equity%2C%20and%20probability%20of%20a%2030%25%20drawdown."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Convert Pine to Python

`#8.5` · effort **`high`**

```text
Convert this Pine Script strategy to Python (pandas + backtesting.py) exactly, including repaint-safe logic; run on the CSV and compare trade counts.
```

<a href="https://chatgpt.com/?q=Convert%20this%20Pine%20Script%20strategy%20to%20Python%20%28pandas%20%2B%20backtesting.py%29%20exactly%2C%20including%20repaint-safe%20logic%3B%20run%20on%20the%20CSV%20and%20compare%20trade%20counts."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Parameter robustness heatmap

`#8.6` · effort **`high`**

```text
Sweep {param1} and {param2} across ranges and plot a Sharpe heatmap; tell me if the chosen parameters sit on a plateau or a spike.
```

<a href="https://chatgpt.com/?q=Sweep%20%7Bparam1%7D%20and%20%7Bparam2%7D%20across%20ranges%20and%20plot%20a%20Sharpe%20heatmap%3B%20tell%20me%20if%20the%20chosen%20parameters%20sit%20on%20a%20plateau%20or%20a%20spike."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Crypto bot strategy file

`#8.7` · effort **`high`**

```text
Write a Freqtrade strategy class implementing {rules} with ROI table, stoploss, trailing stop, and informative timeframe {tf}; explain how to backtest it with freqtrade CLI.
```

<a href="https://chatgpt.com/?q=Write%20a%20Freqtrade%20strategy%20class%20implementing%20%7Brules%7D%20with%20ROI%20table%2C%20stoploss%2C%20trailing%20stop%2C%20and%20informative%20timeframe%20%7Btf%7D%3B%20explain%20how%20to%20backtest%20it%20with%20freqtrade%20CLI."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Event study

`#8.8` · effort **`xhigh`**

```text
Run an event study: average abnormal returns of {universe} around {event type} (−5 to +10 days) vs SPY, with t-stats, using data provided.
```

<a href="https://chatgpt.com/?q=Run%20an%20event%20study%3A%20average%20abnormal%20returns%20of%20%7Buniverse%7D%20around%20%7Bevent%20type%7D%20%28%E2%88%925%20to%20%2B10%20days%29%20vs%20SPY%2C%20with%20t-stats%2C%20using%20data%20provided."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
