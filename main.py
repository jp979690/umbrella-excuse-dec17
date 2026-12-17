#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain."""
import os

TEXT = "Sorry I vanished — the wind offered me a better deal: one free flight over the rooftops, no wet socks, and I have wanted to see where all the lost umbrellas go since 2019."

assert len(TEXT) + 1 <= 260
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
