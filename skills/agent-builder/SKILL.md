---
name: agent-builder
description: Scaffold a paper-trading agent: data tools, Astra analysis, risk layer, approvals, journal.
---

# Agent Builder

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** xhigh

## Inputs
- broker (paper)
- strategy
- limits

## Steps
1. Generate the project structure of the reference agent (agents/reference-agent).
2. Implement data adapters and schema.
3. Implement risk.py with limits and kill switch.
4. Add tests and dry-run mode.
5. Document run instructions.

## Output
- Repo scaffold

## Rules
- Live trading disabled by default
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
