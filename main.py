"""Printer excuse entry: writes one line to /output/entry.txt."""

import os

# The jam is personal: toner shaken like a maraca, timed to
# "effective immediately", employment punchline in the back half.
ENTRY = (
    "I jammed your resignation letter at 'effective immediately' "
    "because you shook my toner like a maraca at the office party "
    "— congratulations, you still work here."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
