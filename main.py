#!/usr/bin/env python3
"""Write one short DIY perfume recipe to /output/entry.txt.

The recipe is an original 'inspired by' recreation of the Madam
Moiselle scent from its public notes: citrus top, floral heart and
warm musky base. It gives ingredients with drop proportions, the
maceration steps and a short safety note, inside 280 characters.
"""

import os
from pathlib import Path

# The recipe, kept as short fragments so every line stays readable.
# Joined in order, they form exactly one text of 279 characters.
RECIPE_PARTS = [
    "Madam Moiselle: 30ml alcohol, drops: ",
    "orange 3, mandarin 2, bergamot 2, orange blossom 2, ",
    "Turkish rose 2, jasmine 2, ylang ylang 1, mimosa 1, ",
    "patchouli 1, vetiver 1, tonka 1, opoponax 1, vanilla 1, ",
    "white musk 1. Rest 4wks dark, shake weekly, filter, bottle. ",
    "Patch-test; never neat",
]

RECIPE = "".join(RECIPE_PARTS)


def main() -> None:
    text = RECIPE
    if not 1 <= len(text) <= 280:
        raise ValueError(f"recipe is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("recipe must not be only whitespace")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # No trailing newline: the gate counts the file's characters as-is,
    # so the written file must hold exactly the 279-character recipe.
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
