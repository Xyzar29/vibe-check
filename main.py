#!/usr/bin/env python3
"""Vibe Check — one line naming the vibe this codebase gives off.

The line is written verbatim to entry.txt inside the grader's output
directory: a single sentence, 139 characters, no trailing newline, so
the gate counts exactly the line.
"""

import os

LINE = (
    "My codebase is a library shelved by vibes: the entire billing system "
    "lives in a module called misc, and its only comment reads 'good luck'."
)


def main() -> None:
    # The grader mounts its output directory and names it in
    # MAKEFUN_OUTPUT_DIR; /output is the documented default.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
