"""Sicilian Dawn: a short DIY perfume recipe inspired by Coco Mademoiselle.

Writes the recipe text to /output/entry.txt (the path the scorer reads).
Deterministic: the same text on every run, no randomness, no clock, no network.
"""

import os

RECIPE = """Sicilian Dawn — Coco Mademoiselle-inspired spray (10 ml)

Need: 10 ml spray bottle, funnel, 8 ml perfumer's alcohol (or 190-proof vodka), 1 ml distilled water, dropper, the oils below.

The twist: split the citrus — half now, half after a night's rest, so the sparkle survives instead of sinking into the base.

1. Base: patchouli 6 drops, vetiver 2, vanilla 5, white musk 6. Swirl.
2. Heart: May rose 6, jasmine 5, lychee 3. Swirl.
3. Top, first half: Sicilian (sweet) orange 5, sun-safe bergamot 4.
4. Add alcohol, then water. Cap; shake 20 seconds.
5. Rest overnight somewhere dark. Add orange 5 + bergamot 4, shake, rest 1 day.

Patch-test, then one spray on the wrist: bright orange-bergamot over rose, jasmine and lychee, settling into patchouli, vetiver, vanilla and clean white musk."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
