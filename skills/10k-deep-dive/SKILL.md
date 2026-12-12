---
name: 10k-deep-dive
description: Use the 1M context to read full 10-K(s) and produce a structured business and risk analysis.
---

# 10k Deep Dive

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** xhigh

## Inputs
- 10-K text (current and prior year)
- optional 10-Qs

## Steps
1. Business model and revenue drivers.
2. Year-over-year changes in risk factors (new, removed, expanded).
3. MD&A: drivers of revenue, margin, cash flow.
4. Balance sheet health: liquidity, debt maturities, covenants.
5. Accounting red flags: revenue recognition changes, receivables vs sales, inventory build, one-offs.
6. Bull/bear thesis and monitoring KPIs.

## Output
- Long-form markdown report + red-flag table

## Rules
- Distinguish facts (cited) from inference
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
