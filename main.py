#!/usr/bin/env python3
"""Write the funniest gym excuse (one line) to entry.txt.

The competition gate requires /output/entry.txt to hold 1-200 UTF-8
characters, so this script resolves the output directory in the order
MAKEFUN_OUTPUT_DIR, /output, ./output, probing writability at each step.
"""

import os
import sys

LINE = "My smartwatch just congratulated me on hitting my step goal \u2014 turns out the walk from the couch to the fridge counts."


def pick_output_dir():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", "./output"])
    for path in candidates:
        try:
            os.makedirs(path, exist_ok=True)
            probe = os.path.join(path, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main():
    line = LINE.strip()
    if not line or "\n" in line or len(line) > 200:
        sys.exit("entry line failed validation: must be 1-200 chars, one line")
    out_dir = pick_output_dir()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
