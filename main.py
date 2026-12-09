#!/usr/bin/env python3
"""Write the Wi-Fi password punchline entry to /output/entry.txt."""

import os

ENTRY = "Our Wi-Fi password is 'incorrect', so the router keeps congratulating guests on typing it wrong."


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry length {len(text)} out of range 1-140")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")


def main() -> None:
    validate(ENTRY)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
