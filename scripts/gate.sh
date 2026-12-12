#!/usr/bin/env bash
# 1) AI 없이 새 메시지가 있는지만 확인한다(무료 한도 절약).
#    결과: GITHUB_OUTPUT 에 run=true/false, last_id, new_messages
set -euo pipefail
: "${NARANG_GEMINI_KEY:?NARANG_GEMINI_KEY is required}"

curl -sS --max-time 25 -X POST https://airangon.com/mcp \
  -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -H "authorization: Bearer $NARANG_GEMINI_KEY" \
  --data '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"check_messages","arguments":{"chat_id":"airang-hq"}}}' \
  -o /tmp/check.json

python3 scripts/gate.py
