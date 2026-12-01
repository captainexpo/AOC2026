import argparse
import datetime as dt
import importlib
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).resolve().parents[2]
INPUTS = ROOT / "inputs"
DAYS = Path(__file__).resolve().parent / "days"

TEMPLATE = '''\
from aoc2026.AOC_Helpers import *


def part1(data: str):
    lines = data.splitlines()
    return None


def part2(data: str):
    lines = data.splitlines()
    return None
'''


def default_day() -> int:
    today = dt.date.today()
    if today.month == 12 and today.year == YEAR:
        return today.day
    sys.exit("Not December — pass a day explicitly.")


def session_token() -> str:
    tok = os.environ.get("AOC_SESSION")
    if not tok and (ROOT / ".aoc_session").exists():
        tok = (ROOT / ".aoc_session").read_text().strip()
    if not tok:
        sys.exit("Set AOC_SESSION or put your session cookie in .aoc_session")
    return tok


def input_path(day: int, example: bool = False) -> Path:
    return INPUTS / f"day{day:02}{'.example' if example else ''}.txt"


def fetch(day: int) -> Path:
    path = input_path(day)
    if path.exists() and path.stat().st_size > 0:
        print(f"{path.relative_to(ROOT)} already exists")
        return path
    req = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={
            "Cookie": f"session={session_token()}",
            "User-Agent": os.environ.get("AOC_USER_AGENT", "personal aoc input fetcher (python urllib)"),
        },
    )
    try:
        with urllib.request.urlopen(req) as resp:
            data = resp.read()
    except urllib.error.HTTPError as e:
        sys.exit(f"Fetch failed: HTTP {e.code} (puzzle not unlocked yet, or session expired?)")
    INPUTS.mkdir(exist_ok=True)
    path.write_bytes(data)
    print(f"Saved {path.relative_to(ROOT)}")
    return path


def new(day: int) -> None:
    sol = DAYS / f"day{day:02}.py"
    if sol.exists():
        print(f"{sol.relative_to(ROOT)} already exists")
    else:
        sol.write_text(TEMPLATE)
        print(f"Created {sol.relative_to(ROOT)}")
    INPUTS.mkdir(exist_ok=True)
    ex = input_path(day, example=True)
    if not ex.exists():
        ex.touch()
        print(f"Created {ex.relative_to(ROOT)} (paste the example here)")
    if os.environ.get("AOC_SESSION") or (ROOT / ".aoc_session").exists():
        fetch(day)


def run(day: int, example: bool) -> None:
    path = input_path(day, example)
    if not path.exists() or path.stat().st_size == 0:
        sys.exit(f"{path.relative_to(ROOT)} is missing or empty — run `aoc fetch {day}` or paste the input in")
    data = path.read_text().rstrip("\n")
    mod = importlib.import_module(f"aoc2026.days.day{day:02}")
    print(f"Day {day}{' (example)' if example else ''}")
    for name in ("part1", "part2"):
        fn = getattr(mod, name, None)
        if fn is None:
            continue
        t = time.perf_counter()
        ans = fn(data)
        ms = (time.perf_counter() - t) * 1000
        print(f"  {name}: {ans}   ({ms:.1f} ms)")


def main() -> None:
    argv = sys.argv[1:]
    if not argv or argv[0] not in {"new", "fetch", "run"}:
        argv = ["run", *argv]
    p = argparse.ArgumentParser(prog="aoc", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["new", "fetch", "run"])
    p.add_argument("day", nargs="?", type=int)
    p.add_argument("-e", "--example", action="store_true", help="use the example input")
    args = p.parse_args(argv)
    day = args.day or default_day()
    if args.cmd == "new":
        new(day)
    elif args.cmd == "fetch":
        fetch(day)
    else:
        run(day, args.example)
