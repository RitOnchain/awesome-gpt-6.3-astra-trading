**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

# 💬 Quant math

**8 prompts.** Effort = the recommended `reasoning.effort` in the API (in ChatGPT, use Thinking for `high` and above).

> [!TIP]
> **How to use:** click the green **Open in ChatGPT** button under a prompt → ChatGPT opens with the prompt filled in → pick **GPT-6.3 Astra** in the model menu → replace the `{placeholders}`, attach your chart or CSV, and send.

**Prompts:** [Explain & compute Sharpe](#explain--compute-sharpe) · [Deflated Sharpe](#deflated-sharpe) · [VaR three ways](#var-three-ways) · [Black-Scholes & Greeks](#black-scholes--greeks) · [Volatility modelling](#volatility-modelling) · [Kalman hedge ratio](#kalman-hedge-ratio) · [Risk of ruin](#risk-of-ruin) · [Optimal f / Kelly derivation](#optimal-f--kelly-derivation)

## Explain & compute Sharpe

`#12.1` · effort **`low`**

```text
Compute annualised Sharpe and Sortino from these daily returns with code; explain assumptions (rf, 252 days).
```

<a href="https://chatgpt.com/?q=Compute%20annualised%20Sharpe%20and%20Sortino%20from%20these%20daily%20returns%20with%20code%3B%20explain%20assumptions%20%28rf%2C%20252%20days%29."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Deflated Sharpe

`#12.2` · effort **`xhigh`**

```text
I tried {N} strategy variants; best Sharpe {S} over {T} days. Compute the deflated Sharpe ratio and probability of backtest overfitting; explain.
```

<a href="https://chatgpt.com/?q=I%20tried%20%7BN%7D%20strategy%20variants%3B%20best%20Sharpe%20%7BS%7D%20over%20%7BT%7D%20days.%20Compute%20the%20deflated%20Sharpe%20ratio%20and%20probability%20of%20backtest%20overfitting%3B%20explain."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## VaR three ways

`#12.3` · effort **`high`**

```text
Compute 1-day 95% and 99% VaR and CVaR for this portfolio using historical, parametric and Monte Carlo methods; compare.
```

<a href="https://chatgpt.com/?q=Compute%201-day%2095%25%20and%2099%25%20VaR%20and%20CVaR%20for%20this%20portfolio%20using%20historical%2C%20parametric%20and%20Monte%20Carlo%20methods%3B%20compare."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Black-Scholes & Greeks

`#12.4` · effort **`medium`**

```text
Implement Black-Scholes price and Greeks in Python, verify put-call parity, and price {option}.
```

<a href="https://chatgpt.com/?q=Implement%20Black-Scholes%20price%20and%20Greeks%20in%20Python%2C%20verify%20put-call%20parity%2C%20and%20price%20%7Boption%7D."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Volatility modelling

`#12.5` · effort **`xhigh`**

```text
Fit GARCH(1,1) to these returns with arch, forecast 10-day vol, compare with realised and implied.
```

<a href="https://chatgpt.com/?q=Fit%20GARCH%281%2C1%29%20to%20these%20returns%20with%20arch%2C%20forecast%2010-day%20vol%2C%20compare%20with%20realised%20and%20implied."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Kalman hedge ratio

`#12.6` · effort **`xhigh`**

```text
Estimate a dynamic hedge ratio between {A} and {B} with a Kalman filter; plot and backtest the spread.
```

<a href="https://chatgpt.com/?q=Estimate%20a%20dynamic%20hedge%20ratio%20between%20%7BA%7D%20and%20%7BB%7D%20with%20a%20Kalman%20filter%3B%20plot%20and%20backtest%20the%20spread."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Risk of ruin

`#12.7` · effort **`medium`**

```text
Compute risk of ruin for win rate {p}, payoff {b}, risk {f}% per trade, ruin = −{x}% using simulation.
```

<a href="https://chatgpt.com/?q=Compute%20risk%20of%20ruin%20for%20win%20rate%20%7Bp%7D%2C%20payoff%20%7Bb%7D%2C%20risk%20%7Bf%7D%25%20per%20trade%2C%20ruin%20%3D%20%E2%88%92%7Bx%7D%25%20using%20simulation."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>

## Optimal f / Kelly derivation

`#12.8` · effort **`max`**

```text
Derive the Kelly criterion for binary and continuous returns, show why half Kelly is common, and simulate growth vs drawdown for fractions 0.1–1.0.
```

<a href="https://chatgpt.com/?q=Derive%20the%20Kelly%20criterion%20for%20binary%20and%20continuous%20returns%2C%20show%20why%20half%20Kelly%20is%20common%2C%20and%20simulate%20growth%20vs%20drawdown%20for%20fractions%200.1%E2%80%931.0."><img alt="Open in ChatGPT" src="../assets/brand/open-in-chatgpt.png" height="34"></a>

<sub>👆 Click to open this prompt in ChatGPT, then pick <b>GPT-6.3 Astra</b> in the model menu.</sub>


---

> [!TIP]
> **New AI trading tools land every week.** I post the best free AI tools, models and trading workflows almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind trading at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🚀 Start here](../docs/start-here.md)** · **[🧩 Skills](../skills/README.md)** · **[💬 Prompts](../prompts/README.md)** · **[🔌 MCP](../mcp/README.md)** · **[🤖 Agents](../agents/README.md)** · **[🧰 Free tools](../resources/README.md)** · **[🧮 Quant math](../docs/quant-math.md)** · **[🛡️ Safety](../SAFETY.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-gpt-6.3-astra-trading?style=for-the-badge&logo=github&label=Star&color=10a37f)](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Links checked 2026-12-12 · Not financial advice: see [DISCLAIMER](../DISCLAIMER.md) · Found a dead link? [Open an issue](https://github.com/RitOnchain/awesome-gpt-6.3-astra-trading/issues/new/choose)</sub>
