#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (make.fun).

Writes exactly one line (116 characters) to /output/entry.txt.
"""
import os

ENTRY = (
    "My Uber driver took a wrong turn at 7:40, drove 12 miles past "
    "my office, and billed my boss $38 for the scenic tour."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Gate read-back: the bounty only scores entries of 1-120 characters,
    # so refuse to write anything outside the gate instead of shipping it.
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise SystemExit(f"entry fails gate: {len(ENTRY)} characters")
    # No trailing newline: entry.txt is exactly 116 characters, one line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"


if __name__ == "__main__":
    main()
