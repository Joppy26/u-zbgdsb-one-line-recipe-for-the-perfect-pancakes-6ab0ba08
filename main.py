#!/usr/bin/env python3
"""Write the one-line pancake recipe entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Mix 1 cup flour, 2 tsp baking powder, 1 tbsp sugar, 1/2 tsp salt, "
    "3/4 cup buttermilk, 1 yolk; rest 10 minutes, fold in 1 "
    "stiff-whipped white, fry in butter on medium heat till bubbles pop, "
    "flip once."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
