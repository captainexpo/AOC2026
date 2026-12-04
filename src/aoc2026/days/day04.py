import itertools as it


def supplant(s, l):
    k = ""
    n = 0
    for i in s:
        if i == "?":
            k += l[n]
            n += 1
        else :
            k += i
    return k

def repeat_len(s):
    for i in range(len(s)):
        r = s[:i]*10
        if r[:len(s)] == s: return i
    return -1

def solve_line(line: str):
    c = line.count("?")
    if c == len(line): return 1

    prod = it.product(list("roygbv"), repeat=c)
    m = 10000
    for i in prod:
        l = repeat_len(supplant(line, i))
        if l != -1:
            m = min(l, m)
    if m == 10000: m = len(line)
    print(m, line)
    return m

def solve_line2(line: str):
    for i in range(5, len(line)):
        sub = line[:i]
        # print(sub)
        if is_valid(sub, line):
            # print(sub)
            return i

def is_valid(s, line):
    for idx in range(len(line)):
        i = line[idx]
        j = s[idx % len(s)]
        if i != "?" and j != "?" and i != j: return False
    return True

# abhorrently slow
def part1(data: str):
    return 0
    lines = data.split("\n")

    return sum(map(solve_line, lines))

# good and fast
def part2(data: str):
    lines = data.replace('\n', '')

    return solve_line2(lines)
