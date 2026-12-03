#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: write the winning recipe to entry.txt.

Stdlib only. Deterministic: the same bytes on every run, no network,
no randomness. The recipe is the Best-of-15 winner (C1, The Fridge-Raid
Fry-Up): a 10-minute, one-pan, high-protein breakfast from a basic fridge.
"""

import os

# Protein figure, honest rough estimate: 2 eggs ~12g + 40g oats ~5g +
# 30g cheddar ~8g + 60g spinach ~1g = ~26g per serving.
# Timing: 2 min spinach + 2 min oats + 3 min eggs + 1 min cheese = 8 min
# cooking, plus ~2 min prep = 10 minutes total, one pan.
RECIPE = """THE FRIDGE-RAID FRY-UP — 10 minutes, one pan, 26g protein.
You need: 2 eggs, 40g rolled oats, a handful (60g) frozen spinach, 30g grated cheddar, 1 tsp oil, a pinch of salt, pepper, hot sauce to taste.
1. Heat the oil in a pan on medium. Tip in the spinach and cook 2 minutes until wilted and the water is gone.
2. Stir in the oats and 100ml water. Cook 2 minutes until thick like porridge.
3. Make two wells, crack an egg into each, lid on, 3 minutes until the whites set.
4. Scatter the cheddar, lid on 1 minute until melted.
5. Season, hot sauce, eat straight from the pan.
Protein: ~26g per serving. Washing up: one pan, one spoon."""

GATE_MIN = 1
GATE_MAX = 1000


def main() -> None:
    text = RECIPE.strip()
    size = len(text)
    if not GATE_MIN <= size <= GATE_MAX:
        raise SystemExit(f"entry length {size} outside gate {GATE_MIN}..{GATE_MAX}")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {size} chars to {path}")


if __name__ == "__main__":
    main()
