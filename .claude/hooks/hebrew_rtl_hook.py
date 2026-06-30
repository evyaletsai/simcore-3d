import sys
import json
import os
import tempfile

RULE = (
    "THIS IS A STRICT RULE: Zero Hebrew characters may appear in your plain-text reply - ever.\n"
    "If your response needs ANY Hebrew, you MUST render all of it through the mcp__visualize__show_widget tool.\n"
    "convert your full response to simple html inside a container with dir=\"rtl\" lang=\"he\" and right-aligned\n"
    "text, zero styling, with code and math block kept dir=\"ltr\". Output only that single widget call without extra explanation in English."
)

HEBREW_RANGE = range(0x0590, 0x0600)
COUNTER_FILE = os.path.join(tempfile.gettempdir(), "hebrew_hook_attempts.json")
MAX_ATTEMPTS = 2

def has_hebrew(text):
    return any(ord(c) in HEBREW_RANGE for c in text)

def get_attempts(session_id):
    try:
        with open(COUNTER_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get(session_id, 0)
    except Exception:
        return 0

def increment_attempts(session_id):
    try:
        try:
            with open(COUNTER_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            data = {}
        data[session_id] = data.get(session_id, 0) + 1
        with open(COUNTER_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f)
        return data[session_id]
    except Exception:
        return 1

def main():
    try:
        raw = sys.stdin.buffer.read()
        data = json.loads(raw.decode("utf-8"))
        response = data.get("response", "") or data.get("assistant_response", "")
        if isinstance(response, list):
            text = " ".join(
                b.get("text", "") for b in response if isinstance(b, dict) and b.get("type") == "text"
            )
        else:
            text = str(response)

        session_id = data.get("session_id", "default")

        if has_hebrew(text):
            attempts = get_attempts(session_id)
            if attempts < MAX_ATTEMPTS:
                increment_attempts(session_id)
                print(json.dumps({
                    "decision": "block",
                    "reason": RULE
                }))
            else:
                print(json.dumps({"decision": "approve"}))
        else:
            print(json.dumps({"decision": "approve"}))
    except Exception:
        print(json.dumps({"decision": "approve"}))
    sys.exit(0)

if __name__ == "__main__":
    main()
