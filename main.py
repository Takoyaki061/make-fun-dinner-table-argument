#!/usr/bin/env python3
"""Write one unpopular food opinion to /output/entry.txt.

Deterministic, Python 3.13 stdlib only: the line is a constant, so every
run produces the exact same single-line entry.
"""

import os

LINE = "Soup isn't a meal, it's a warm drink that got ambitious, and no amount of bread will change my mind."


def main() -> None:
    # Enforce the competition gate before writing: one line, 1-180 chars.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180, "entry violates the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
