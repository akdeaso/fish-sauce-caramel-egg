"""Write the make.fun "One Egg, One Seriously Upgraded Breakfast" entry line.

The line is validated (single line, no control characters, no tabs, no
leading/trailing whitespace, no URLs or hashtags, <= 180 chars), checked
against the approved text (exactly 161 chars, SHA-256 match), and then
written to entry.txt in $MAKEFUN_OUTPUT_DIR (default: /output).
"""
import hashlib
import os
import sys
import unicodedata

ENTRY = (
    "Fry the egg, then splash in 1 tsp fish sauce and a pinch of sugar for the "
    "last 20 seconds: the edges caramelize salty-sweet and sticky, a Vietnamese "
    "caramel egg."
)
MAX_LEN = 180
# Independent fingerprint of the approved line: any edit to ENTRY, even one
# character, changes the length or the hash and stops the build.
EXPECTED_LEN = 161
EXPECTED_SHA256 = "1dae7c43f577c8e9f5b12f276e9361a585e001de34946ceddaf64ae9bb97746b"


def validate(line):
    """Raise SystemExit with a clear message if the line breaks any rule."""
    if not line.strip():
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if "\t" in line:
        raise SystemExit("entry must not contain tabs")
    if any(unicodedata.category(c) == "Cc" for c in line):
        raise SystemExit("entry contains control characters")
    if line != line.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "http" in line.lower():
        raise SystemExit("entry must not contain URLs ('http')")
    if "#" in line:
        raise SystemExit("entry must not contain '#'")
    if len(line) > MAX_LEN:
        raise SystemExit(f"entry is {len(line)} chars, max is {MAX_LEN}")
    if len(line) != EXPECTED_LEN:
        raise SystemExit(
            f"entry is {len(line)} chars, expected exactly {EXPECTED_LEN}"
        )
    if hashlib.sha256(line.encode("utf-8")).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry text does not match the approved line")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)}/{MAX_LEN} chars", file=sys.stderr)


if __name__ == "__main__":
    main()
