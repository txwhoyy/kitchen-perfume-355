#!/usr/bin/env python3
"""Write the kitchen perfumery entry to /output/entry.txt."""

import os

ENTRY = (
    "Libre-inspired room spray, 10 g: 6.00 g perfumer's alcohol, "
    "1.20 g lavender oil, 0.90 g orange blossom absolute diluted 10%, "
    "0.70 g bergamot oil, 0.50 g vanilla oleoresin diluted 10%, "
    "0.40 g cedarwood oil, 0.30 g distilled water. Mix oils first, "
    "add alcohol, rest 48 hours in the dark, shake, then spray curtains "
    "from 30 cm. Safety: flammable, patch-test fabric, keep off skin and "
    "away from flame; inspired-by only, not the original perfume."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 800:
        raise ValueError(f"entry must be 1-800 chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
