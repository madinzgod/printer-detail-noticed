"""Printer excuse entry: writes one line to /output/entry.txt."""

import os

# The jam is personal: a petty grudge over a slapped paper tray,
# timed to the word "forever", punchline saved for the back half.
ENTRY = (
    "I jammed your wedding vows at 'forever' because you slapped my "
    "paper tray twice and called me 'the office mule' — the best man "
    "is improvising now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
