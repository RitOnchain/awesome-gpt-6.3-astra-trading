---
name: backtest-auditor
description: Audit an existing backtest for look-ahead, survivorship, overfitting, data snooping, unrealistic fills.
---

# Backtest Auditor

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** xhigh

## Inputs
- backtest code + results

## Steps
1. Trace every feature to its timestamp; flag future data.
2. Check universe construction and delisted symbols.
3. Count parameters tried; estimate deflated Sharpe.
4. Check cost and fill assumptions vs liquidity.
5. Suggest robustness tests: parameter sweep, Monte Carlo of trades, regime splits.

## Output
- Issue list by severity + fixes

## Rules
- Be harsh; assume the backtest is wrong until proven
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
