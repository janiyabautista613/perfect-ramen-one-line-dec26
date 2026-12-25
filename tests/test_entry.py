# SPDX-License-Identifier: MIT
"""Gate checks for the one-line ramen entry: one line, one sentence,
1-200 UTF-8 characters, and every cookable element present."""

import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run_entry() -> str:
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(ROOT, "main.py")],
            check=True,
            env=env,
        )
        with open(os.path.join(tmp, "entry.txt"), "rb") as fh:
            raw = fh.read()
    return raw.decode("utf-8")  # raises unless valid UTF-8


def main() -> None:
    text = run_entry()
    assert text.strip(), "entry is empty"
    assert "\n" not in text.strip(), "entry must be exactly one line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.endswith(".") and text.count(".") == 1, "one sentence only"
    lowered = text.lower()
    for needle in (
        "simmer",      # broth build
        "40min",       # broth timing
        "tare",        # seasoning
        "mirin",
        "thin noodles",
        "90s",         # noodle timing
        "egg",         # toppings
        "chashu",
        "scallions",
        "trick:",      # memorable trick
        "garlic-butter coin",
    ):
        assert needle in lowered, f"missing cookable element: {needle}"
    print(f"PASS: {len(text)} chars, one line, one sentence")
    print(text)


if __name__ == "__main__":
    main()
