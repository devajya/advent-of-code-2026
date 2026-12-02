"""Advent of Code 2026, day 2."""
from collections import defaultdict

def get_distances():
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
    ...
