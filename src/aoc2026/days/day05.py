import collections as col
import random
import functools as fn
import itertools as it

from aoc2026.AOC_Helpers import *


"""
[9] [*9] [/2] [1->9] [oct] [bksp]
"""


def exec(x, c):
    if c[0] == "*":
        return x * int(c[1:])
    if c[0] == "/":
        return x // int(c[1:])
    if c.find("-") != -1:
        return int(str(x).replace(c[0 : c.find("-")], c[c.find(">") + 1 :]))
    if c == "oct":
        return int(str(oct(x))[2:])
    if c == "bksp":
        if len(str(x)) == 1:
            return 0
        return int(str(x)[:-1])
    if x == 0:
        return int(c)
    x = int(str(x) + c)
    return x


def exec2(x, c):
    r = 0
    if c[0] == "*":
        r = x * int(c[1:])
    elif c[0] == "/":
        r = x // int(c[1:])
    elif c.find("-") != -1:
        r = int(str(x).replace(c[0 : c.find("-")], c[c.find(">") + 1 :]))
    elif c == "oct":
        r = int(str(oct(x))[2:])
    elif c == "bksp":
        if len(str(x)) == 1:
            r = 0
        else:
            r = int(str(x)[:-1])
    elif x == 0:
        r = int(c)
    else:
        r = int(str(x) + c)
    if len(str(r)) > 4:
        return x
    return r


def get_ordered_subsets_with_replacement(elements, max_length):
    result = []
    for length in range(1, max_length + 1):
        result.extend(it.product(elements, repeat=length))
    return result


def part1(data: str):
    c = [x.strip("[]") for x in data.split(" ")]
    n = set()
    for i in get_ordered_subsets_with_replacement(c, 3):
        print(i)
        x = 0
        for k in i:
            r = exec(x, k)
            print("R", r)
            x = int(r)
        n.add(x)
    print(n)
    return sum(n)


def part2(data: str):
    c = [x.strip("[]") for x in data.split(" ")]
    n = set()
    x = 0
    while True:
        k1 = random.choice(c)
        r = exec2(x, k1)
        x = int(r)
        if x not in n:
            n.add(x)
            print(sum(n), end="\r")
    return sum(n)
