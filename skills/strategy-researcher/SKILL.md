---
name: strategy-researcher
description: Research a strategy idea end to end: hypothesis, literature, data, test design, results, decision.
---

# Strategy Researcher

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** xhigh

## Inputs
- idea
- market/universe
- data access

## Steps
1. Write a falsifiable hypothesis and economic rationale.
2. Find prior evidence (papers, known anomalies) and decay risks.
3. Design tests with OOS and walk-forward.
4. Run tests via code; summarise.
5. Decide: reject / iterate / paper trade, with reasons.

## Output
- Research memo

## Rules
- Pre-register parameters before testing
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
