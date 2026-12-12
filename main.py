#!/usr/bin/env python3
"""Write the one-line 3-ingredient recipe entry to entry.txt."""

import os

LINE = (
    "Chicken thighs, salt, lemon: salt dry skin, start skin-down in "
    "cold pan, render 12 min undisturbed till glass-crisp, lemon "
    "squeeze — crackling, bistro-juicy."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
