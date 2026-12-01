from aoc2026.AOC_Helpers import *
import collections

def part1(data: str):
    lines = data.splitlines()
    i = collections.Counter(lines)
    return sorted(i.items(), key=lambda t: t[1], reverse=True)[:3]


def part2(data: str):
    lines = data.splitlines()
    i = collections.Counter(lines)
    return sorted(i.items(), key=lambda t: t[1], reverse=False)[:3]
