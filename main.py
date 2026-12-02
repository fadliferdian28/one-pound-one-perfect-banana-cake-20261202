#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Pound, One Perfect Banana Cake.

Writes the recipe to entry.txt inside MAKEFUN_OUTPUT_DIR.
Standard library only, deterministic: two runs write identical bytes.
"""

import os
from pathlib import Path

RECIPE = """THE ONE-POUND BANANA CAKE
Oven 350°F (175°C); grease a 10-in tube pan.
1 lb (454 g) each: flour, butter, sugar, eggs (8), very ripe bananas (4, peeled); 2 tsp soda, 1 tsp salt, 2 tsp vanilla.
1. Mash bananas roughly with a fork.
2. Cream butter and sugar 4 min till pale and fluffy.
3. Eggs in one by one, beating well, then banana and vanilla.
4. Fold in sifted flour, soda, salt in thirds.
5. Fill the pan, level, tap once.
6. Bake 55–65 min till deep gold; skewer shows moist crumbs.
7. Rest 15 min in pan, then turn out.
Fine, tender crumb; toffee-banana aroma.
Variations
Chocolate: fold in 150 g dark chocolate, 1 tsp cinnamon.
Streusel: rub 100 g flour, 50 g butter, 50 g brown sugar to crumbs; scatter on top.
Tips
Moist: trust damp crumbs on the skewer; the cake cooks on as it cools.
Even rise: room-temperature ingredients; fold gently, never beat.
Banana: black-spotted fruit, mashed 10 min ahead for deeper flavour.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
