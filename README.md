# Sauvage at Home: One DIY Recipe

An inspired-by DIY perfume formula that rebuilds the Dior Sauvage scent
at home from its public notes: Calabrian bergamot on top, Sichuan pepper,
lavender and star anise in the heart, ambroxan and vanilla at the base.

## What it does

`main.py` (Python standard library only, no network) writes one short
recipe — measurable proportions, mixing order, 4-week maceration,
dilution to a final 12% EDP, and safety notes (patch test, flammable
alcohol, ventilation, storage) — to `/output/entry.txt` as UTF-8 text
with no trailing newline.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

make.fun `u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82`.
Gate: `/output/entry.txt` must be UTF-8 text of 1–1000 characters,
not only whitespace. The recipe is 681 characters.

## License

MIT — see `LICENSE`.
