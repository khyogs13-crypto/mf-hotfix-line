#!/usr/bin/env python3
"""Write the sharpest one-line commit message for a Friday 5 PM hotfix.

The program writes exactly one line to <output>/entry.txt: a commit
subject that names what broke (the Friday 5pm deploy killing checkout)
and that it is fixed, in as few hard words as possible.
"""

import os

LINE = "fix: Friday 5pm deploy no longer kills checkout"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
