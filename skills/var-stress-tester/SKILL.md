---
name: var-stress-tester
description: Compute VaR/CVaR (historical, parametric, Monte Carlo) and scenario stress tests for a portfolio.
---

# Var Stress Tester

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** high

## Inputs
- positions
- returns history

## Steps
1. Compute 1-day 95/99% VaR three ways.
2. Compute CVaR.
3. Run scenarios: 2008, 2020, 2022 rates, custom shocks.

## Output
- Risk table + interpretation

## Rules
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
