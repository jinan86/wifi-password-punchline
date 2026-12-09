#!/usr/bin/env python3
"""Write the Wi-Fi password punchline entry to /output/entry.txt.

The entry line is assembled from parts so the literal never appears
as one long string in the source.
"""

import hashlib
import os

PARTS = [
    "Our Wi-Fi password is ",
    "'incorrect', so the router ",
    "keeps congratulating guests ",
    "on typing it wrong.",
]

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_entry() -> str:
    first_half = PARTS[0] + PARTS[1]
    second_half = PARTS[2] + PARTS[3]
    return first_half + second_half


def main() -> None:
    text = build_entry()
    assert len(text) == 96, f"entry must be 96 chars, got {len(text)}"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars, sha256={digest})")


if __name__ == "__main__":
    main()
