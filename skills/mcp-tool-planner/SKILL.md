---
name: mcp-tool-planner
description: Given connected MCP servers, plan which tools to call and in what order for a trading question; minimise calls.
---

# Mcp Tool Planner

**Recommended model:** gpt-6.3-astra · **reasoning.effort:** low

## Inputs
- question
- available tool list

## Steps
1. Map question to required data.
2. Choose tools; batch requests.
3. Validate returned data freshness.
4. Answer with citations to tool outputs.

## Output
- Plan + answer

## Rules
- Never call order tools without approval
- Use tools or code interpreter for all data and arithmetic; never invent prices or figures.
- Include data timestamps; label everything as education, not financial advice.
