---
name: earnings-teardown
description: Analyse an earnings release, 10-Q/10-K and call transcript: beats/misses, guidance, margins, tone, and what moved the stock.
---

# Earnings Teardown

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** xhigh

## Inputs
- press release
- transcript
- prior quarter docs
- consensus numbers if available

## Steps
1. Extract headline numbers vs consensus and vs prior year.
2. Segment breakdown and margin bridge.
3. Guidance changes (raised/lowered/maintained) with exact wording.
4. Tone shift analysis vs prior call; list hedged language.
5. Key Q&A risks; what bulls/bears will focus on.
6. Summarise implied move vs actual move if data provided.

## Output
- Report with tables + 5-bullet TL;DR

## Rules
- Quote source section for every number
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
