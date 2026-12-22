"""Printer's one-line excuse for jamming again.

Voice: the machine itself, first person, holding a specific grudge.
Structure: petty concrete detail up front (toner shaken like a maraca),
the jam placed exactly on the résumé's own claim, punchline callback
in the back half ("detail noticed").
"""

import os

LINE = (
    "I jammed your résumé right at 'team player' because you shook "
    "my toner like a maraca, then wrote 'detail-oriented' — detail noticed."
)


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
