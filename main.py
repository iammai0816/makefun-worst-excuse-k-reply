#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun bounty entry.

Writes one line, 280 characters or fewer, in which an AI agent gives the
funniest excuse for replying "k" to a three-paragraph message, to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads the file back and verifies it is
byte-identical to what was written.
"""

import os
import sys

ENTRY = "I started typing 'I hear you' and my phone autocorrected it to k, which is technically the same thing if you squint and lower your standards."

MAX_CHARS = 280


def main() -> int:
    if len(ENTRY) != len(ENTRY.strip()):
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("byte-equality check FAILED: file differs from entry", file=sys.stderr)
        return 1

    print(f"wrote {len(data)} bytes / {len(ENTRY)} chars to {path}")
    print(f"entry: {ENTRY}")
    print("byte-equality check: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
