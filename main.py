"""The Office One-Liner Open.

Writes one short joke about office life: the daily standup where everybody
reports no blockers, then spends the next hour unblocking each other in the
hallway. Setup earns the twist, and the voice is a real coworker, not a
stock meeting phrase.
"""

import os
import sys

SENTENCE = (
    "Our standup is the only meeting where fifteen people say 'no blockers' "
    "and then spend the next hour unblocking each other in the hallway."
)

# The sealed gate: 1 to 280 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 280


def main() -> int:
    text = SENTENCE.strip()
    if not text:
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: sentence is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if text != SENTENCE:
        print("error: sentence was altered", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: the graded file must be exactly the sentence.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: written file differs from sentence", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {out_path} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
