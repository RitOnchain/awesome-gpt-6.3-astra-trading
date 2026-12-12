---
name: forex-session-planner
description: Plan FX trades around sessions, rate differentials, and calendar events.
---

# Forex Session Planner

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** medium

## Inputs
- pairs
- calendar

## Steps
1. Map session times (Asia/London/NY) to user's timezone.
2. Note rate differential/carry.
3. List events per currency.
4. Levels and plan per pair.

## Output
- Session plan table

## Rules
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
