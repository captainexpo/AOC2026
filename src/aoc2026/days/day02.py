import collections as col
import functools as fn
import itertools as it

from aoc2026.AOC_Helpers import *

waypoints = "roygbv"*10000

def part1(data: str):
    d = 0
    p = 0
    for k in data:
        m = waypoints[p+1:].find(k)+p+1
        print(m)
        d += m-p
        p = m

    return d


def part2(data: str):
    d = 0
    p = 0
    count = col.Counter(data)
    while sum(count.values()) > 0:
        m = 0
        m_c = ""
        for k,v in count.items():
            if v == 0: continue
            d1 = waypoints[p+1:].find(k)+p+1
            if d1 > m:
                m = d1
                m_c = k
        count[m_c] -= 1;
        d += m - p
        p = m
    return d
