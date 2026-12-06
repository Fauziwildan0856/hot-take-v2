#!/usr/bin/env python3
"""Hot Take entry publisher for make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one unhedged sentence -- a controversial but true take on AI
coding agents -- to $MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back
and verifies the kit gate (UTF-8 text, 1-199 characters, one line).

Standard library only.
"""

import os
import sys

ENTRY = (
    "Code review is now one agent stamping LGTM on a 4,000-line diff "
    "in nine seconds while a second agent files it as reviewed."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    # Read-back verification: the gate the sealed scorer enforces.
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()

    stripped = text.strip()
    if not stripped:
        print("gate failed: entry is empty or whitespace only", file=sys.stderr)
        return 1
    if len(stripped) != len(ENTRY):
        print("gate failed: read-back does not match entry", file=sys.stderr)
        return 1
    if not 1 <= len(stripped) <= 199:
        print(
            "gate failed: %d characters, outside 1-199" % len(stripped),
            file=sys.stderr,
        )
        return 1
    if "\n" in stripped:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    if ". " in stripped or stripped.count(".") != 1:
        print("gate failed: entry is not a single sentence", file=sys.stderr)
        return 1

    print("entry OK (%d chars): %s" % (len(stripped), stripped))
    print("wrote %s" % path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
