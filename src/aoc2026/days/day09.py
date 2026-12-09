from pprint import pprint

from networkx.algorithms.approximation.traveling_salesman import (
    traveling_salesman_problem,
)

from aoc2026.AOC_Helpers import *
import networkx as nx


def try_find(x, y, neighbors: list[tuple[int]]):
    if len(neighbors) != 2:
        return None
    k = {i[0] for i in neighbors}
    if "U" in k:
        if "D" in k:
            return "|"
        if "L" in k:
            return "J"
        if "R" in k:
            return "L"
    if "D" in k:
        if "L" in k:
            return "7"
        if "R" in k:
            return "F"
    if "L" in k and "R" in k:
        return "-"

    return None


def get_neighbor_connections(x, y, grid, exdot=False, ondot=False):
    directions = [("R", 1, 0), ("D", 0, 1), ("L", -1, 0), ("U", 0, -1)]
    neighbors = set()
    ver = set()
    for l, dx, dy in directions:
        nx, ny = x + dx, y + dy
        if not (0 <= nx < len(grid) and 0 <= ny < len(grid[0])):
            continue
        c = grid[ny][nx]
        # fast track
        if not exdot and c == ".":
            neighbors.add((l, nx, ny))
        if ondot:
            continue

        if l == "U" and c not in "|F7":
            continue
        if l == "D" and c not in "|JL":
            continue
        if l == "L" and c not in "-LF":
            continue
        if l == "R" and c not in "-7J":
            continue
        ver.add((l, nx, ny))
        if len(ver) == 2:
            return list(ver)
        neighbors.add((l, nx, ny))
    return ver.union(neighbors)


cost = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def part1(data: str):
    grid = parse_grid(data)
    changed = False
    # print(get_neighbor_connections(5, 0, grid))
    # return
    while True:
        changed = False
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                c = grid[y][x]
                if c == ".":
                    # try to deduce
                    n = get_neighbor_connections(x, y, grid)
                    # print(n)
                    c1 = try_find(x, y, n)
                    if c1 is not None:
                        # print(y, x)
                        grid[y][x] = c1
                        changed = True
        if not changed:
            break
    s = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            c = grid[y][x]
            s += cost.get(c, 0) * (y + 1 + 1000 * x)

    return s


import sys


def hamiltonian_cycle(edges, required=()):
    sys.setrecursionlimit(1_000_000)
    edges = list(edges)
    eid, adj = {}, {}
    for i, (u, v) in enumerate(edges):
        eid[frozenset((u, v))] = i
        adj.setdefault(u, []).append(i)
        adj.setdefault(v, []).append(i)

    N = len(adj)
    state = [0] * len(edges)
    deg = dict.fromkeys(adj, 0)
    end = {v: v for v in adj}
    size = dict.fromkeys(adj, 1)
    trail, queue = [], []

    class Bad(Exception):
        pass

    def write(arr, k, val):
        trail.append((arr, k, arr[k]))
        arr[k] = val

    def undo(mark):
        while len(trail) > mark:
            arr, k, old = trail.pop()
            arr[k] = old
        queue.clear()

    def set_edge(e, val):
        if state[e] == val:
            return
        if state[e]:
            raise Bad
        a, b = edges[e]
        if val == 1:
            if deg[a] == 2 or deg[b] == 2:
                raise Bad
            if end[a] == b:
                if size[a] != N:
                    raise Bad
            else:
                p, q, s = end[a], end[b], size[a] + size[b]
                write(end, p, q)
                write(end, q, p)
                write(size, p, s)
                write(size, q, s)
                if s < N:
                    e2 = eid.get(frozenset((p, q)))
                    if e2 is not None and state[e2] == 0:
                        set_edge(e2, 2)
            write(deg, a, deg[a] + 1)
            write(deg, b, deg[b] + 1)
        write(state, e, val)
        queue.extend((a, b))

    def propagate():
        while queue:
            x = queue.pop()
            avail = [e for e in adj[x] if state[e] != 2]
            unk = [e for e in adj[x] if state[e] == 0]
            if deg[x] > 2 or len(avail) < 2:
                raise Bad
            if unk and deg[x] == 2:
                for e in unk:
                    set_edge(e, 2)
            elif unk and len(avail) == 2:
                for e in unk:
                    set_edge(e, 1)

    def attempt(e, val):
        mark = len(trail)
        try:
            set_edge(e, val)
            propagate()
            return True
        except Bad:
            undo(mark)
            return False

    def search():
        unk = [e for e in range(len(edges)) if state[e] == 0]
        if not unk:
            return True

        e = max(unk, key=lambda e: deg[edges[e][0]] + deg[edges[e][1]])
        for val in (1, 2):
            mark = len(trail)
            if attempt(e, val) and search():
                return True
            undo(mark)
        return False

    try:
        for u, v in required:
            set_edge(eid[frozenset((u, v))], 1)
        queue.extend(adj)
        propagate()
    except Bad:
        return None
    if not search():
        return None

    nbr = {v: [] for v in adj}
    for i, (u, v) in enumerate(edges):
        if state[i] == 1:
            nbr[u].append(v)
            nbr[v].append(u)
    start = next(iter(adj))
    path, prev, cur = [start], None, start
    while True:
        a, b = nbr[cur]
        nxt = b if a == prev else a
        if nxt == start:
            return path
        path.append(nxt)
        prev, cur = cur, nxt


def islands(_grid) -> list[tuple[list, list]]:
    grid = [i[:] for i in _grid]
    if not grid:
        return None

    rows, cols = len(grid), len(grid[0])
    islands = 0

    def dfs(r: int, c: int) -> list[tuple]:
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != ".":
            return []

        l = []

        grid[r][c] = "#"
        l.append((r, c))

        l.extend(dfs(r + 1, c))
        l.extend(dfs(r - 1, c))
        l.extend(dfs(r, c + 1))
        l.extend(dfs(r, c - 1))
        return l

    island = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == ".":
                islands += 1
                island.append(dfs(r, c))

    return island


def part2(data: str):
    grid = parse_grid(data)
    changed = False
    print(get_neighbor_connections(5, 0, grid))
    while True:
        changed = False
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                c = grid[y][x]
                if c == ".":
                    # try to deduce
                    n = get_neighbor_connections(x, y, grid)
                    # print(n)
                    c1 = try_find(x, y, n)
                    if c1 is not None:
                        # print(y, x)
                        grid[y][x] = c1
                        changed = True
        if not changed:
            break

    print_grid(grid)
    isl = islands(grid)
    print(isl)

    edges = []
    for i in isl:
        e = set()
        for j in i:
            n = get_neighbor_connections(j[0], j[1], grid, True)
            if len(n) > 0:
                e.add(j)
        edges.append(e)

    print(edges)

    G = defaultdict(list)

    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "#":
                continue
            G[(x, y)].extend(
                [tuple(list(x)[1:]) for x in get_neighbor_connections(x, y, grid)]
            )
    pprint(G)

    edges = list({frozenset((u, v)) for u in G for v in G[u] if u in G.get(v, ())})
    edges = [tuple(e) for e in edges]

    path = hamiltonian_cycle(edges)  # list of (x, y), in loop order

    print(path)

    m = [
        ({"D", "U"}, "|"),
        ({"L", "R"}, "-"),
        ({"L", "D"}, "7"),
        ({"R", "D"}, "F"),
        ({"R", "U"}, "L"),
        ({"U", "L"}, "J"),
    ]

    m2 = {
        (0, 1): "D",
        (0, -1): "U",
        (1, 0): "R",
        (-1, 0): "L",
    }


    for i in range(len(path)):
        x, y = path[i]
        d = m2[tuple_sub(path[( i+1 ) % len(path)], path[i])]
        d2 = m2[tuple_sub(path[i-1], path[i])]
        print(x, y, d, d2)
        grid[y][x] = next(i[1] for i in m if i[0] == {d, d2})
    print_grid(grid)

    s = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            c = grid[y][x]
            s += cost.get(c, 0) * (y + 1 + 1000 * x)

    return s
