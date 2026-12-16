#!/usr/bin/env python3
"""Write the Kitchen Candle recipe entry to entry.txt.

Output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
The recipe is an original inspired-by blend built from the public
notes only: rich mahogany, black teakwood, dark oak, frosted lavender.
"""

import os
from pathlib import Path

ENTRY = """Mahogany Teakwood inspired-by: an original blend from Bath & Body Works' public notes only, not its formula.
One 240 ml jar, 65 mm across (194.4 g total).
180 g soy wax; 14.4 g fragrance, an 8% load on the wax: rich mahogany 5.0 g, black teakwood 5.0 g, dark oak 2.9 g, frosted lavender 1.5 g. Wick: ECO 6 cotton.
1. Stick the wick centred to the base of a warmed jar. Melt the wax in a jug in a water bath to 75°C, stirring.
2. Off the heat, cool to 65°C, add the fragrance and stir gently for 2 minutes to bind it without whipping in air.
3. At 58°C pour slowly down the inside wall, leaving 1 cm headspace. Hold the wick centred with a clothespin; leave undisturbed 24 hours.
The woods carry it: mahogany and teakwood first, dark oak under them, lavender only a cool lift on top, so it stays woody, not floral.
Cure lidded 10 days before first burn for scent throw.
Safety: trim the wick to 5 mm before each burn and never leave it unattended."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
