#!/usr/bin/env python3
"""The classic dev nightmare: a Friday 5 PM merge, 'just a one-line change', and a production database that never forgets.
"""
import os

LINE = "He merged on Friday at 5 PM, said 'it's just a one-line change,' and the production database has been screaming his name ever since."

LIMIT = 200  # the competition caps the entry at 200 characters


def main() -> None:
    line = LINE.strip()
    assert len(line) <= LIMIT, f"entry is {len(line)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
