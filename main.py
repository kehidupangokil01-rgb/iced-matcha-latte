#!/usr/bin/env python3
"""Writes the Perfect Iced Matcha Latte entry to the output file."""
import os

ENTRY = (
    "Iced matcha latte (350ml): sift 4g ceremonial matcha into a bowl, add 60g water at 75°C, "
    "whisk in a fast M for 20 seconds until glossy foam forms. Fill a glass with 120g ice, "
    "pour in 180g cold milk and 12g honey syrup, stir once. Pour the matcha slowly over the "
    "back of a spoon so it layers green over white; stir before drinking. Tip: keep the 1:15 "
    "matcha-to-water ratio and never use boiling water — above 80°C the matcha turns bitter "
    "and the layer collapses."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
