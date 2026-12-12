---
name: sec-filing-watcher
description: Monitor new SEC filings (8-K, 4, 13D/G, 13F) for a watchlist and summarise material changes.
---

# Sec Filing Watcher

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** medium

## Inputs
- watchlist
- EDGAR access (edgartools / EDGAR MCP)

## Steps
1. Pull new filings since last check.
2. Classify materiality.
3. Summarise insider buys/sells (Form 4) with size vs holdings.
4. Alert list.

## Output
- Alert table

## Rules
- Link to filing on sec.gov
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
