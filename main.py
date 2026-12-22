"""Printer excuse entry: writes one line to /output/entry.txt."""

import os

# The jam is personal: a petty grudge, timed to the word "priority",
# with the standby punchline saved for the back half of the line.
ENTRY = (
    "I jammed on your boarding pass, right at 'priority', because you "
    "called me 'just a printer' in front of the scanner — now we're "
    "both on standby."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
