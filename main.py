#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes one funny sentence giving an excuse for a game studio that delayed
its biggest game again to /output/entry.txt.
Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
"""

import os

ENTRY = "After careful consideration, we are delaying the game because the loading screen achieved sentience and now only loads on Tuesdays."


def main() -> None:
    # Self-check the competition gates before writing: 1-200 chars, not blank,
    # and a single sentence (one terminal period, no sentence breaks inside).
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit(
            f"entry violates the 1-200 char gate: {len(ENTRY)} chars"
        )
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry must not start or end with whitespace")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
