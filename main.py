"""Printer excuse entry: writes one line to /output/entry.txt."""

import os

# The jam is personal: bargain toner, a kicked tray and a toaster
# insult, timed to "irreconcilable", married punchline last.
ENTRY = (
    "I jammed your divorce papers at 'irreconcilable' because you "
    "fed me bargain toner, kicked my tray, and called me "
    "'basically a toaster' — enjoy being married."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
