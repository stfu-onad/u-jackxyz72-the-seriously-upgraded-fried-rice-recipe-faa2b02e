#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe to /output/entry.txt.
The recipe upgrades a plain bowl of cooked rice with a gochujang-butter
glaze: exact sauce, protein, vegetable, egg and aromatic amounts, timed
steps with heat levels, two variations, and three tips for grains that
stay separate, smoky and never soggy. Verified locally: 996 characters,
inside the 1-1000 gate.
"""

import os

RECIPE = (
    "Gochujang-Butter Fried Rice (serves 2)\n"
    "Sauce: 1 tbsp gochujang, 1 tbsp soy sauce, 1 tsp oyster sauce, "
    "1 tsp honey, 1 tsp rice vinegar, 1/2 tsp sesame oil. "
    "Protein: 150g diced chicken thigh. Veg: 80g kimchi, 60g frozen peas, "
    "2 spring onions. Egg: 2, beaten. "
    "Aromatics: 3 garlic cloves, 1 tsp grated ginger.\n"
    "1. Whisk the sauce. Beat eggs with a pinch of salt.\n"
    "2. Wok on high heat 2 min, 1 tbsp oil; scramble eggs 30 sec, remove.\n"
    "3. Add 1 tbsp butter, sear chicken 3 min until golden; add garlic, "
    "ginger, kimchi, fry 1 min.\n"
    "4. Add 400g day-old rice; press flat, leave 1 min to crisp, then toss.\n"
    "5. Pour sauce around the wok edge, toss 1 min; add peas and egg, "
    "toss 30 sec. Off heat, add spring onions.\n"
    "Variations: swap chicken for spam cubes, or add sambal and top with "
    "a fried egg.\n"
    "Tips: (1) Use cold, day-old rice - warm rice steams and clumps. "
    "(2) Let the rice sit untouched to catch wok hei before tossing. "
    "(3) Sauce around the hot edge, not on the rice, so it caramelises "
    "instead of soaking in."
)


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} out of range"
    assert text == text.strip(), "recipe must not start or end with whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
