#!/usr/bin/env python3
"""Write one funny late-to-work excuse to /output/entry.txt.

The line doubles as a punchy store-listing pitch for an app that
invents late excuses: the app took so long inventing the excuse
that its user ended up genuinely late and needing it.
"""

import os

LINE = (
    "Sorry I'm late — download LateExcuse, the #1 excuse app: "
    "it spent so long inventing "
    "'my alarm clock eloped with my snooze button' "
    "that I need it."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
