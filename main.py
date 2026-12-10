"""Sauvage at Home: One DIY Recipe.

Writes the DIY perfume recipe to /output/entry.txt.
Python standard library only; no network access.
"""

import os

TEXT = (
    "Sauvage at Home \u2014 an inspired-by formula, not the commercial one. "
    "Final 100 ml at 12% EDP: 88 ml perfumer's alcohol 96% + 12 ml concentrate. "
    "Concentrate: bergamot 3.0 ml, Sichuan pepper CO2 0.6 ml, lavender 2.2 ml, "
    "star anise 0.5 ml, ambroxan 1.8 ml, vanilla absolute 1.5 ml, Iso E Super 2.4 ml. "
    "Method: pour the alcohol first, add in order bergamot, pepper, lavender, anise, "
    "ambroxan, vanilla, Iso E Super; stir and seal in amber glass. "
    "Macerate 4 weeks in a cool, dark place, shaking weekly; chill-filter, "
    "then dilute to 12% with alcohol. "
    "Safety: patch-test on skin 24 hours before wearing; alcohol is flammable "
    "\u2014 no open flame, ventilate well, store away from heat and children."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
