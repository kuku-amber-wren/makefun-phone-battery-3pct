"""Entry for What Your Phone Battery Really Thinks of You Wins.

Revised draft: replaced the generic filming complaint with one
specific, recognisable choice — filming a sunset for 40 minutes,
then watching the video indoors instead of looking up. The battery
now sounds like a deadpan witness, not a complainer.
Gate: one line, 25 words or fewer. Writes /output/entry.txt.
"""

import os

MAX_WORDS = 25
ENTRY = (
    "I'm at 3% because you filmed a sunset for 40 minutes, "
    "then watched it indoors instead of looking up."
)


def build_entry() -> str:
    return ENTRY


def check_entry(entry: str) -> None:
    assert "\n" not in entry
    assert 0 < len(entry.split()) <= MAX_WORDS


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry.split())} words: {entry}")


if __name__ == "__main__":
    main()
