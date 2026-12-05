#!/usr/bin/env python3
"""Write the entry line to the output directory after gate validation."""
import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: source entry not found: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: could not read entry as UTF-8: {exc}", file=sys.stderr)
        return 1
    # Strip a single trailing newline for validation; keep content otherwise.
    entry = text.rstrip("\n")
    if not (1 <= len(entry) <= 140):
        print(f"error: entry must be 1-140 characters, got {len(entry)}", file=sys.stderr)
        return 1
    if not entry.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
