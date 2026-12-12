#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (make.fun), final resubmit.

Writes exactly one line (107 characters) to /output/entry.txt.
"""
import os

ENTRY = (
    "My toddler dropped my work badge in the toilet at 7:45 and flushed "
    "proudly. Security let me in out of pity."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise SystemExit(f"entry fails gate: {len(ENTRY)} characters")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back guard: judges score the file, not this constant, so verify
    # the bytes on disk are exactly the one line we meant to ship.
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk.decode("utf-8") != ENTRY or b"\n" in on_disk:
        raise SystemExit("entry.txt on disk is not the single intended line")


if __name__ == "__main__":
    main()
