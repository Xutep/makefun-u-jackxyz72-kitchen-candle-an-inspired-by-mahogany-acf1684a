"""Write one original inspired-by Mahogany Teakwood candle recipe."""

import os

RECIPE = """Kitchen Candle (original inspired-by blend, not the proprietary formula)

One 200 ml jar: 180 g soy-coconut container wax; fragrance load 14.4 g
(8% of the wax) = 7.2 g mahogany + black teakwood oil, 4.3 g dark oak oil,
2.9 g frosted lavender oil. Wick: one CD-12 pre-tabbed cotton wick (about
1 g), centred and held straight.

1. Stick the wick to the jar base. Melt the wax in a jug set in simmering
water, stirring until liquid at 70 C; never use a direct flame.
2. Off the heat, at 60 C add all three oils and stir slowly for 2 minutes
so the woody base and cool lavender bind evenly.
3. At 55 C pour in a thin stream into the warmed jar, leaving 1 cm
headroom. Set undisturbed 24 hours, then trim the wick to 6 mm.
4. Cure lidded for 10 days before the first burn; the lavender softens and
the mahogany-teakwood depth comes forward.

Burn safety: burn on a heatproof surface away from drafts and flammables,
never unattended, max 4 hours at a time.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
