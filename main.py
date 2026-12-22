#!/usr/bin/env python3
"""Write a short DIY perfume recipe inspired by J'adore's public notes.

Deterministic, standard library only, no network. Writes entry.txt to
$MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os

ENTRY = """Golden Hour — an original inspired-by J'adore blend for one 15 ml bottle
You need fragrance oils (or diluted absolutes), droppers, a small glass bottle, and 10 ml perfumer's alcohol. Amounts below are drops.
Base: musk 6, vanilla 4, cedar 3, blackberry 2.
Heart: jasmine 8, lily-of-the-valley 6, tuberose 5, freesia 4, rose 4, orchid 3, plum 3, violet 2.
Top: pear 5, melon 4, magnolia 4, peach 4, mandarin 4, bergamot 3.
Mixing: Put the base in the bottle first and swirl gently, then add the heart notes one by one. Finish with the top notes, add the alcohol, cap, and roll the bottle between your palms to blend.
Rest it in a dark cupboard for 2 weeks, shaking once a day in week one; the bright fruit softens into creamy white flowers over warm musk.
Patch test: dab a little inside your elbow, wait 24 hours, and do not wear it if the skin itches or reddens.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
