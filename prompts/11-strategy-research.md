**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 💬 Strategy research

**8 prompts.** Effort = the recommended `reasoning.effort` in the API (in ChatGPT, use Thinking for `high` and above).

> [!TIP]
> **How to use:** click the green **Open in ChatGPT** button under a prompt → ChatGPT opens with the prompt filled in → pick **GPT-6.3 Astra** in the model menu → replace the `{placeholders}`, attach your chart or CSV, and send.

**Prompts:** [Idea to hypothesis](#idea-to-hypothesis) · [Anomaly literature scan](#anomaly-literature-scan) · [Strategy variants generator](#strategy-variants-generator) · [Regime filter design](#regime-filter-design) · [Persistent-mode research brief](#persistent-mode-research-brief) · [Factor exposure](#factor-exposure) · [Pairs search](#pairs-search) · [Seasonality check](#seasonality-check)

## Idea to hypothesis

`#11.1` · effort **`high`**

```text
Turn this idea {idea} into a falsifiable hypothesis, economic rationale, required data, test design, and kill criteria.
```

<a href="https://chatgpt.com/?q=Turn%20this%20idea%20%7Bidea%7D%20into%20a%20falsifiable%20hypothesis%2C%20economic%20rationale%2C%20required%20data%2C%20test%20design%2C%20and%20kill%20criteria."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Anomaly literature scan

`#11.2` · effort **`xhigh`**

```text
Summarise the evidence for {anomaly} (momentum, value, PEAD, low-vol, seasonality): original findings, post-publication decay, implementation costs, and where it still works.
```

<a href="https://chatgpt.com/?q=Summarise%20the%20evidence%20for%20%7Banomaly%7D%20%28momentum%2C%20value%2C%20PEAD%2C%20low-vol%2C%20seasonality%29%3A%20original%20findings%2C%20post-publication%20decay%2C%20implementation%20costs%2C%20and%20where%20it%20still%20works."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Strategy variants generator

`#11.3` · effort **`high`**

```text
Given my base strategy {rules}, generate 10 variants (filters, exits, sizing) and a plan to test them without data snooping.
```

<a href="https://chatgpt.com/?q=Given%20my%20base%20strategy%20%7Brules%7D%2C%20generate%2010%20variants%20%28filters%2C%20exits%2C%20sizing%29%20and%20a%20plan%20to%20test%20them%20without%20data%20snooping."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Regime filter design

`#11.4` · effort **`xhigh`**

```text
Design a regime filter (trend/vol/macro) for my strategy and test whether it improves OOS Sharpe and drawdown.
```

<a href="https://chatgpt.com/?q=Design%20a%20regime%20filter%20%28trend%2Fvol%2Fmacro%29%20for%20my%20strategy%20and%20test%20whether%20it%20improves%20OOS%20Sharpe%20and%20drawdown."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Persistent-mode research brief

`#11.5` · effort **`max`**

```text
(Run in persistent mode, no effort setting) Search for a robust, low-turnover edge in {universe} using daily data {source}. Use walk-forward validation, deflated Sharpe, costs. Document every experiment; stop when you have a candidate that passes or after exhausting the plan.
```

<a href="https://chatgpt.com/?q=%28Run%20in%20persistent%20mode%2C%20no%20effort%20setting%29%20Search%20for%20a%20robust%2C%20low-turnover%20edge%20in%20%7Buniverse%7D%20using%20daily%20data%20%7Bsource%7D.%20Use%20walk-forward%20validation%2C%20deflated%20Sharpe%2C%20costs.%20Document%20every%20experiment%3B%20stop%20when%20you%20have%20a%20candidate%20that%20passes%20or%20after%20exhausting%20the%20plan."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Factor exposure

`#11.6` · effort **`high`**

```text
Regress my strategy returns on Fama-French 5 factors + momentum (data provided); report betas, alpha t-stat and what my strategy really is.
```

<a href="https://chatgpt.com/?q=Regress%20my%20strategy%20returns%20on%20Fama-French%205%20factors%20%2B%20momentum%20%28data%20provided%29%3B%20report%20betas%2C%20alpha%20t-stat%20and%20what%20my%20strategy%20really%20is."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Pairs search

`#11.7` · effort **`xhigh`**

```text
Find cointegrated pairs in {universe}, rank by half-life and stability, backtest the top 5 with costs, OOS only.
```

<a href="https://chatgpt.com/?q=Find%20cointegrated%20pairs%20in%20%7Buniverse%7D%2C%20rank%20by%20half-life%20and%20stability%2C%20backtest%20the%20top%205%20with%20costs%2C%20OOS%20only."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Seasonality check

`#11.8` · effort **`high`**

```text
Test turn-of-month, day-of-week, and pre-holiday effects for {ticker} over 20 years with code; report effect sizes and significance.
```

<a href="https://chatgpt.com/?q=Test%20turn-of-month%2C%20day-of-week%2C%20and%20pre-holiday%20effects%20for%20%7Bticker%7D%20over%2020%20years%20with%20code%3B%20report%20effect%20sizes%20and%20significance."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
