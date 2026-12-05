"""Advent of Code 2026, day 4."""

def solve(barcode: str):
     for inst_len in range(1, len(barcode)+1):
        seen = [None] * inst_len
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            slot = i % inst_len
            if seen[slot] is None:
                seen[slot] = c
            if seen[slot] != c:
                break
        
        else:
            return inst_len
            
            

def part1(data: str):
    arr = data.splitlines()
    ans = sum([solve(barcode) for barcode in arr])
    return ans
    


def part2(data: str):
    barcode = ''.join(data.splitlines())
    return solve(barcode)

