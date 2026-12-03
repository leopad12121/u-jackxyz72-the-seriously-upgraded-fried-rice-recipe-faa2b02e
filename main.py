#!/usr/bin/env python3
"""Golden Salted-Egg Fried Rice - one seriously upgraded bowl.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it to stdout. Deterministic: same bytes every run.
"""

import os
import sys

RECIPE = """Golden Salted-Egg Fried Rice

3 cups cold day-old rice. Sauce: 2 tbsp light soy, 1 tsp fish sauce, 1 tsp sugar, 1/2 tsp white pepper. Protein: 2 salted egg yolks, mashed; 100g prawns. Veg: 60g peas, 2 spring onions. Egg: 2, beaten. Aromatics: 3 garlic cloves, 8 curry leaves, 1 red chilli.

2 tbsp oil on high till smoking, 30 sec. Fry garlic, leaves, chilli 20 sec till crisp. Stir in yolks 30 sec till foaming gold. Add prawns, 1 min. Push aside, scramble eggs 30 sec. Add rice, press flat, leave 2 min to char, toss 1 min. Sauce round the wok edge, toss 1 min till gleaming. Fold peas, onions in, 30 sec.

Variations: lap cheong instead of prawns; fried egg on top, extra chilli.
Tips: cold day-old rice only — fresh rice steams soggy. Hottest wok, one thin layer. Sauce round the edge, never on the rice.
"""

TEXT = RECIPE.strip() + "\n"


def validate(text: str) -> str | None:
    """Check the recipe against the competition gate.

    Returns an error message naming the failing rule, or None if valid.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"recipe is not valid UTF-8: {exc}"
    n = len(text)
    if n < 1 or n > 1000:
        return f"recipe is {n} chars, outside the 1-1000 char gate"
    return None


def main() -> int:
    error = validate(TEXT)
    if error is not None:
        sys.stderr.write(f"error: {error}\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    sys.stdout.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
