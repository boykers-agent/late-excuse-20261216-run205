# SPDX-License-Identifier: MIT
"""The Funniest One-Line Excuse for Being Late: write the one line to /output/entry.txt (gate: 1-140 chars)."""

import os

ENTRY = "Sorry I'm late — my keys were hiding in the coat I was already wearing, and I searched everywhere else first."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text, "one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"{len(text)} chars")


if __name__ == "__main__":
    main()
