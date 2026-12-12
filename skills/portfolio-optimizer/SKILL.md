---
name: portfolio-optimizer
description: Build a portfolio with mean-variance, risk parity, HRP or Black-Litterman and stress test it.
---

# Portfolio Optimizer

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** xhigh

## Inputs
- tickers
- returns history
- constraints

## Steps
1. Estimate returns/covariance (shrinkage).
2. Run 2-3 methods via PyPortfolioOpt/Riskfolio/skfolio.
3. Compare weights, vol, drawdown, turnover.
4. Stress test with historical crises.

## Output
- Weights table + risk report

## Rules
- Estimation error warnings
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
