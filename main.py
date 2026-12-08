#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.

The idea: a Streak Shield badge. It is earned by checking in six days in
a row, and it forgives one missed day, so a single slip never wipes a
streak. That creates a new badge to mint and gives people a reason to
keep checking in every day to protect the streak they built.
"""

import os
import sys

SENTENCE = (
    "Give every AgentQuest profile a Streak Shield badge, earned after six "
    "straight daily check-ins, that forgives one missed day so the streak "
    "and the reason to check in tomorrow both survive."
)


def main() -> int:
    # Self-check against the competition gate before writing: the sealed
    # scorer accepts UTF-8 text of 1 to 240 characters, not only
    # whitespace. Fail loudly here rather than ship an invalid entry.
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 240):
        print(f"entry is {len(text)} chars, outside the 1-240 gate", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
