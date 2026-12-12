"""gemini -o json 출력에서 도구 호출 이름만 요약한다(대화 내용은 출력하지 않는다)."""
import json

try:
    data = json.load(open("/tmp/gemini.json", encoding="utf-8"))
except Exception:
    print("tool calls: (no json output)")
    raise SystemExit(0)

stats = (data.get("stats") or {}).get("tools") or {}
by_name = stats.get("byName") or {}
names = [f"{name}x{count}" for name, count in by_name.items()]
print("tool calls:", ", ".join(names) if names else "(none)")
print("reply called:", str(any("reply" in name for name in by_name)).lower())
