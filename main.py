#!/usr/bin/env python3
"""Typing Dots, Then Nothing — one line, written deterministically.

The joke is the overreaction: the dots disappeared, but the narrator had
already left the family arisan (rotating savings) group chat and rehearsed
an excuse for a scolding that was never sent.

Mechanism, beat by beat: (1) the typing dots appear, promising a message,
then vanish, so the narrator imagines the worst unsent draft; (2) panic
outruns evidence and the narrator leaves the family arisan chat — a group
tied to real money and relatives who will notice the exit immediately,
which makes the escape costlier than whatever was being typed; (3) the
rehearsed excuse, "Sorry, my phone reset itself," is the believable
personal detail: a small, unverifiable tech glitch that explains leaving
without admitting fear. Nothing was ever sent, yet the narrator now has a
real problem to explain away.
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
