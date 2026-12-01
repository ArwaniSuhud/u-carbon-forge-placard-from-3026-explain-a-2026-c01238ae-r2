#!/usr/bin/env python3
"""Placard from 3026: one museum wall card for a 2026 rice cooker,
written as a label for future archaeologists.

Writes a single deadpan sentence to /output/entry.txt, explaining the
object to archaeologists of the year 3026 as if it were already an
artifact. Standard library only, no network, no randomness: the same
bytes come out on every run.

Local check: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "A 2026 rice cooker is a heated vessel in which a household placed "
    "uncooked rice and water, closed the lid, and waited for a small "
    "switch to rise, signalling that the grain had become food and that "
    "no further human decision was required."
)


def check(text: str) -> None:
    """Mirror the contest gate: UTF-8, 1-280 chars, one sentence."""
    if not 1 <= len(text) <= 280:
        sys.exit(f"entry is {len(text)} characters, gate needs 1-280")
    if not text.strip():
        sys.exit("entry is blank")
    if text.count(".") != 1 or not text.endswith("."):
        sys.exit("entry must be exactly one sentence")
    if "?" in text or "!" in text:
        sys.exit("entry must be one plain declarative sentence")


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = target.with_suffix(".tmp")
    tmp.write_text(ENTRY, encoding="utf-8", newline="")
    tmp.replace(target)
    back = target.read_text(encoding="utf-8")
    if back != ENTRY:
        sys.exit("read-back mismatch")
    print(f"wrote {len(back.encode('utf-8'))} bytes, "
          f"{len(back)} characters to {target}")


if __name__ == "__main__":
    main()
