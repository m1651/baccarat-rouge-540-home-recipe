#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes an original inspired-by DIY recipe (built from the scent's public
notes) to /output/entry.txt. Stdlib only, no network.
"""

import os
import sys

RECIPE = """BR540 at home — an inspired-by blend, not the original formula.

Makes 10 mL eau de parfum (20%). From a perfumery supplier (Perfumer's Apprentice, Eden Botanicals): saffron CO2, jasmine absolute, amberwood, ambergris tincture, fir balsam, cedarwood, sugar-cane accord, ambroxan 10% in DPG, oakmoss absolute, perfumer's alcohol, a 10 mL amber bottle.

Mix the 2 mL concentrate (40 drops), base first: cedarwood 6, fir balsam 5, oakmoss 2, ambroxan 3, sugar cane 3. Heart: amberwood 8, ambergris 3. Top last: jasmine 6, saffron 4. Swirl after each addition.

Dilute: add 8 mL perfumer's alcohol (2 + 8 = 10 mL at 20%).

Macerate 3 weeks in a cool dark place, shaking twice a week. Strain if cloudy; rest 2 days.

Wear: 2 sprays on pulse points, never rub. Patch-test first; oakmoss sensitises. Store upright in the dark; use within 12 months. Ready when a paper strip smells rounded and sweet-woody with no alcohol edge; if harsh, rest another week."""


def main() -> int:
    if not 1 <= len(RECIPE) <= 1000:
        print(
            f"error: recipe is {len(RECIPE)} characters, "
            "must be 1-1000",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"entry.txt written: {len(RECIPE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
