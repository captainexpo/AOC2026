import itertools
from pprint import pprint
import collections
from z3 import *

from aoc2026.AOC_Helpers import *


def find(k, coords, dep) -> complex:
    if k in coords:
        return coords[k]

    d = dep[k]
    if d[0] == "bet":
        return (find(d[1], coords, dep) + find(d[2], coords, dep)) / 2
    elif d[0] == "off":
        return find(d[2], coords, dep) + d[1]


def part1(data: str):
    lines = data.splitlines()
    coords = {}
    dep = {}
    for i in lines:
        j = i.split(" ")
        if j[2] == "at":
            coords[j[0]] = complex(*map(int, j[3].split(",")))
        elif j[2] == "between":
            dep[j[0]] = ("bet", j[3], j[5])
        else:
            dep[j[0]] = ("off", complex(*map(int, j[2].split(","))), j[-1])
    return find("SHOVEL", coords, dep)

#
# def find2(to, coords, dep) -> complex:
#     if to in coords:
#         return coords[to]
#     res = 0
#
#     d = dep.get(to)
#     if d is None:
#         # print(to)
#         avail = []
#         for k, v in dep.items():
#             if any(x == to for x in v):
#                 avail.append((k,v))
#         for k,v in avail:
#             # found the one with in it
#             try:
#                 if v[0] == "off":
#                     res = find2(k, coords, dep) - v[1]
#                 elif v[0] == "bet":
#                     other = v[2] if v[1] == to else v[1]
#                     res = 2 * find2(k, coords, dep) - find2(other, coords, dep)
#             except:
#                 continue
#     else:
#         if d[0] == "bet":
#             res = (find2(d[1], coords, dep) + find2(d[2], coords, dep)) / 2
#         elif d[0] == "off":
#             res = find2(d[2], coords, dep) + d[1]
#     coords[to] = res
#     return res
#
vars = {}
#




# def part2(data: str):
#     lines = data.splitlines()
#     coords = {}
#     dep = {}
#     names = [l.split()[0] for l in lines]
#     print(len(names), len(set(names)))
#     for i in lines:
#         j = i.split(" ")
#         if j[2] == "at":
#             coords[j[0]] = complex(*map(int, j[3].split(",")))
#         elif j[2] == "between":
#             dep[j[0]] = ("bet", j[3], j[5])
#         else:
#             dep[j[0]] = ("off", complex(*map(int, j[2].split(","))), j[-1])
#     return find2("X", coords, dep)

def getoradd(v):
    if v in vars:
        return vars[v]
    vars[v] = RealVector(v, 2)
    return vars[v]

def part2(data: str):
    lines = data.splitlines()
    dep = defaultdict(list)
    s = Solver()
    for i in lines:
        j = i.split(" ")
        if j[2] == "at":
            n = complex(*map(int, j[3].split(',')))
            dep[j[0]].append(("const", n))
        elif j[2] == "between":
            dep[j[0]].append(("bet", j[3], j[5]))
        else:
            dep[j[0]].append(("off", complex(*map(int, j[2].split(','))), j[-1]))
    pprint(dep)
    for k, _vals in dep.items():
        for vals in _vals:
            # print(k, vals)
            if vals[0] == "const":
                s.add(getoradd(k)[0] == vals[1].real)
                s.add(getoradd(k)[1] == vals[1].imag)
            elif vals[0] == "bet":
                this_x = getoradd(k)[0]
                this_y = getoradd(k)[1]

                point_1_x = getoradd(vals[1])[0]
                point_1_y = getoradd(vals[1])[1]

                point_2_x = getoradd(vals[2])[0]
                point_2_y = getoradd(vals[2])[1]

                s.add(this_x == (point_1_x+point_2_x)/2)
                s.add(this_y == (point_1_y+point_2_y)/2)
            elif vals[0] == "off":
                this_x = getoradd(k)[0]
                this_y = getoradd(k)[1]

                point_x = getoradd(vals[2])[0]
                point_y = getoradd(vals[2])[1]

                s.add(this_x == point_x + vals[1].real)
                s.add(this_y == point_y + vals[1].imag)
    for v in vars.values():
        for m in v:
            s.add(m >= 0)

    # s.add(*(vars["SHOVEL"][i] == [19385,14297][i] for i in [0,1]))
    if s.check() == sat:
        m = s.model()
        print(m[vars["X"][0]], m[vars["X"][1]])

