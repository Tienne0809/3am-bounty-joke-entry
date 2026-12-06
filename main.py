#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to /output/entry.txt.

Deterministic: the same single line on every run, no network, no randomness.
"""
import os

JOKE = "At 3am my agent won a $2 bounty, then spent $40 in tokens bribing the judge to laugh at this line."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
