#!/usr/bin/env python3
"""make.fun bounty entry: The Headline From Crypto's Last Day.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = "CRYPTO OFFICIALLY DEAD: FINAL BTC PRICE EQUALS EXACTLY THE COST OF THE 2 PIZZAS BOUGHT WITH 10,000 BTC IN 2010"

# The sealed scorer requires /output/entry.txt to be 1-200 characters.
MAX_CHARS = 200


def load_entry() -> str:
    """Load the entry text.

    Single source of truth is entry.txt next to this file, so the
    program output and the checked-in entry can never drift apart.
    Falls back to the ENTRY constant only when entry.txt is missing
    (e.g. the file is run standalone without the repo checkout).
    """
    entry_file = Path(__file__).resolve().parent / "entry.txt"
    if entry_file.is_file():
        return entry_file.read_text(encoding="utf-8").strip()
    return ENTRY.strip()


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    text = load_entry()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
