#!/usr/bin/env python3
"""Write this entry's one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).

The line lives in entry.txt beside this file and is embedded below as LINE, so
the program still emits the right bytes if only main.py travels. Output is the
same bytes on every run: one UTF-8 line, no trailing whitespace, LF ending.
"""

import os
import sys

LINE = "I told my boss I was burning out, and he wanted it in a slide deck by Friday."

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def read_line():
    """entry.txt is the source of record; LINE is the fallback copy."""
    try:
        with open(SOURCE, "rb") as fh:
            text = fh.read().decode("utf-8").strip()
    except OSError:
        return LINE
    return text or LINE


def main():
    line = read_line()

    # The gate: UTF-8, 1-200 characters, not only whitespace, one line.
    if not line.strip() or len(line) > 200 or "\n" in line:
        print("entry text fails the gate", file=sys.stderr)
        return 1

    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
