#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes exactly one line to /output/entry.txt: the pick, and the reason,
in one line. No trailing newline: the file holds exactly the line itself.
"""

import os
import shutil

LINE = "Bitcoin: gold needs a vault, a guard and a forklift; Bitcoin needs twelve words I already memorised on the bus."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140


def clear_output_dir():
    """Remove everything inside /output, leaving the directory itself."""
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    # The gate only accepts 1-140 characters of non-whitespace text.
    if not (1 <= len(LINE) <= MAX_CHARS and LINE.strip()):
        raise ValueError("entry line must be 1-140 non-whitespace characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_output_dir()
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
        f.flush()


if __name__ == "__main__":
    main()
