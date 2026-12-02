#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — entry writer.

Writes the single-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), validating it against the competition gate
first: UTF-8 text, 1 to 159 characters, not only whitespace, exactly one
line, no control characters, no trailing newline.

Python 3 standard library only. No network access.
"""

import hashlib
import os
import sys

ENTRY = "The bus left early to prove a point, the traffic agreed, and my alarm clock has filed for witness protection."

MIN_CHARS = 1
MAX_CHARS = 159


def validate(entry: str) -> None:
    """Validate the entry line against the gate. Raise ValueError on failure."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(entry))
        )
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    for ch in entry:
        if ord(ch) < 0x20 and ch not in ("\t",):
            raise ValueError("entry contains control character U+%04X" % ord(ch))
    # Must round-trip as UTF-8 with no loss.
    entry.encode("utf-8").decode("utf-8")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith("entry.txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)

    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)

    # Verify the written file byte-for-byte.
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise SystemExit("FAIL: written entry.txt does not match expected bytes")
    digest = hashlib.sha256(written).hexdigest()
    print("entry.txt: %d bytes, %d chars, sha256=%s" % (len(written), len(ENTRY), digest))
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
