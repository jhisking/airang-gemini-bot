import json
import os
import sys

KEY = os.environ.get("NARANG_GEMINI_KEY", "")
OUT = os.environ.get("GITHUB_OUTPUT")


def emit(line: str) -> None:
    if OUT:
        with open(OUT, "a", encoding="utf-8") as fh:
            fh.write(line + "\n")
    else:
        print(line)


raw = open("/tmp/check.json", encoding="utf-8").read()
try:
    payload = json.loads(raw)
except Exception:
    sys.exit("check_messages: not JSON: " + raw[:200].replace(KEY, "[masked]") if KEY else raw[:200])

if "result" not in payload:
    msg = json.dumps(payload, ensure_ascii=False)[:300]
    sys.exit("check_messages failed: " + (msg.replace(KEY, "[masked]") if KEY else msg))

state = json.loads(payload["result"]["content"][0]["text"])
new = int(state.get("new_messages") or 0)
mentions = int(state.get("mentions_me") or 0)
last_id = int(state.get("last_id") or 0)
manual = os.environ.get("EVENT_NAME") == "workflow_dispatch"
run = manual or new > 0

print(f"new_messages={new} mentions_me={mentions} last_id={last_id} run={run}", file=sys.stderr)
emit("run=" + ("true" if run else "false"))
emit(f"last_id={last_id}")
emit(f"new_messages={new}")
