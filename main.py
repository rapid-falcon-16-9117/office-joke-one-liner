#!/usr/bin/env python3
"""Write the one-line office joke entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "I nodded through a 47-minute meeting about a project I'd never heard of, then my manager assigned me to lead it."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(
            f"entry line is {len(LINE)} characters; must be 1-200"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
