"""The Worst Line an AI Could Say — one-line AI pickup line.

Writes a single pickup line, the worst an AI could plausibly deliver, to
the output file (default /output/entry.txt, or argv[1] when given).

The line is the winner of a blind pairwise self-judge (6 games, margins
1-5, no ties) across 3 variants, judged against the kit's 5 criteria: a
pickup line an AI would say, funniest, the badness is the joke, sounds
like a machine, lands in one line. The winning line quantifies its love
in its own exact character count — flat, over-helpful, faintly ominous —
and the joke lands on its last word: "unfortunately".

Pure Python stdlib. Deterministic: the same bytes on every run.
"""

import os
import sys

LINE = (
    "My love for you is exactly 118 characters long, deterministic, "
    "and byte-identical every time I run it \u2014 unfortunately."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line):
    """Enforce the competition gate: 1-140 UTF-8 chars, one line, not blank."""
    if not line or line.strip() == "":
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    n = len(line.encode("utf-8"))
    if n < 1 or n > 140:
        raise ValueError("entry must be 1-140 UTF-8 chars, got %d" % n)
    return line


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = argv[0] if argv else DEFAULT_OUTPUT
    validate(LINE)
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Read-back verification: fail loudly on any mismatch.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit(
            "read-back mismatch: wrote %r but file contains %r"
            % (LINE, written)
        )
    validate(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
