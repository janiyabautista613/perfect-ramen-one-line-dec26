# SPDX-License-Identifier: MIT
"""One-line ramen recipe entry for make.fun.

Writes the single-sentence recipe to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output, where the grader looks).
"""

import os

ENTRY = (
    "Simmer 2 wings/ginger/scallion whites in 1L water 40min; pour 350ml "
    "over 2Tbsp soy tare+1tsp mirin; add thin noodles (90s), 6½-min egg, "
    "chashu, scallions; trick: garlic-butter coin melting mid-bowl."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
