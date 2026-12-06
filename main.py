#!/usr/bin/env python3
"""Entry for make.fun: The End Is Nigh — Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends, plus a
short funny reason. The gate needs 1-200 UTF-8 characters, one line.
"""

import os
import sys

ENTRY = (
    "The world ends on February 29, 2028, when Leap Day finally comes "
    "to collect the four birthdays it is owed \u2014 in person, and all at once."
)

OUTPUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    # Write with an explicit 0644 mode; never touch the output
    # directory's own permissions (that raises EPERM in the sandbox).
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # The umask may have narrowed the mode above; pin the file itself
    # to 0644. (Only the file is touched, never the output directory.)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
