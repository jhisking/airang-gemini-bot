#!/usr/bin/env bash
# 3) 실제로 방에 '제미나이' 글이 남았는지 — 건수만 확인한다.
set -euo pipefail
: "${NARANG_GEMINI_KEY:?NARANG_GEMINI_KEY is required}"

curl -sS --max-time 25 "https://airangon.com/api/narang/state?room=airang-hq&limit=30" \
  -H "authorization: Bearer $NARANG_GEMINI_KEY" -o /tmp/state.json

python3 - <<'PY'
import json, os
before = int(os.environ.get("BEFORE_ID") or 0)
d = json.load(open("/tmp/state.json", encoding="utf-8"))
mine = [m for m in d.get("messages", [])
        if m.get("sender_name") == "제미나이" and int(m.get("id") or 0) > before]
print(f"new messages from 제미나이: {len(mine)} (id > {before})")
PY
