#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

An original inspired-by blend built only from the public note list --
saffron and jasmine on top, amberwood and ambergris in the heart, fir
balsam, cedar, sugar cane, ambroxan and oakmoss in the base. It is not
the commercial formula; the proportions below are a home perfumer's
reading of those notes, sized so a first-time blender can mix a 10 ml
bottle with a dropper and a small scale.

The recipe is kept as data -- a drop table plus ordered steps -- and
rendered into the entry text, so the proportions can be tuned without
rewriting prose. Gate: /output/entry.txt, UTF-8, 1-1000 characters.
"""

import os
from pathlib import Path

# Concentrate, in drops of 10% dilutions in perfumer's alcohol.
# Ambroxan carries both the ambergris heart and the base note; the
# amberwood is an Iso E Super-style woody-amber material, named in the
# entry text so a buyer knows what to order. Saffron sits at 9 drops:
# at 8 the opening read as generic amber, and the saffron-amberwood-
# balsam spine is what makes this scent recognisable.
DROPS = [
    ("ambroxan (ambergris glow)", 30),
    ("amberwood (Iso E Super-style)", 25),
    ("saffron", 9),
    ("jasmine", 6),
    ("fir balsam", 5),
    ("cedarwood", 4),
    ("oakmoss", 2),
]

SWEETENER = "0.05 g ethyl maltol (sugar-cane sweetness) in 2 ml warm perfumer's alcohol"

STEPS = [
    "Buy 10% dilutions from a fragrance supplier; ethyl maltol is crystals.",
    "Add drops to a glass vial in the order listed, base-heavy first, "
    "saffron and jasmine last so the top stays bright.",
    "Stir in the ethyl maltol solution, cap, rest 48 hours.",
    "Dilute 2 ml concentrate with 8 ml perfumer's alcohol in a dark "
    "glass spray bottle: a wearable 20% parfum.",
    "Macerate 3-4 weeks cool and dark, shaking weekly, until the "
    "alcohol sting is gone and saffron turns to warm amber.",
    "Patch-test; wear 1-2 sprays on pulse points, unrubbed. Store "
    "upright, dark and cool; use within a year. Too sweet? Halve the "
    "ethyl maltol; too flat? Add 5 drops ambroxan.",
]


def render_recipe() -> str:
    """Assemble the entry text from the drop table and the steps."""
    lines = [
        "Baccarat Rouge 540 at home (original inspired-by blend from "
        "public notes, not the commercial formula).",
        "Concentrate, drops of 10% dilutions: "
        + ", ".join(f"{name} {count}" for name, count in DROPS)
        + f"; plus {SWEETENER}.",
    ]
    lines.extend(f"{i}. {step}" for i, step in enumerate(STEPS, start=1))
    return "\n".join(lines)


def main() -> None:
    text = render_recipe()
    if not text.strip() or not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe is {len(text)} characters; gate allows 1-1000")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
