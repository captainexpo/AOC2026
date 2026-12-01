# Advent of Code 2026

## Setup
1. Grab your `session` cookie from adventofcode.com (browser devtools → Cookies) and save it:
   `echo 'your-cookie' > .aoc_session` (gitignored), or `export AOC_SESSION=...`
2. `uv sync`

## Daily workflow
```sh
uv run aoc new        # scaffold today's src/aoc2026/days/dayNN.py, fetch input, create example file
uv run aoc -e         # run today on inputs/dayNN.example.txt
uv run aoc            # run today on the real input
uv run aoc 5          # run a specific day
uv run aoc fetch 5    # just download the input
```
Each day file defines `part1(data)` / `part2(data)`; `data` is the raw input with the trailing newline stripped.

## Helpers
`from aoc2026.AOC_Helpers import *` gives you: `ints`, `blocks`, `grid_dict`, `DIRS4`/`DIRS8`,
`DSU`, `dijkstra`, `bfs`, matrix rotations, `shoelace_area`, plus `Counter`, `defaultdict`, `deque`,
`cache`, `combinations`, `permutations`, `product`, `gcd`, `lcm`, `prod`, `re`.

Inputs live in `inputs/` and are gitignored (AoC asks that they not be shared).
