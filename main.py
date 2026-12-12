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


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
