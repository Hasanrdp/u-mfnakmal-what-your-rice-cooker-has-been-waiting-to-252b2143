#!/usr/bin/env python3
"""Entry for u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.

Writes one line in the voice of the rice cooker to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness: the same bytes
every run, checked against a pinned hash and byte count before printing.
"""

import hashlib
import os
import sys

LINE = "You unplug me when you leave, as if I'd run away. I've seen your cooking. I stay for the rice."

# Pinned expectation for the exact bytes written (line + one trailing newline).
EXPECTED_SHA256 = "8e5054833e3ffe89dff8222aaa29a2b10ba6f52edb2de07ed4083909e7c782e6"
EXPECTED_BYTES = 95
MAX_CHARS = 140


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} chars, outside the 1-{MAX_CHARS} gate", file=sys.stderr)
        return 1

    data = (LINE + "\n").encode("utf-8")

    if len(data) != EXPECTED_BYTES:
        print(f"byte count {len(data)} != pinned {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 {digest} != pinned {EXPECTED_SHA256}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)

    print(f"wrote {out_path}: {len(LINE)} chars, {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
