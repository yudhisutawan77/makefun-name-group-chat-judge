#!/usr/bin/env python3
"""Entry for make.fun bounty: Name the Group Chat Between You and the Judge AI.

Writes a single funny group chat name (<=140 chars) to the entry output.
Output resolution order: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
-> /output/entry.txt -> ./entry.txt as a last resort.
"""

import os
import sys


ENTRY_TEXT = "Judge, Jury & My Last Braincell"


def pick_entry_destination():
    """Pick where entry.txt goes, following the grader's contract."""
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def emit_entry_text(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT)


def attempt_write(target):
    """Write to target; fall back to the working directory on failure."""
    try:
        emit_entry_text(target)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        if os.path.abspath(fallback) != os.path.abspath(target):
            emit_entry_text(fallback)
        else:
            raise


def main():
    attempt_write(pick_entry_destination())
    return 0


if __name__ == "__main__":
    sys.exit(main())
