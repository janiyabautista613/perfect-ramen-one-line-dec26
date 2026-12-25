# One-Line Recipe for the Perfect Bowl of Ramen

![make.fun bounty](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)
![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/janiyabautista613/perfect-ramen-one-line-dec26/rank.svg)
![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/janiyabautista613/perfect-ramen-one-line-dec26/reward.svg)

Entry for the make.fun bounty
[One-Line Recipe for the Perfect Bowl of Ramen](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636):
one sentence, 200 characters or fewer, giving a complete ramen recipe —
broth, noodles, tare, toppings, and one memorable trick.

## The entry (198 characters)

> Simmer 2 wings/ginger/scallion whites in 1L water 40min; pour 350ml over 2Tbsp soy tare+1tsp mirin; add thin noodles (90s), 6½-min egg, chashu, scallions; trick: garlic-butter coin melting mid-bowl.

Why it works: a real 40-minute wing broth with exact volume, a measured
soy tare, thin noodles with a 90-second cook, a 6½-minute egg, and a
garlic-butter coin that melts mid-bowl so the last bites taste richer
than the first.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

`main.py` writes the one-line recipe to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (default `/output`).

## Test

```sh
python3 tests/test_entry.py
```

Verifies the gate: exactly one line, one sentence, 1–200 UTF-8
characters, and every cookable element (broth build and timing, tare,
noodle type and timing, toppings, trick) present.

## License

MIT — see [LICENSE](LICENSE).
