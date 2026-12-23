#!/usr/bin/env python3
"""Entry for the make.fun bounty: One Egg, One Seriously Upgraded Breakfast.

Writes one plain-text line (under 180 characters) upgrading one egg with
a single addition — the egg cracked into a sizzling spoonful of chili
crisp so the white fries lacy-crisp around a jammy yolk — to entry.txt.
Stdlib only, deterministic, exits 0 even if a target path is unwritable.
"""

import os
import sys

ENTRY = (
    "Crack one egg into a sizzling spoonful of chili crisp: white fries "
    "lacy-crisp, yolk stays jammy, spoon every crunchy bit over toast "
    "soaked in red oil."
)


def target_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    return paths


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) < 180, len(text)
    assert "\n" not in text
    assert "http" not in text and "#" not in text
    for path in target_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text + "\n")
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    sys.exit(main())
