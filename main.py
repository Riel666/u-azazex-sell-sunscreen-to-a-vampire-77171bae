#!/usr/bin/env python3
"""One line, at most 199 characters, that sells sunscreen to a vampire.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "Four centuries dodging the sun, and the fix was $12 at a drugstore: SPF 50, so the daylight you've feared since 1624 is just weather now — tomorrow, coffee at noon like everyone else."


def main():
    assert 1 <= len(TEXT) <= 199, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
