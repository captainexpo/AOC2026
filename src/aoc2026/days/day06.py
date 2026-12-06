from aoc2026.AOC_Helpers import *
import networkx as nx
from collections import defaultdict


def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        current_distance, current_node = heapq.heappop(queue)

        if current_distance > distances[current_node]:
            continue

        weight = 1
        for neighbor in graph[current_node]:
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(queue, (distance, neighbor))

    return distances


def part1(data: str):
    lines = data.splitlines()
    graph = defaultdict(list)
    for i in lines:
        i, j = i.split("-")
        j = j.split(",")
        graph[i].extend(j)
        for k in j:
            graph[k].append(i)

    dist = []
    for k, v in graph.items():
        if len(v) == 2:
            # corner
            dist.append(dijkstra(graph, k))

    # get equal distance among all of them
    for k in graph:
        good = True
        v = dist[0][k]
        for d in dist[1:]:
            if d[k] != v:
                good = False
        if good:
            return k

    return None


coords = [
    (47, 30),
    (29, 59),
    (56, 35),
]

def get_points_at_manhattan_distance(corner, distance):
    cx, cy = corner
    points = []
    # Iterate through all possible x offsets from -distance to +distance
    for dx in range(-distance, distance + 1):
        # Calculate the required y offset
        dy = distance - abs(dx)
        # Add both positive and negative y offsets (except when dy is 0)
        points.append((cx + dx, cy + dy))
        if dy != 0:
            points.append((cx + dx, cy - dy))
    return points

def find_third_point(d1, d2, d3):
    # d1 is distance between point 1 and 2
    # d2 is distance between point 1 and 3
    # d3 is distance between point 2 and 3

    if (d1 + d2 + d3) % 2 != 0 or 2 * max(d1, d2, d3) > (d1 + d2 + d3):
        return None

    x1, y1 = 0, 0
    x2, y2 = d1, 0
    x3 = (d1 + d2 - d3) // 2
    y3 = (d2 + d3 - d1) // 2

    return (x1, y1), (x2, y2), (x3, y3)



def part2(data: str):
    lines = data.splitlines()
    graph = defaultdict(list)
    for i in lines:
        i, j = i.split("-")
        j = j.split(",")
        graph[i].extend(j)
        for k in j:
            graph[k].append(i)

    dist = []
    corn = []
    for k, v in graph.items():
        if len(v) == 2:
            # corner
            corn.append(k)
            dist.append(dijkstra(graph, k))
            print(k, dist[-1][corn[0]])
    print(corn, [dist[0][i] for i in corn])
    coords = {corn[0]: (0,0), corn[1]: (40, 0), corn[2]: (40, 40), corn[3]: (0, 40) }
    for point in graph:
        tp =  find_third_point(dist[0][corn[3]], dist[0][point], dist[1][point])
        if not tp:
            print("NOT", point)
            continue
        _,_,coords[point] = tp

    print([coords[i] for i in '123'])
    print([coords[i] for i in corn])
    print(coords['2026'])

    # # get equal distance among all of them
    # for k in graph:
    #     good = True
    #     v = dist[0][k]
    #     for d in dist[1:]:
    #         if d[k] != v:
    #             good = False
    #     if good:
    #         return k

    # desmos code
    """
    \left[ap_{ts}\left[1\right].x+b,cp_{ts}\left[1\right].y+d,ap_{ts}\left[2\right].x+b,cp_{ts}\left[2\right].y+d,ap_{ts}\left[3\right].x+b,cp_{ts}\left[3\right].y+d\right]\sim\left[47,30,29,59,56,35\right]
    p_{ts}=<array of points (1, 2, 3, 2026) that got spit out above>

    (this spits out the linearly transformed points, so the final one will be 2026')
    l=\left[\left(ai.x+b,ci.y+d\right)\operatorname{for}i=p_{ts}\right]
    """

    return None
