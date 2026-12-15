#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Writes the entry line to the make.fun output directory. The line was
selected from a 31-candidate pool judged against the published brief:
on-subject first, then humor, originality, recognisability, concision.
It keeps the winning pattern: one concrete scene, two people, a named
detail (4:52, dessert), a second beat (logs read aloud), and a closing
reframe (error logs as broken wedding vows).
"""

import os

LINE = (
    "I deployed Friday at 4:52; by dessert my mother-in-law was reading "
    "error logs aloud like they were wedding vows I'd broken."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_line(path):
    """Write the entry line to path and make it world-readable."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main():
    assert 1 <= len(LINE) <= 140, "entry line must fit the 140-char gate"
    path = output_path()
    write_line(path)
    # Best-effort local copy for manual inspection; never required.
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        if os.path.abspath(local) != os.path.abspath(path):
            with open(local, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
