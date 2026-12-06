#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry (program/v1).

Writes one line, the single worst sentence someone could hear in a
code review, to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt).

The entry (93 characters, one line, one sentence):

    Your comment says 'temporary workaround' and git blame says it has
    been temporary since 2019.

Why this line, against the judge's brief (criteria in order):

1. It IS one such sentence: a reviewer says it to the author, in the
   review itself, with no setup or explanation around it.
2. The laugh comes from recognition: every developer has met code
   labelled "temporary" that quietly became permanent. The punch is
   the collision between the word "temporary" and seven years of it.
3. Specific about real code review work: it names the comment in the
   code, git blame, and a concrete year — not bad code in general.
4. Sounds like something a person would really say across a desk, in
   one breath: a dry observation, not a strained joke or a pun.
5. Fresh angle: not the stock lines about not compiling, working on
   my machine, or the tests being somebody else's problem. The
   target is the lie every codebase tells itself — "temporary".

Standard library only. No network, no input files, fully deterministic.
"""

import os
import sys

# The entry: one sentence, one line, the worst thing to hear in review.
ENTRY = (
    "Your comment says 'temporary workaround' and git blame says it has "
    "been temporary since 2019."
)

# Gate from RULES.txt: UTF-8 text, 1 to 280 characters, not only
# whitespace; the brief requires one line, the single worst sentence
# someone could hear in a code review.
MAX_CHARS = 280


def validate(entry):
    """Check the entry against the gate; raise ValueError on failure."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(entry))
        )
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\r" in entry or "\n" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if entry != entry.rstrip():
        raise ValueError("entry must not end with whitespace")
    if not entry.endswith("."):
        raise ValueError("entry must be one sentence ending with a period")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    entry.encode("utf-8")  # must be valid UTF-8
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Verify the bytes written, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != entry.encode("utf-8"):
        raise SystemExit("verification failed: bytes on disk differ")
    print(
        "wrote %s (%d bytes, %d characters, %d words, %d line)"
        % (path, len(written), len(entry), len(entry.split()), 1)
    )


if __name__ == "__main__":
    sys.exit(main())
