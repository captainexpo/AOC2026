from functools import lru_cache
import inspect

from aoc2026.AOC_Helpers import *
from pprint import pprint


def part1(data: str):
    lines = data.splitlines()
    acc = 2026
    for i in lines:
        k = i.split(" ")[2:]
        a, op, b = k[0:3]
        if a == "acc":
            a = acc
            b = int(b)
        elif b == "acc":
            b = acc
            a = int(a)
        # print(a, b)
        if len(k) > 3:
            # has condition
            op2, n = k[5:]
            if op2 == "<":
                if acc >= int(n):
                    continue
            elif op2 == ">":
                if acc <= int(n):
                    continue
        if op == "+":
            acc = a + b
        elif op == "-":
            acc = a - b
        else:
            print("UNKNOWN", op)
            exit()
    return acc


def parse(lines) -> list[tuple]:
    l = []
    for i in lines:
        first = None
        k = i.split(" ")[2:]
        a, op, b = k[0:3]
        if a == "acc":
            b = int(b)
            if op == "-":
                op = "+"
                b = -b
            first = lambda acc, op=op, b=b: (acc + b) if op == "+" else (acc - b)
            # first[1] = b
            # first[0] = op
        elif b == "acc":
            a = int(a)
            if op == "+":
                first = lambda acc, a=a: acc + a
            else:
                first = lambda acc, a=a: a - acc
        print(k)
        # print(a, b)
        cond = None
        if len(k) > 3:
            # has condition
            op2, n = k[5:]
            cond = (op2, int(n))
        l.append((first, cond))
    return l


branches = 0


def process(acc: int, _instr) -> list:
    global branches
    instr = parsed[_instr]
    res = 0
    if instr[0][0] == "+":
        res = acc - instr[0][1]
    else:
        op = instr[0][1]
        n = instr[0][0]
        if op == "-":
            # x = 10 - acc => acc = 10 - x
            res = n - acc
    if instr[1] != None:
        op = instr[1][0]
        n = instr[1][1]
        if op == "<":
            if res < int(n) and acc < int(n):
                return [res]
            if res >= int(n) and acc >= int(n):
                return [acc]
        elif op == ">":
            if res > int(n) and acc > int(n):
                return [res]
            if res <= int(n) and acc <= int(n):
                return [acc]
        branches += 1
        return [res, acc]
    return [res]


def run(acc: int, lines):
    for i in lines:
        k = i.split(" ")[2:]
        a, op, b = k[0:3]
        if a == "acc":
            a = acc
            b = int(b)
        elif b == "acc":
            b = acc
            a = int(a)
        # print(a, b)
        if len(k) > 3:
            # has condition
            op2, n = k[5:]
            if op2 == "<":
                if acc >= int(n):
                    continue
            elif op2 == ">":
                if acc <= int(n):
                    continue
        if op == "+":
            acc = a + b
        elif op == "-":
            acc = a - b
        else:
            print("UNKNOWN", op)
            exit()
    return acc


parsed = []

all_outs = set()


def get_inv(inp, instr) -> list:
    global all_outs
    if instr == len(parsed):
        return [inp]
    outputs = process(inp, instr)
    all_outs = all_outs.union(set(outputs))
    for k in outputs:
        outs = get_inv(k, instr + 1)


def apply_to_range(instr, rng) -> list[tuple[int, int, int]]:
    f, cond = instr
    c, lo, hi = rng

    def mapped(a, b):
        x, y = f(a), f(b)
        return (c, min(x, y), max(x, y))

    if cond is None:
        return [mapped(lo, hi)]

    op, pt = cond
    if op == "<":
        true_iv, false_iv = (lo, min(hi, pt - 1)), (max(lo, pt), hi)
    elif op == ">":
        true_iv, false_iv = (max(lo, pt + 1), hi), (lo, min(hi, pt))
    else:
        exit(1)

    out = []
    if true_iv[0] <= true_iv[1]:
        out.append(mapped(*true_iv))
    if false_iv[0] <= false_iv[1]:
        out.append((c, *false_iv))
    return out


def process2(instr, ranges):
    ranges_new = []
    for k in ranges:
        ranges_new.extend(apply_to_range(instr, k))
    return combine_ranges(ranges_new)

def interval_intersection(a, b):
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    return [lo, hi] if lo <= hi else None


def combine_ranges(ranges: list[tuple[int, int, int]]) -> list[tuple[int, int, int]]:
    points = sorted({v for _, lo, hi in ranges for v in (lo, hi + 1)})
    result = []
    for i in range(len(points) - 1):
        lo, hi = points[i], points[i + 1] - 1
        count = sum(c for c, l, h in ranges if l <= lo and h >= hi)
        if count:
            result.append((count, lo, hi))
    merged = [result[0]]
    for count, lo, hi in result[1:]:
        if lo == merged[-1][2] + 1 and count == merged[-1][0]:
            merged[-1] = (merged[-1][0], merged[-1][1], hi)
        else:
            merged.append((count, lo, hi))
    return merged


def part2(data: str):
    global parsed
    lines = data.splitlines()
    parsed = parse(lines)
    goal = 2026
    for a, b in parsed:
        print("(", inspect.getsource(a).strip(), ",", a(10), ",", b, ")")
    ranges = [(1, -(2**64), 2**64)]
    print("APP", apply_to_range(parsed[0], ranges[0]))
    for i in parsed:
        ranges = process2(i, ranges)
    for i in ranges:
        if i[1] <= goal and i[2] >= goal:
            return i[0]

