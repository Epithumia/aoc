from itertools import combinations

with open("2026/input/day03") as f:
    raw = f.read().strip().splitlines()
    width = len(raw[0])
    height = len(raw)
    data = set()
    for rowidx, line in enumerate(raw):
        for colidx, char in enumerate(line):
            if char == "#":
                data.add((rowidx, colidx))

squares = 0
for r, c in data:
    for i in range(1, min(width - c, height - r)):
        if (r + i, c + i) in data and (r + i, c) in data and (r, c + i) in data:
            squares += 1

print("Part 1:", squares)

squares = 0
for (r1, c1), (r2, c2) in combinations(data, 2):
    p1 = min((r1, c1), (r2, c2))
    p2 = max((r1, c1), (r2, c2))
    dy = p2[0] - p1[0]
    dx = p2[1] - p1[1]
    if dx > 0 and (p1[0] + dx, p1[1] - dy) in data and (p2[0] + dx, p2[1] - dy) in data:
        squares += 1

print("Part 2:", squares)
