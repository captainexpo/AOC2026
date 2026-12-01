import re
from collections import Counter, defaultdict, deque
from functools import cache
from itertools import combinations, pairwise, permutations, product
from math import gcd, lcm, prod

_INT_RE = re.compile(r"-?\d+")

DIRS4 = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # up, right, down, left (row, col)
DIRS8 = DIRS4 + [(-1, -1), (-1, 1), (1, 1), (1, -1)]


def ints(s: str) -> list[int]:
    """All integers (including negatives) appearing in a string."""
    return [int(x) for x in _INT_RE.findall(s)]


def blocks(data: str) -> list[str]:
    """Split input into blank-line-separated chunks."""
    return data.strip("\n").split("\n\n")


def grid_dict(data: str) -> dict[tuple[int, int], str]:
    """Parse a text grid into {(row, col): char}. Out-of-bounds lookups: g.get(p)."""
    return {(r, c): ch for r, line in enumerate(data.splitlines()) for c, ch in enumerate(line)}


def find_in_grid(g: dict, ch: str) -> list[tuple[int, int]]:
    return [p for p, v in g.items() if v == ch]
