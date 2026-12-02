#!/usr/bin/env python3
"""One-Pound Banana Cake - make.fun entry.

Writes a single classic banana cake recipe (1..1000 UTF-8 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), validates it,
and prints one summary line.
"""

import os
import sys

RECIPE = """ONE-POUND BANANA CAKE (roasted banana + brown butter)
454 g each: plain flour, unsalted butter, caster sugar, very ripe bananas (4), eggs (9).
1 Heat oven 170C/325F; butter and line a 23 cm loaf tin.
2 Roast bananas, skins on, 15 min till black and syrupy; mash - this doubles sweetness.
3 Melt 150 g butter till nutty amber; cool 10 min. Beat with sugar 3 min till pale.
4 Whisk in the 9 eggs one by one; stir in the banana and 5 g vanilla.
5 Fold in flour, 8 g bicarb, 5 g salt; twelve strokes only, stop when no streaks show.
6 Bake 60-70 min till a skewer shows moist crumbs; top springs back.
7 Rest 15 min in tin, turn out. Crumb moist 3 days; banana sings.
VARIATIONS: 1) Espresso-walnut: fold in 80 g toasted walnuts with 2 tsp espresso. 2) Salted-honey: brush 30 g honey with flaky salt over the hot loaf.
TIPS: 1) Only black-speckled bananas carry the flavour. 2) Weigh the flour exactly; 20 g extra dries the crumb. 3) Stop at twelve strokes - gluten is the enemy of moist."""


def main() -> int:
    length = len(RECIPE)
    if not 1 <= length <= 1000 or not RECIPE.strip():
        sys.stderr.write(
            "error: recipe is %d characters (must be 1..1000)\n" % length
        )
        return 2

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)

    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    if not text or not (1 <= len(text) <= 1000):
        sys.stderr.write("error: written file failed validation\n")
        return 2

    print("entry.txt %d characters -> %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
