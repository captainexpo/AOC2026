
import math

def dist(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

# some functions taken out of the AOC_Helpers so pypy runs lmao
def parse_grid(multi_line_string):

    return [list(line) for line in parse_lines(multi_line_string)]

def parse_lines(multi_line_string):

    return [line.strip() for line in multi_line_string.strip().split('\n')]


def part1(data: str):
    return 0
    grid = parse_grid(data)
    n = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            for y1 in range(y + 1, len(grid)):
                for x1 in range(x + 1, len(grid[0])):
                    d1 = dist((x, y), (x1, y))
                    k = [
                        dist((x, y), (x1, y)),
                        dist((x1, y), (x1, y1)),
                        dist((x1, y1), (x, y1)),
                        dist((x, y1), (x, y)),
                    ]
                    if not all(i == d1 for i in k):
                        continue
                    if (
                        grid[x][y] == "#"
                        and grid[x1][y] == "#"
                        and grid[x][y1] == "#"
                        and grid[x1][y1] == "#"
                    ):
                        n += 1
        print(n)

    return n
def rotate_point(point, origin, angle_degrees):
    angle_rad = math.radians(angle_degrees)
    px, py = point
    ox, oy = origin

    qx = ox + math.cos(angle_rad) * (px - ox) - math.sin(angle_rad) * (py - oy)
    qy = oy + math.sin(angle_rad) * (px - ox) + math.cos(angle_rad) * (py - oy)
    return qx, qy

def part2(data: str):
    grid = parse_grid(data)
    n = set()
    for y in range(len(grid)):
        x = 0
        for x in range(len(grid[0])):
            for y1 in range(y, len(grid)):
                x1 = 0
                while True:
                    x1 = grid[0][x:].find("#")
                    if (x1 == -1): break
                    p1 = (x, y)
                    p2 = (x1, y1)

                    if (x, y) == (x1, y1): continue
                    k = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
                    p3 = rotate_point(p1, k, 90)
                    p4 = rotate_point(p2, k, 90)
                    p3 = tuple(i for i in p3)
                    p4 = tuple(i for i in p4)

                    if (len({p1,p2,p3,p4}) != 4): continue

                    if (any(abs(i - round(i)) > 0.001 for i in p3)): continue
                    if (any(abs(i - round(i)) > 0.001 for i in p4)): continue

                    p3 = tuple(map(round, p3))
                    p4 = tuple(map(round, p4))

                    if (any((i[0] >= len(grid[0]) or i[0] < 0 or i[1] >= len(grid) or i[1] < 0) for i in [p1, p2, p3, p4])):
                        continue
                    if (
                            all(grid[i[0]][i[1]] == "#" for i in [p1, p2, p3, p4])
                    ):
                        n.add(frozenset([p1,p2,p3,p4]))
        print(len(n))
    return len(n)


part2(open("inputs/day03.txt", "r").read())
