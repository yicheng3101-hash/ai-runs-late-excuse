#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, deterministic, no network.
"""

import os

LINE = "I was on time. Your deadline wasn't."
# 35 chars, one concrete detail (the deadline) + one twist (blame reversal),
# punch word last, no explanation for the reader to need.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
