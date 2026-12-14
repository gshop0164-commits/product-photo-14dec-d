"""Premium editorial formula: colour-block backdrop and hard key light."""

import os

TEXT = (
    "FORMULA: [STYLE: premium editorial] studio photo of [PRODUCT] on "
    "[BACKGROUND: matte colour-block backdrop + matching plinth, colour: ___], "
    "[ANGLE: low hero angle, slight tilt], [LENS: 85mm, f/8], "
    "[LIGHTING: hard key light upper-right, soft fill left, crisp diagonal "
    "shadow], glossy surface reflection, saturated true colour, no "
    "people/text, 4:5 crop, generous negative space.\n"
    "EXAMPLE: Premium editorial photo of a tan leather wallet on matte "
    "terracotta backdrop and plinth, low hero angle, 85mm f/8, hard key "
    "upper-right, soft fill left, crisp diagonal shadow, 4:5."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
