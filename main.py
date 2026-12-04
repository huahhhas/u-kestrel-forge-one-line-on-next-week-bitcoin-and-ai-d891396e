"""One-line prediction for the make.fun bounty.

Writes a single sentence predicting what Bitcoin and AI agents do
next week to /output/entry.txt.
"""

import os

LINE = (
    "Next week Bitcoin sets a new all-time high at 3 a.m. while every "
    "AI agent trading it panic-sells in perfect unison, then files a "
    "bug report blaming the other agents."
)


def main():
    text = LINE.strip()
    if not text or len(text) > 280:
        raise ValueError("entry must be 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
