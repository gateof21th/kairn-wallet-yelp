#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes the wallet's one-line review to /output/entry.txt, exactly as the
competition gate expects: UTF-8 text, 1-199 characters, one line.

The angle: a classic Yelp review structure in miniature. The star rating
opens it, a triptych of specifics only a wallet would know fills the
middle (a forgotten free trial still billing, loyalty cards for cafes
that no longer exist, a 2 a.m. impulse-buy air fryer), and the standard
reviewer sign-off -- "Will I return?" -- gets the one answer only a
wallet can give. Put-upon, but fond: it lives in his back pocket.
"""

import os

# The review itself. Kept as a single literal so what is judged is
# exactly what is written here -- no generation, no randomness.
REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 I've seen things: a $16.99 'free trial' "
    "in its 11th month, loyalty cards for cafes that closed, an $89 air "
    "fryer at 2 a.m. Will I return? I live in his back pocket."
)

# The gate: 1 to 199 characters, one line, not only white space.
MIN_CHARS = 1
MAX_CHARS = 199


def check_gate(text: str) -> None:
    """Self-check the entry against the competition gate before writing.

    Failing loudly here beats silently emitting an entry the grader
    would reject: length, single-line shape, and non-blank content are
    all verified, and the text must round-trip through UTF-8 unchanged
    (the star glyphs are the one non-ASCII part of the line).
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"review is {len(text)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("review must not be only white space")
    if text != text.strip():
        # Leading/trailing space would burn gate characters for nothing
        # and could read as padding; the line should start and end clean.
        raise ValueError("review must not start or end with white space")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be one line")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("review must survive a UTF-8 round-trip")


def write_entry(text: str, out_dir: str) -> str:
    """Write `text` to <out_dir>/entry.txt as UTF-8; return the path.

    No trailing newline is added, so the file's character count is the
    line's own count -- exactly what the gate measures.
    """
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return out_path


def main() -> None:
    """Check the gate, then write the review to /output/entry.txt."""
    check_gate(REVIEW)

    try:
        out_path = write_entry(REVIEW, "/output")
    except OSError:
        # Local runs outside the grader sandbox may not be able to write
        # to /output; fall back to a local output folder so the entry can
        # still be inspected and counted.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        out_path = write_entry(REVIEW, local_dir)

    print(REVIEW)
    print(f"({len(REVIEW)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
