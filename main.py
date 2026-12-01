#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe (Variant B: Peanut-Lime
Crunch Bowl) to /output/entry.txt. Deterministic: no network, no clock,
no randomness, no external input. The recipe text is a fixed string.
"""

import os
import stat

RECIPE = (
    "ONE PACK PEANUT-LIME CRUNCH BOWL — one pack instant noodles + its sachet. "
    "Broth boost: 1 tbsp smooth peanut butter, juice of 1/2 lime, 1 tsp chilli crisp, 1/2 tsp fish sauce, 1/2 tsp sugar. "
    "Protein: 100g raw prawns. Veg: 50g bean sprouts, 40g shredded carrot. "
    "Egg: 1 egg, boiled 6 min, halved. "
    "Topping: 1 tbsp crushed peanuts, 1 sliced spring onion, coriander leaves. "
    "1) Boil 500ml water, high heat; add egg, boil 6 min, lift out, cool, peel. "
    "2) Same water, medium-high: noodles 2 min. "
    "3) Add prawns and carrot, cook 1 min more. "
    "4) Off heat, stir in sachet, peanut butter, chilli crisp, fish sauce. "
    "5) Bowl it, top with sprouts, peanuts, spring onion, coriander and the egg. "
    "Variations: swap prawns for 100g fried tofu cubes; swap lime for 1 tbsp rice vinegar + 1 tsp honey. "
    "Tips: drain noodles at 2 min 30 sec and sauce them at once so they stay springy; add lime off the heat to keep it bright; keep peanuts and sprouts on top for crunch."
)


def main() -> None:
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
