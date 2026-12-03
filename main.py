#!/usr/bin/env python3
"""Write the v3 banana-cake entry to /output/entry.txt.

Fresh angle for v3: brown-butter banana pound cake. v1 was a plain
classic recipe and v2 was a roasted-banana velvet double-layer cake;
this version browns the butter for a toffee-nutty crumb and adds a
toffee-banana crown variation, a different technique and flavour
profile from both earlier entries.

Standard library only. Deterministic: two runs are byte-identical.
"""

import os
import sys

ENTRY = """Brown-Butter Banana Pound Cake

1 lb (454 g) each: flour, butter, sugar, eggs (~8), very ripe bananas (4, nearly black); plus 2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.

Oven 175°C (350°F); line a 9×5in loaf tin. Brown butter till amber and nutty, 4–5 min; cool. Mash bananas with vanilla. Beat butter and sugar 4 min till pale; add eggs one by one. Fold dry ingredients in two batches, alternating with banana; stop at no flour. Bake 60–70 min till skewer-clean and top springs back. Cool 15 min in tin. Fine, damp crumb, banana toffee-sweet.

Variations: (1) Toffee-banana crown: caramelise 1 sliced banana in brown sugar, lay on top before baking. (2) Spiced walnut: 1 tsp cinnamon, ½ tsp nutmeg, 100 g toasted walnuts.

Tips: (1) Moist crumb: brown butter holds moisture — cool 10 min first. (2) Even rise: room-temp eggs; stop once flour vanishes — overmixing tunnels the crumb. (3) Banana flavour: only black-spotted bananas; yellow ones, roast 175°C, 15 min, till black and syrupy."""


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 1000):
        print(f"entry is {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {out_path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
