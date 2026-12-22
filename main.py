#!/usr/bin/env python3
"""Write one upgraded-egg breakfast line to entry.txt.

The single smart trick is frying the egg directly in chili crisp:
the oil crisps the edges, seasons the white, and becomes the sauce.
"""
import os
from pathlib import Path

ENTRY = (
    "Fry 1 egg 90 seconds in 1 tsp chili crisp until edges are lacy "
    "and yolk jammy, then spoon the sizzling garlicky oil over it "
    "on buttered toast. Crunch, heat, richness - done."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
