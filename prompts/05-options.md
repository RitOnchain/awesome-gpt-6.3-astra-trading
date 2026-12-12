**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 💬 Options

**8 prompts.** Effort = the recommended `reasoning.effort` in the API (in ChatGPT, use Thinking for `high` and above).

> [!TIP]
> **How to use:** click the green **Open in ChatGPT** button under a prompt → ChatGPT opens with the prompt filled in → pick **GPT-6.3 Astra** in the model menu → replace the `{placeholders}`, attach your chart or CSV, and send.

**Prompts:** [Strategy chooser](#strategy-chooser) · [Greeks explainer on my position](#greeks-explainer-on-my-position) · [Covered call / CSP planner](#covered-call--csp-planner) · [IV rank & term structure](#iv-rank--term-structure) · [Adjustment plan](#adjustment-plan) · [0DTE risk check](#0dte-risk-check) · [Payoff diagram code](#payoff-diagram-code) · [Wheel strategy rules](#wheel-strategy-rules)

## Strategy chooser

`#5.1` · effort **`high`**

```text
My view on {ticker}: {direction}, {vol view}, {horizon}. Risk budget {amount}. Using this chain, compare 3 suitable strategies with max P/L, breakevens, POP, Greeks (compute in code), liquidity. Recommend one with entry/exit rules.
```

<a href="https://chatgpt.com/?q=My%20view%20on%20%7Bticker%7D%3A%20%7Bdirection%7D%2C%20%7Bvol%20view%7D%2C%20%7Bhorizon%7D.%20Risk%20budget%20%7Bamount%7D.%20Using%20this%20chain%2C%20compare%203%20suitable%20strategies%20with%20max%20P%2FL%2C%20breakevens%2C%20POP%2C%20Greeks%20%28compute%20in%20code%29%2C%20liquidity.%20Recommend%20one%20with%20entry%2Fexit%20rules."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Greeks explainer on my position

`#5.2` · effort **`medium`**

```text
Explain the Greeks of my position {legs} in plain English: what happens to P/L if the stock moves ±5%, IV drops 10 points, or 7 days pass. Compute in code.
```

<a href="https://chatgpt.com/?q=Explain%20the%20Greeks%20of%20my%20position%20%7Blegs%7D%20in%20plain%20English%3A%20what%20happens%20to%20P%2FL%20if%20the%20stock%20moves%20%C2%B15%25%2C%20IV%20drops%2010%20points%2C%20or%207%20days%20pass.%20Compute%20in%20code."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Covered call / CSP planner

`#5.3` · effort **`medium`**

```text
I own {shares} of {ticker} at {cost}. Suggest covered call strikes/expiries that balance premium vs upside cap; show annualised yield and assignment probability.
```

<a href="https://chatgpt.com/?q=I%20own%20%7Bshares%7D%20of%20%7Bticker%7D%20at%20%7Bcost%7D.%20Suggest%20covered%20call%20strikes%2Fexpiries%20that%20balance%20premium%20vs%20upside%20cap%3B%20show%20annualised%20yield%20and%20assignment%20probability."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## IV rank & term structure

`#5.4` · effort **`high`**

```text
From these chains across expiries, compute ATM IV term structure, 25-delta skew, IV rank vs the provided 1y IV history and HV20; interpret.
```

<a href="https://chatgpt.com/?q=From%20these%20chains%20across%20expiries%2C%20compute%20ATM%20IV%20term%20structure%2C%2025-delta%20skew%2C%20IV%20rank%20vs%20the%20provided%201y%20IV%20history%20and%20HV20%3B%20interpret."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Adjustment plan

`#5.5` · effort **`high`**

```text
My {strategy} on {ticker} is being tested (price now {price}). Give adjustment options (roll, close, convert), cost/benefit of each, and the rule I should pre-commit to.
```

<a href="https://chatgpt.com/?q=My%20%7Bstrategy%7D%20on%20%7Bticker%7D%20is%20being%20tested%20%28price%20now%20%7Bprice%7D%29.%20Give%20adjustment%20options%20%28roll%2C%20close%2C%20convert%29%2C%20cost%2Fbenefit%20of%20each%2C%20and%20the%20rule%20I%20should%20pre-commit%20to."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## 0DTE risk check

`#5.6` · effort **`high`**

```text
I'm considering 0DTE {strategy} on SPX. Quantify gamma risk, worst-case scenarios for a 1% move in the last hour, and position-size limits. Be blunt about risks.
```

<a href="https://chatgpt.com/?q=I%27m%20considering%200DTE%20%7Bstrategy%7D%20on%20SPX.%20Quantify%20gamma%20risk%2C%20worst-case%20scenarios%20for%20a%201%25%20move%20in%20the%20last%20hour%2C%20and%20position-size%20limits.%20Be%20blunt%20about%20risks."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Payoff diagram code

`#5.7` · effort **`medium`**

```text
Write Python to plot the expiry and T+N payoff of {legs} using Black-Scholes with IV {iv}, r {r}.
```

<a href="https://chatgpt.com/?q=Write%20Python%20to%20plot%20the%20expiry%20and%20T%2BN%20payoff%20of%20%7Blegs%7D%20using%20Black-Scholes%20with%20IV%20%7Biv%7D%2C%20r%20%7Br%7D."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Wheel strategy rules

`#5.8` · effort **`medium`**

```text
Write a complete rule set for running the wheel on {ticker} including strike selection by delta, earnings avoidance, assignment handling and when to stop.
```

<a href="https://chatgpt.com/?q=Write%20a%20complete%20rule%20set%20for%20running%20the%20wheel%20on%20%7Bticker%7D%20including%20strike%20selection%20by%20delta%2C%20earnings%20avoidance%2C%20assignment%20handling%20and%20when%20to%20stop."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
