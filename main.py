#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes one complete upgraded instant-noodle recipe (one single pack) to
/output/entry.txt. Deterministic: no input, no network, no randomness.
"""

import os

RECIPE = """BROWN-BUTTER MISO-LIME BOWL — 1 pack instant ramen.

BROTH: 500 ml water, 1 tbsp white miso, 1 tsp soy, 1 tsp rice vinegar, 1 tsp chilli crisp, 15 g butter.
PROTEIN: 100 g chicken thigh, sliced thin (or 100 g firm tofu).
VEG: 1 spring onion, 60 g mushrooms, 1 small carrot, sliced.
EGG: 1 egg. TOPPINGS: 1 tsp sesame seeds, 1/2 lime.

1. Boil egg 6.5 min; cool, peel, halve.
2. Melt butter on medium heat 2 min until nutty; stir in miso, soy, chilli crisp 30 sec.
3. Add water; boil. Add noodles and sachet; cook 3 min.
4. Add chicken, mushrooms, carrot; simmer 2 min.
5. Bowl it up; top with egg, onion, sesame, lime juice.

VARIATIONS: (1) Prawn: 8 prawns instead of chicken, plus 1 tsp fish sauce. (2) Veggie: tofu, and whisk 1 tbsp peanut butter into the broth.
TIPS: (1) Brown butter, never burn it — nutty, not dark. (2) Cook noodles in the boosted broth; drain nothing. (3) Lime and onion go in off the heat, so they stay bright and noodles never go soggy."""


def main() -> None:
    # Self-check the gate before writing: UTF-8 text of 1 to 1000 chars.
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate needs 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
