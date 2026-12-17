"""make.fun entry: writes the entry text to /output/entry.txt.

Falls back to $MAKEFUN_OUTPUT_DIR/entry.txt, then output/entry.txt, when /output is not writable.
Self-checking gate: UTF-8 text of 1..280 characters, not only white space, at most 39 words.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = 'Formula: [Name], saw [trigger: launch/hire/funding] — [numbered outcome] in [timeframe]?\nExample: Maya, saw your Austin launch — 12 demo calls in 7 days?'

LIMIT = 280
MAX_WORDS = 39


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert text.strip(), "entry must not be only white space"
    words = text.split()
    assert 1 <= len(words) <= MAX_WORDS, f"word count {len(words)} outside 1..{MAX_WORDS}"
    assert ENTRY.startswith("Formula: [Name], saw")
    assert "Example: Maya, saw your Austin launch" in ENTRY
    assert ENTRY.count("[")==4
    out = None
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        target_dir = env_dir if env_dir else "output"
        os.makedirs(target_dir, exist_ok=True)
        out = os.path.join(target_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT} | words: {len(words)} / {MAX_WORDS}] written to {out}")


if __name__ == "__main__":
    main()
