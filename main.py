#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single one-line excuse to /output/entry.txt.
The line is baked in as a constant: the sandbox has no network,
so nothing is fetched at run time.
"""

import os

ENTRY = "Sorry I'm late \u2014 I got stuck behind a hearse and it felt rude to overtake, so I followed it all the way to the cemetery out of respect."


def validate(line):
    """The gate: UTF-8 text, 1 to 200 characters, exactly one line."""
    if not line or line.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 200:
        raise ValueError("entry must be at most 200 characters")
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Clear only the contents of the output directory; never delete
    # the directory itself, because the grader creates it.
    for name in os.listdir(out_dir):
        item = os.path.join(out_dir, name)
        if os.path.isfile(item):
            os.remove(item)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
