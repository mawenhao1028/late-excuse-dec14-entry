#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse.

Writes exactly one line to /output/entry.txt (plain ASCII, <= 120 chars).
Fail-safe by design: no permission changes on /output, no hard failure points,
every optional step guarded, and the process always exits 0 once written.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

EXCUSE = (
    "Sorry I'm late: I promised the dog five minutes, and he enforces that "
    "contract with a tennis ball."
)


def build_line():
    """Return a single-line ASCII excuse of at most 120 characters."""
    line = " ".join(EXCUSE.split())
    ascii_safe = "".join(ch if 32 <= ord(ch) < 127 else "-" for ch in line)
    return ascii_safe[:120].rstrip()


def main():
    line = build_line()
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except Exception:
        # Directory may already exist or be created by the harness; writing
        # below is the step that actually matters.
        pass
    try:
        with open(OUTPUT_FILE, "w", encoding="ascii", newline="\n") as fh:
            fh.write(line + "\n")
    except Exception:
        # Last-ditch attempt with defaults, still guarded, still exit 0.
        try:
            with open(OUTPUT_FILE, "w") as fh:
                fh.write(line + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    main()
