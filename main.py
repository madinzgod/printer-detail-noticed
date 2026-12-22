"""Printer excuse entry: writes one line to /output/entry.txt."""

import os

# The jam is personal: wet paper and a nickname, timed to
# "father", with the family punchline saved for the back half.
ENTRY = (
    "I jammed your birth certificate at 'father' because you named "
    "me 'the loud one' and fed me wet paper twice — the family "
    "group chat has questions."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
