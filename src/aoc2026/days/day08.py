from aoc2026.AOC_Helpers import *


def part1(data: str):
    seed, start, length = (x.split(": ")[-1] for x in data.splitlines())

    N = 0
    while len(seed) <= int(length) + int(start):
        seed += "".join(reversed(seed[N : 1 + N + N]))
        # print(seed, seed[N:N+N])
        N += 1
    # print(seed)
    return seed[int(start) - 1 : int(start) + int(length) - 1]


r = (0, 0)
# N_s = 6
N_s = 14142136
n=14142135.1
N_s2 = 5318

def single_letter(seed, start_length, position):
    Last_L_k = 0
    L_k = start_length
    N = 0
    # L_k(-1 + math.sqrt(1 + 8*position))
    while L_k <= position:
        N += 1
        Last_L_k = L_k
        L_k += N
    # print(N, L_k, Last_L_k, L_k-Last_L_k)
    # print(position, position - Last_L_k)
    res = (2*N - 2) - (position - Last_L_k)
    if res >= len(seed):
        return single_letter(seed, start_length, res)
    return seed[res]

def part2(data: str):
    seed, start, length = (x.split(": ")[-1] for x in data.splitlines())
    print(length)
    l1 = len(seed)
    start = int(start)+100000000000000 - 1
    length = int(length)
    print(length)

    N = 0
    while len(seed) <= int(N_s2) + int(N_s2):
        seed += "".join(reversed(seed[N : 1 + N + N]))
        # print(seed, seed[N:N+N])
        N += 1

    for i in range(start, start+length):
        print(single_letter(seed, l1, i), end="")
