import sys
import json

RULE = (
    "THIS IS A STRICT RULE: Zero Hebrew characters may appear in your plain-text reply - ever.\n"
    "If your response needs ANY Hebrew, you MUST render all of it through the mcp__visualize__show_widget tool.\n"
    "convert your full response to simple html inside a container with dir=\"rtl\" lang=\"he\" and right-aligned\n"
    "text, zero styling, with code and math block kept dir=\"ltr\". Output only that single widget call without extra explanation in English."
)

HEBREW_RANGE = range(0x0590, 0x0600)

def has_hebrew(text):
    return any(ord(c) in HEBREW_RANGE for c in text)

def main():
    try:
        raw = sys.stdin.buffer.read()
        data = json.loads(raw.decode("utf-8"))
        prompt = data.get("prompt", "")
        if has_hebrew(prompt):
            print(json.dumps({"hookSpecificOutput": {"additionalSystemPrompt": RULE}}))
        else:
            print(json.dumps({}))
    except Exception:
        print(json.dumps({}))
    sys.exit(0)

if __name__ == "__main__":
    main()
