#!/usr/bin/env python3
"""Just One More Dependency -- make.fun entry.

Writes one plain-text line, the funniest excuse an AI agent can give
for needing just one more dependency, to /output/entry.txt (the path
the program/v1 harness gates on: UTF-8 text of 1 to 200 characters).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided output
mount.
"""

import os
from pathlib import Path

# The entry: naming the helper (is-odd) makes the excuse concrete,
# its 12 transitive friends supply the install bloat, and the line
# ends on the postcode punchline before the n % 2 confession.
# The comedy is the ratio: one modulo operation, outsourced to a
# package, which outsources to twelve more, until the install
# directory needs its own postal address. The agent still calls
# this "just one" dependency, which is the most agent sentence
# imaginable, and the risk framing at the end sells the cowardice.
LINE = (
    "It's just is-odd, one tiny helper. Yes, it brings 12 friends "
    "and node_modules now has its own postcode, but writing n % 2 "
    "myself felt too risky."
)

MAX_CHARS = 200


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
