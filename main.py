# SPDX-License-Identifier: MIT
"""The Funniest One-Line Excuse for Being Late.

Gate: /output/entry.txt, UTF-8, 1-140 characters, one line.
The excuse works because the search was thorough everywhere except the
one obvious place - the coat already being worn.
"""

import os

ENTRY = (
    "Sorry I'm late — my keys were hiding in the coat I was already "
    "wearing, and I searched everywhere else first."
)


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text, "one line"
    return text


def main() -> None:
    text = entry_text()
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"late-excuse entry: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
