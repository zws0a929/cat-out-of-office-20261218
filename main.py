#!/usr/bin/env python3
"""Cat's Out-of-Office: one-line make.fun entry.

Writes a single short line to the output path: the auto-reply a cat
sets up while its owner is away on vacation. Pure standard library.
"""

import os
import sys

# The entry line. Deadpan, specific, and unmistakably feline:
# asleep on the keyboard, ignoring the inbox, property damage done,
# and only the food bowl counts as urgent business.
LINE = (
    "Out of office: my human is on vacation and I'm in charge — "
    "asleep on the keyboard, ignoring you, your mug's on the floor. "
    "Bowl refills remain urgent."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def output_path():
    """Return argv[1] when given, otherwise the default output path."""
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    return DEFAULT_OUTPUT


def main():
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
