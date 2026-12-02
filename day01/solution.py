"""Advent of Code 2026, day 1."""
from collections import Counter

def part1(data: str):
    nums = [int(x) for x in data.splitlines()]
    top_3 = Counter(nums).most_common(3)
    ans=1    
    for num, count in top_3:
        ans*=num
    return ans

def part2(data: str):
    ...
