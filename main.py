#!/usr/bin/env python3
"""Every dev's nightmare, in one sentence: a Friday 5 PM merge, a 'one-line change', and a production database that never forgets.
"""
import os

# The entry, exactly as submitted.
LINE = (
    "He merged on Friday at 5 PM, said 'it's just a one-line change,' "
    "and the production database has been screaming his name ever since."
)

LIMIT = 200  # the entry may not exceed 200 characters


def main() -> None:
    line = LINE.strip()
    assert len(line) <= LIMIT, f"entry is {len(line)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
