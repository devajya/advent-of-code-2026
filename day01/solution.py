"""Advent of Code 2026, day 1."""
from collections import Counter
from operator import itemgetter
import heapq
import math


def part1(data: str):
    nums = [int(x) for x in data.splitlines()]
    top_3 = Counter(nums).most_common(3)
    ans = math.prod([n for n, v in top_3])
    return ans

def part2(data: str):
    nums = [int(x) for x in data.splitlines()]
    bottom_3 = heapq.nsmallest(3, Counter(nums).items(), key=itemgetter(1))
    ans = math.prod([n for n, v in bottom_3])
    return ans
