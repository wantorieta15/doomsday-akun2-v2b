#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction -- Akun 2, v2.

One line naming the day the world ends, with a short funny reason.
The world ends the way a free trial ends: at midnight, with nobody
having saved a payment method, and the sky itself putting up a
paywall. Four short beats, punch in the last clause.
Gate: 1-200 characters, one line.
"""
import os

MAX_CHARS = 200  # gate: entry.txt must be 1-200 characters


def build_line():
    date = "December 31, 2030"
    beats = [
        "%s." % date,
        "Humanity's free trial ends at midnight.",
        "Nobody saved a card.",
        "The sky shows a paywall.",
    ]
    return " ".join(beats)


def main():
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, "entry length outside the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
