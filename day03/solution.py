"""Advent of Code 2026, day 3."""

def validate(data, rotation_enabled):
    points = {(i, j) for i, row in enumerate(data.splitlines()) for j, point in enumerate(row) if point == "#"}
    ans = 0
    for (x1, y1) in points:
        for (x2, y2) in points:
            dx, dy = x2 - x1, y2 - y1
            if dx <= 0 or dy < 0:
                continue
            if dy and not rotation_enabled:  # part 1: axis-aligned only
                continue
            if (x1 + dx - dy, y1 + dy + dx) in points and (x1 - dy, y1 + dx) in points:
                ans += 1
    return ans


def part1(data: str):
    return validate(data, False)


def part2(data: str):
    return validate(data, True)
