#!/usr/bin/env python3
"""Typing Dots, Then Nothing — one line, written deterministically.

The joke is the overreaction: three dots appear, then nothing arrives,
but the narrator has already fled the family arisan chat to escape a
scolding that existed only in their own head.

Mechanism, beat by beat: (1) "Three dots, then nothing" sets up the
vanished typing indicator — a message was promised, then withdrawn, so
the narrator imagines the worst unsent draft; (2) panic outruns
evidence and the narrator has already left the family arisan (rotating
savings) group chat, a chat tied to real money and relatives who will
notice the exit immediately, which makes the escape costlier than
whatever was being typed; (3) "the scolding I invented" is the punch:
the threat was never sent, never even written — the narrator authored
the punishment themselves and then ran from it. The arisan detail is
the believable personal anchor: leaving that particular chat is
visible, awkward to undo, and exactly the kind of self-inflicted
consequence a person creates while fleeing an imaginary one.
"""

import os

LINE = "Three dots, then nothing — and I'd already left the family arisan chat before the scolding I invented could arrive."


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
