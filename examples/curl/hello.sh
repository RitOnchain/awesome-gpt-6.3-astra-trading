#!/usr/bin/env bash
# OPENAI_API_KEY=... bash examples/curl/hello.sh
set -euo pipefail
curl https://api.openai.com/v1/responses \
  -H "Authorization: Bearer $OPENAI_API_KEY" -H "Content-Type: application/json" \
  -d '{"model":"gpt-6.3-astra","reasoning":{"effort":"low"},"input":"Summarise todays FOMC statement changes vs the prior one in 5 bullets."}'
