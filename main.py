#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
/output/entry.txt. Python 3.13, standard library only, no network.
"""

import os

ENTRY = "Start by clearing one small corner, making one call, and telling one person what you're building now."


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"entry must be 1-120 characters, got {len(text)}")
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation anywhere in the line.
    if not text.endswith(".") or text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    if any(ch in text for ch in "!?"):
        raise SystemExit("entry must be exactly one sentence")
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
