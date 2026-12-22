#!/usr/bin/env python3
"""Write the Christmas tree's one-line complaint to /output/entry.txt."""

import os
import stat

# Comic structure: a calm, itemised grievance (ornaments, crooked star,
# dry water bowl) builds sympathy, then a late twist lands the punchline —
# on Christmas morning everyone admires the presents, not the tree.
LINE = (
    "I've held your ornaments, lights, and a star crooked since "
    "December 1st, my water bowl bone-dry — and at 6 a.m. you gather "
    "round to admire... the presents underneath me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
