#!/usr/bin/env python3
"""Typing Dots, Then Nothing — one line, written deterministically.

The joke is the overreaction: the dots disappeared, but the narrator had
already left the family arisan (rotating savings) group chat and rehearsed
an excuse for a scolding that was never sent.
"""

import os

LINE = "Those dots vanished, but I'd already left the family arisan chat, excuse ready: 'Sorry, my phone reset itself.'"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
