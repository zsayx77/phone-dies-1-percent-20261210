#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry.

The program's whole job is to write one funny line about the moment a
phone hits 1% battery to /output/entry.txt, the artifact the house
judge reads. One line, no padding, the punchline lands in one breath.
"""

import os

JOKE = "My phone's been at 1% for twenty minutes. It's not dying, it's enjoying the panic."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
