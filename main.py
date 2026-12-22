"""Entry for 'One Egg, One Seriously Upgraded Breakfast'.

Writes one plain-text line to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back
to /output/entry.txt, per the bounty rules). Standard library only.
"""

import os
import sys

ENTRY = (
    "Fry the egg, then splash in 1 tsp fish sauce and a pinch of sugar "
    "for the last 20 seconds: the edges caramelize salty-sweet and "
    "sticky, a Vietnamese caramel egg."
)

MAX_CHARS = 180


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "http" in text or "#" in text:
        raise ValueError("entry must not contain URLs or hashtags")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
