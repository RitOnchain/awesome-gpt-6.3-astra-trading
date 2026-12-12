---
name: indicator-coder
description: Implement any technical indicator in Python (pandas/numpy) with tests against TA-Lib or pandas-ta.
---

# Indicator Coder

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** high

## Inputs
- indicator definition

## Steps
1. Implement vectorised version.
2. Handle warm-up NaNs.
3. Compare with library output; report max abs diff.
4. Document parameters.

## Output
- Code + test

## Rules
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
