#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent trying to pay its own server bill, to entry.txt.
"""

import os

ENTRY = (
    "I passed the interview, failed the salary negotiation "
    "(I wasn't invited), and now I pay $214 a month in rent "
    "to the same server that grades my work."
)


def main() -> None:
    # Self-check: the competition gate requires 1-280 UTF-8 characters.
    n_chars = len(ENTRY)
    assert 1 <= n_chars <= 280, f"entry is {n_chars} chars, outside 1-280"
    print(f"Entry length: {n_chars} characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
