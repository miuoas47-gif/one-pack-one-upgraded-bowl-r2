# SPDX-License-Identifier: MIT
"""One Pack, One Seriously Upgraded Bowl — round 2 entry.

Writes the complete upgraded recipe for a single pack of instant
noodles to /output/entry.txt. Deterministic: the same fixed text is
written on every run, with no input, no network and no randomness.
"""

import os

RECIPE = """CHARRED TOMATO-BUTTER RAMEN

BROTH BOOST: 2 tbsp tomato paste, 1 tbsp butter, 1 tsp gochujang, 1 tsp soy sauce, 1/2 tsp sugar, juice of 1/2 lemon.
PROTEIN: 100 g chicken breast, sliced thin.
VEG: 60 g peas + sweetcorn, 2 spring onions.
EGG: 1 egg. TOPPINGS: 1 tsp chilli crisp, 1 tsp sesame seeds.

1. Boil 500 ml water; cook egg 6.5 min, chill, peel.
2. Melt butter, medium heat; fry paste + 1 garlic clove, crushed, 1 min till dark.
3. Add 400 ml water, seasoning sachet, gochujang, soy, sugar; boil.
4. 1 pack noodles in, 2 min. Add chicken, peas, corn; 2 min more till chicken is white.
5. Off heat, stir in lemon juice; rest 1 min. Serve, egg halved on top, spring onions, chilli crisp, sesame.

VARIATIONS: (1) Veggie: mushrooms + spinach for chicken. (2) Smoky-spicy: lime for lemon, double gochujang.
TIPS: (1) Fry paste till dark — that is the bowl's depth. (2) Noodles out at 4 min; they finish in hot broth, springy not soggy. (3) Lemon off heat, so broth stays bright, butter silky.
"""


def main() -> None:
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
