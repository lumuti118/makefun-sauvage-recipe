"""Sauvage at Home: One DIY Recipe.

Writes one short DIY perfume recipe to /output/entry.txt.

The recipe is an original inspired-by formula (not the commercial one)
that rebuilds the Dior Sauvage scent at home from its public notes:
Calabrian bergamot on top, Sichuan pepper, lavender and star anise in
the heart, ambroxan and vanilla at the base. It gives measurable
proportions, the mixing order, a 4-week maceration, dilution to a final
12% EDP, and the safety notes a home blender needs (patch test,
flammable alcohol, ventilation, storage).

Python standard library only; no network access. The output is UTF-8
text with no trailing newline, and its length is validated against the
competition gate (1-1000 characters, not only whitespace) before it is
written.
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

# Competition gate: /output/entry.txt must be UTF-8 text of 1-1000
# characters, not only whitespace.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 1000


def validate(text):
    """Raise ValueError unless the text passes the competition gate."""
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise ValueError(
            "entry length %d outside gate %d-%d"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")


def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Post-write check: the file on disk must be byte-identical to TEXT.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT:
        raise ValueError("written entry differs from expected text")
    validate(written)


if __name__ == "__main__":
    main()
