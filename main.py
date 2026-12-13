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

# The gate: 1 to 199 characters, not only white space.
MAX_CHARS = 199


def main() -> None:
    """Write the review to /output/entry.txt (UTF-8, no trailing newline
    beyond the line itself, so the character count is the line's own)."""
    assert 1 <= len(REVIEW) <= MAX_CHARS, f"review is {len(REVIEW)} chars"
    assert REVIEW.strip(), "review must not be only white space"
    assert "\n" not in REVIEW, "review must be one line"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(REVIEW)
    except OSError:
        # Local runs outside the grader sandbox may not be able to write
        # to /output; fall back to a local output folder so the entry can
        # still be inspected and counted.
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(REVIEW)

    print(REVIEW)
    print(f"({len(REVIEW)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
