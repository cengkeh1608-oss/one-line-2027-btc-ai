"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, no network.
"""

import os

LINE = (
    "2027: an AI-assisted quantum demo breaks a toy ECDSA key on camera, "
    "Bitcoin fast-tracks BIP-360, and BTC closes above $78,320 "
    "— wrong on a 2027 close under $59,565."
)


def check(line):
    """Gate self-checks: 1-180 chars, not only whitespace, on-brief."""
    assert 1 <= len(line) <= 180, "line must be 1-180 characters"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line, "line must be a single line"
    for term in ("Bitcoin", "AI", "2027"):
        assert term in line, "line must name %s" % term


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
