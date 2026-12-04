"""Advent of Code 2026, day 3."""

def part1(data: str):
    forest = data.splitlines()
    m = len(forest)
    n = len(forest[0])
    ans = 0
    
    for i in range(m):
        for j in range(n):
            spot = forest[i][j]
            if not spot == "#":
                continue
            for k in range(1, max(m, n)):
                if i+k >= m or j+k >= n:
                    break
                if forest[i][j+k] == "#" and forest[i+k][j] == "#" and forest[i+k][j+k] == "#":
                    ans += 1
    return ans


def part2(data: str):
    ...
