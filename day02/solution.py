"""Advent of Code 2026, day 2."""
from collections import defaultdict, Counter

def get_distances():
    # faster method: maps strings/chars to ints and flatmap index into a computed distance arr
    # or numpy ofc
    distances = defaultdict(int)
    for i, c in enumerate("roygbv"):
        for j, d in enumerate("roygbv"):
            distances[(c, d)] = (j-i+6) % 6 or 6
    return distances
            

def part1(data: str):
    distances = get_distances()
    cur = "r"
    ans = 0
    for c in data:
        ans += distances[(cur, c)]
        cur = c 
    return ans


def part2(data: str):
    distances = get_distances()
    cur = "r"
    c = Counter(data)
    ans = 0
    # this string maximizes distances by picking furthest away when possible.
    for t in "rvbgyo":
        if c[t] == 0:
            continue
        d = distances[(cur, t)]
        cur = t
        ans += d + 6*(c[t]-1)
    
    return ans
