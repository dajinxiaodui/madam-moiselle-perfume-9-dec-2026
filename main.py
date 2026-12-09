#!/usr/bin/env python3
"""Madam Moiselle perfume — DIY "inspired by" recipe generator.

Builds one short at-home recipe from the fragrance's public notes and writes
it to /output/entry.txt (the make.fun entrypoint contract: 1-280 UTF-8 chars).

Reasoning behind the recipe
----------------------------
* The commercial formula is proprietary, so this is an original recreation
  from the published note pyramid only.
* Proportions follow the pyramid's weight: bright citrus top notes lead,
  the floral heart carries the middle, and the resinous base anchors the
  blend. Two drops for the loudest notes (orange, mandarin, bergamot,
  Turkish rose, jasmine), one drop for the supporting notes, in 10 ml of
  perfumer's alcohol — a standard ~20% parfum-strength dilution.
* Maceration: 4 weeks resting with a daily shake lets the resins (tonka,
  opoponax, vanilla) marry the citrus; filtering then removes sediment.
* Safety: alcohol is flammable and essential oils can sensitise skin, so
  the recipe ends with a patch test and a flammability warning.
"""

import os
import sys

# Public note pyramid for Madam Moiselle, with drops per 10 ml carrier.
# Top: sparkling citrus opening. Heart: the floral core. Base: warm fixatives.
NOTES = {
    "T": [("orange", 2), ("mandarin", 2), ("bergamot", 2),
          ("orange blossom", 1)],
    "H": [("Turkish rose", 2), ("jasmine", 2), ("ylang ylang", 1),
          ("mimosa", 1)],
    "B": [("patchouli", 1), ("white musk", 1), ("vanilla", 1),
          ("vetiver", 1), ("tonka", 1), ("opoponax", 1)],
}

CARRIER = "10ml alcohol, drops"
MACERATION = "Macerate 4wk, shake daily, filter."
SAFETY = "Patch-test; flammable."

EXPECTED_NOTES = [name for accord in NOTES.values() for name, _ in accord]


def build_recipe() -> str:
    """Assemble the recipe text from the note pyramid."""
    accords = []
    for label, notes in NOTES.items():
        parts = ", ".join(f"{name} {drops}" for name, drops in notes)
        accords.append(f"{label}: {parts}")
    body = ". ".join(accords)
    return (
        f"Madam Moiselle: {CARRIER}. {body}. "
        f"{MACERATION} {SAFETY}"
    )


def main() -> None:
    recipe = build_recipe()

    # Gate: the sealed scorer only accepts 1-280 UTF-8 characters.
    n_chars = len(recipe)
    if not 1 <= n_chars <= 280:
        print(f"ERROR: recipe is {n_chars} chars, must be 1-280", file=sys.stderr)
        sys.exit(1)

    # Fidelity check: every public note must appear by name.
    missing = [n for n in EXPECTED_NOTES if n not in recipe]
    if missing:
        print(f"ERROR: missing notes: {missing}", file=sys.stderr)
        sys.exit(1)

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(recipe)

    print(recipe)
    print(f"[{n_chars} chars, {len(EXPECTED_NOTES)} notes, "
          f"{sum(d for _, notes in NOTES.items() for _, d in notes)} drops total]")


if __name__ == "__main__":
    main()
