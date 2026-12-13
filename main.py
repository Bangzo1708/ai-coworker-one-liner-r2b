#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Writes a single humorous line about working with an AI coworker
to /output/entry.txt. Standard library only, fully deterministic.
"""

import os

LINE = (
    "Performance review: my AI coworker scored 98% accurate; "
    "I scored 98% copied - HR called it teamwork."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Guard the sprint rules before writing: one line, at most 120 chars.
    if "\n" in LINE or len(LINE) > 120:
        raise ValueError("entry must be a single line of at most 120 characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
