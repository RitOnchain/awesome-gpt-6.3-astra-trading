---
name: backtest-generator
description: Write a correct, bias-free backtest for a described strategy in Python (backtesting.py / vectorbt / pandas) including costs.
---

# Backtest Generator

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** xhigh

## Inputs
- strategy rules in plain English
- data source
- costs/slippage assumptions

## Steps
1. Restate rules unambiguously; ask about undefined edges.
2. Write code with signals computed on bar t and executed on bar t+1.
3. Include commissions, slippage, position sizing.
4. Split in-sample / out-of-sample; add walk-forward option.
5. Report metrics: CAGR, Sharpe, Sortino, max DD, win rate, profit factor, exposure, trades.
6. Plot equity and drawdown.

## Output
- Runnable code + metrics table + caveats

## Rules
- No look-ahead; no survivorship-biased universes without warning
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
