# SPDX-License-Identifier: MIT
"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

One text, at most 1000 characters: a beginner DIY perfume recipe
built only on Black Opium's publicly known notes. The formula is a
clean 50.0 g batch at 20% fragrance: vanilla and black coffee lead,
jasmine and orange blossom form the white-floral heart, pear and
pink pepper sparkle on top, patchouli and cedar ground the base.
Every amount is a multiple of 0.5 g, so a beginner can weigh it on
an ordinary 0.1 g kitchen scale, and the grams sum exactly.
"""

import os

ENTRY = """Midnight Kitchen: Black Opium-inspired perfume, 50g batch (~20% fragrance)
Weigh on a 0.1g scale into a clean dark-glass spray bottle:
Perfumer's alcohol 40.0g
Top: pear accord 1.0g, pink pepper oil 0.5g
Heart: jasmine absolute 1.0g, orange blossom absolute 1.0g
Base: black coffee absolute 2.5g, vanilla absolute 3.0g, patchouli oil 0.5g, cedarwood oil 0.5g
Total 50.0g. Coffee and vanilla lead, white flowers soften, pear and pepper sparkle on top.
Mix: wearing gloves in a ventilated room, add alcohol first, then base, heart, top; cap and shake 1 minute until clear. Label date+ingredients.
Macerate/cure 3 weeks in a cool dark cupboard, shaking daily in week 1, then weekly. Rest 3 days; if cloudy, filter through a coffee filter into a clean bottle.
Safety: use only skin-safe materials; never exceed supplier/IFRA limits. Patch-test 1 spray on inner elbow, wait 24 hours; stop if itching or redness. Avoid eyes/broken skin. Flammable: keep from heat, children and pets."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
