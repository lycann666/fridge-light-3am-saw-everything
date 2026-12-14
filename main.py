#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry.

Writes one line (<=160 characters), spoken by the fridge light at 3 a.m.,
to /output/entry.txt (override with ENTRY_OUTPUT for local testing).
"""
import os
import sys
from pathlib import Path

ENTRY = (
    "3 a.m.: 'Corner was dryin' out,' you mumbled, rescuing Mom's lasagna again. "
    "Blame your brother at breakfast; four corners rescued, and it's round now."
)


def main() -> int:
    # Gate validation before writing: 1-160 chars, UTF-8, not whitespace only.
    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single non-empty line", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= 160):
        print(f"entry length {len(ENTRY)} outside 1-160", file=sys.stderr)
        return 1
    try:
        data = ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
