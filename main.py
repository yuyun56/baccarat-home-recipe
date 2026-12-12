#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry.

Writes one short do-it-yourself recipe to /output/entry.txt: an
original inspired-by blend built from the scent's public notes
(saffron and jasmine on top, amberwood and ambergris in the heart,
fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base).
Not a copy of the commercial formula.
"""

import os
import re

ENTRY = """Amber Saffron, an original inspired-by home blend (10ml)
Materials (perfumery suppliers or Amazon): Iso E Super, ambroxan, saffron tincture, jasmine absolute, cedarwood Atlas, fir balsam absolute, oakmoss absolute, ethyl maltol, perfumer's alcohol, glass vial and pipettes.
Blend in the vial, in this order: 3.0ml Iso E Super, 1.5ml ambroxan at 10% in alcohol, 0.6ml cedarwood, 0.4ml fir balsam, 0.3ml oakmoss at 10%, 0.2ml jasmine absolute, 6 drops saffron tincture, then 0.15g ethyl maltol (the sugar-cane sweetness) pre-dissolved in 1ml alcohol.
Top up to 10ml with perfumer's alcohol, about 20% aromatics: wearable eau de parfum strength. Cap, shake, and macerate in the dark for 14 days, shaking daily; rest 48 hours and filter if cloudy.
Apply 2 sprays to pulse points without rubbing. Store cool and dark, away from sunlight. Patch-test first and avoid broken skin. Inspired-by only, not the commercial formula."""

# Conservative recipe gate: a full mixable recipe inside 1000 chars.
MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text: str) -> None:
    """Gate: UTF-8 text, 1-1000 chars, not only whitespace; the recipe
    must name materials, proportions, dilution and maceration."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    for needle in ("saffron", "jasmine", "ambroxan", "oakmoss",
                   "macerate", "14 days", "inspired-by"):
        if needle not in text:
            raise ValueError(f"recipe is missing {needle!r}")
    if not re.search(r"\d+(\.\d+)?ml", text):
        raise ValueError("recipe must give proportions in millilitres")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
