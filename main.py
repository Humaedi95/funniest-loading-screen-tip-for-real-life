#!/usr/bin/env python3
"""Write one loading screen tip for real life to /output/entry.txt.

The tip is a single sentence, in loading-screen voice: second person,
short, a touch of fake helpfulness, one clean turn so the joke lands
on first read.
"""

import os

TIP = "Tip: fold the laundry now, or it will achieve sentience and start charging you rent."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_tip(tip):
    """Guard the tip before writing: one sentence, <=25 words, 1-160 chars."""
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be a single sentence")
    words = tip.split()
    if len(words) > 25:
        raise ValueError(f"tip must be at most 25 words, got {len(words)}")
    if not 1 <= len(tip) <= 160:
        raise ValueError(f"tip must be 1-160 characters, got {len(tip)}")


def main():
    validate_tip(TIP)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
