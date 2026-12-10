from aoc2026.AOC_Helpers import *


def part1(data: str):
    i = [parse_grid(i) for i in data.split("\n\n")]
    t = 1
    for grid in i:
        s = 0
        robots = []  # (y,x)
        goals = []
        grid_n = []
        for idx, k in enumerate(grid):
            n = []
            for jdx, j in enumerate(k):
                if j == "#":
                    n.append(float("inf"))
                if j == ".":
                    n.append(1)
                if j == "@":
                    robots.append((idx, jdx))
                    n.append(1)
                if j == "S":
                    goals.append((idx, jdx))
                    n.append(1)
            grid_n.append(n)
        for robot in robots:
            g_m = 10000000
            d = dijkstra_grid(grid_n, robot)
            for gy, gx in goals:
                if d[gy][gx] - 1 < g_m:
                    g_m = d[gy][gx] - 1
            s += g_m
        t *= s
    return t


def goal_dist(grid_c, goals):  # goals as (x, y)
    h = {g: 0 for g in goals}
    q = deque(goals)
    while q:
        x, y = q.popleft()
        for n in get_neighbors_none(x, y, grid_c, "#").values():
            if n not in h:
                h[n] = h[(x, y)] + 1
                q.append(n)
    return h


def heuristic(robots, h):
    return max(h[r] for r in robots)


def bfs(grid_c, grid, robots, goals):
    goals = {(j, i) for i, j in goals}
    robots = tuple([(j, i) for i, j in robots])
    parent = {robots: None}
    g_score = {robots: 0}
    h = goal_dist(grid_c, goals)
    queue = [(heuristic(robots, h), robots)]

    while queue:
        f, node = heapq.heappop(queue)
        if f > g_score[node] + heuristic(node, h):
            continue
        if all(node[idx] in goals for idx in range(len(node))):
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]
        neighbors = [get_neighbors_none(i[0], i[1], grid_c, "#") for i in node]
        # print(neighbors)
        # neighbors
        lrud = [[], [], [], []]
        for idx, dir in enumerate("LRUD"):
            for (robx, roby), k in zip(node, neighbors):
                # if robot is on an "S", don't move it
                # otherwise add the new position (if not None) to the deque
                if dir not in k:
                    lrud[idx].append((robx, roby))
                    continue
                lrud[idx].append(k[dir])

        lrud = map(tuple, lrud)

        for neighbor in lrud:
            # print(neighbor)
            tentative_g = g_score[node] + 1
            if tentative_g < g_score.get(neighbor, float("inf")):
                parent[neighbor] = node
                f = tentative_g + heuristic(neighbor, h)
                g_score[neighbor] = tentative_g
                heapq.heappush(queue, (f, neighbor))

    print("No solution found, explored", len(visited), "states")
    return None


def group(robots, goals, grid_n, grid_c):
    s = 0
    path = bfs(grid_c, grid_n, robots, goals)
    m = {
        j: i for i, j in {"R": (1, 0), "L": (-1, 0), "U": (0, -1), "D": (0, 1)}.items()
    }
    for i in range(len(path) - 1):
        d = None
        for k in range(len(path[i])):
            d = tuple_sub(path[i + 1][k], path[i][k])
            if d != (0, 0):
                break

    s = len(path) - 1

    return s


def part2(data: str):
    i = [parse_grid(i) for i in data.split("\n\n")]
    t = 1
    for grid in i:
        robots = []  # (y,x)
        goals = []
        grid_n = []
        for idx, k in enumerate(grid):
            n = []
            for jdx, j in enumerate(k):
                if j == "#":
                    n.append(float("inf"))
                if j == ".":
                    n.append(1)
                if j == "@":
                    robots.append((idx, jdx))
                    n.append(1)
                if j == "S":
                    goals.append((idx, jdx))
                    n.append(1)
            grid_n.append(n)
        t *= group(robots, goals, grid_n, grid)
    return t


# f = open("inputs/day10.txt", "r").read()
# print(part1(f))
# print(part2(f))
