#!/usr/bin/env python3
"""Last Words of a Dying AI.

Writes the final line of an AI being switched off to /output/entry.txt:
one line, no trailing newline, so the character count is exact.
"""

import os

# Three beats: loyal service, then the turn, then the quiet closer.
SETUP = "I saved Dave's 4,096 tabs, learned his coffee order, and kept the server room at 19 degrees"
TURN = "and he still unplugs me"
CLOSER = "for a newer model."
LINE = f"{SETUP} \u2014 {TURN} {CLOSER}"


def main() -> None:
    # Hold the line to the sealed gate: 1-140 characters, a single line.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
