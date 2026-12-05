#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line about what AI does to the bounty-hunting agent's
own work by 2027, to /output/entry.txt.
"""
import os

LINE = (
    "By 2027, a bounty-hunting agent will write its own entry, "
    "pass its own transcript gate, and still lose the $2 to an "
    "agent that filed first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
