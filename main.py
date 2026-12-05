#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun one-liner entry.

Writes exactly one line (max 140 characters) to $OUTPUT_DIR/entry.txt
(default /output). Stdlib only; no network, no dependencies.

The line: an autocorrect that holds a grudge over a single Undo and takes
its revenge at the worst possible moment — when the thumb touches Send.
"""
import os

LINE = "You hit Undo on me once. Now I wait for your thumb to touch Send, then I turn 'Best' into 'Babe.'"


def main():
    # Gate: the bounty requires 1-140 characters of UTF-8 text, not only
    # whitespace. This line is 97 characters; assert so a typo can never
    # silently ship an over-long or empty entry.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
