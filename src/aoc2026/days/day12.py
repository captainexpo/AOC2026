from aoc2026.AOC_Helpers import *
from pprint import pprint
import heapq

rooms = {}
def dijkstra_grid_(grid, start):
    rows, cols = len(grid), len(grid[0])
    dist = [[float('inf')] * cols for _ in range(rows)]
    sc, sr = start
    dist[sr][sc] = 0
    heap = [(dist[sr][sc], sr, sc)]
    while heap:
        d, r, c = heapq.heappop(heap)
        if d > dist[r][c]:
            continue
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                nd = d + grid[nr][nc]
                if nd < dist[nr][nc]:
                    dist[nr][nc] = nd
                    heapq.heappush(heap, (nd, nr, nc))
    return dist

def room_tile(conns):
    W, N, E, S = (('.' if i in conns else '#') for i in range(4))
    C = '.' if conns else '#'
    return [f"#{N}#",
            f"{W}{C}{E}",
            f"#{S}#"]

def render_rec(rec, rooms):
    solid = ["###"] * 3                      # chars in rec that aren't rooms
    out = []
    for rrow in rec:
        tiles = [room_tile(rooms[ch]) if ch in rooms else solid for ch in rrow]
        for y in range(3):
            out.append("".join(t[y] for t in tiles))
    return "\n".join(out)

INF = float('inf')
STEP = {0: (0, -1), 1: (-1, 0), 2: (0, 1), 3: (1, 0)}
OPP  = {0: 2, 1: 3, 2: 0, 3: 1}

def big_entrances(rec):
    R, C = len(rec), len(rec[0])
    r2, c2 = (R - 1) // 2, (C - 1) // 2
    return [(r2, 0, 0), (0, c2, 1), (r2, C - 1, 2), (R - 1, c2, 3)]  # same 0..3 order as small rooms

def rec_dijkstra(rec, rooms, start):
    R, C = len(rec), len(rec[0])
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, (r, c, e) = heapq.heappop(pq)
        if d > dist[(r, c, e)]:
            continue
        # move through this room to another of its entrances
        moves = [((r, c, e2), w) for e2, w in rooms.get(rec[r][c], {}).get(e, {}).items()]
        # step out of this entrance into the neighbouring room
        dr, dc = STEP[e]
        rn, cn = r + dr, c + dc
        if 0 <= rn < R and 0 <= cn < C and rec[rn][cn] in rooms:
            moves.append(((rn, cn, OPP[e]), 1))
        for node, w in moves:
            nd = d + w
            if nd < dist.get(node, INF):
                dist[node] = nd
                heapq.heappush(pq, (nd, node))
    return dist

def rec_table(rec, rooms):
    ents = big_entrances(rec)
    table = {}
    for i, s in enumerate(ents):
        d = rec_dijkstra(rec, rooms, s)
        row = {j: d[t] for j, t in enumerate(ents) if j != i and t in d}
        if row:
            table[i] = row
    return table


depths = {}


def part1(data: str):
    global rooms
    lines = data.split("\n\n")
    _rooms = {}
    for i in range(len(lines) // 3):
        _rooms[lines[3*i].split("\"")[1]] = (parse_grid(lines[3*i+1]), parse_grid(lines[3*i+2]))
    pics = {name: ["".join(map(str, row)) for row in mund] for name, (_, mund) in _rooms.items()}

    for name, (rec, mund) in _rooms.items():
        for idx in range(len(mund)):
            for jdx in range(len(mund[idx])):
                if mund[idx][jdx] == "#": mund[idx][jdx] = float('inf')
                else: mund[idx][jdx] = 1
        rooms[name] = {}
        x2 = (len(mund)-1)//2
        y2 = (len(mund[0])-1)//2

        depths[name] = {0:{}}
        opens = ((0, y2), (x2, 0), (len(mund[0])-1, y2), (x2, len(mund)-1))
        for idx, o in enumerate(opens):
            d = dijkstra_grid_(mund, o)
            rooms[name][idx] = {}
            for jdx, o1 in enumerate(opens):
                if idx == jdx: continue
                r = d[o1[1]][o1[0]]
                # if r == float('inf'): continue
                rooms[name][idx][jdx] = r
            # if len(rooms[name][idx]) == 0:
            #     del rooms[name][idx]
        depths[name][0] = rooms[name]
    pprint(depths)


    big = {name: rec_table(rec, rooms) for name, (rec, mund) in _rooms.items()}


    for k in range(1, 10):
        rooms = {name: rec_table(rec, rooms) for name, (rec, _) in _rooms.items()}
    return rooms["T"][0][2]

def part2(data: str):
    lines = data.splitlines()
    return None
