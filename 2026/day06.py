import heapq
from collections import defaultdict
from functools import cache
from math import sqrt

from frozendict import frozendict

with open("2026/input/day06") as f:
    raw = f.read().strip().splitlines()

    light_field = defaultdict(lambda: set())

    for line in raw:
        parts = line.split("-")
        src = int(parts[0])
        dst = [int(x) for x in parts[1].split(",")]
        for d in dst:
            light_field[src].add(d)
            light_field[d].add(src)

light_field = frozendict({k: frozenset(v) for k, v in light_field.items()})
size = int(sqrt(len(light_field)))

corners = []
for light in light_field:
    if len(light_field[light]) == 2:
        corners.append(light)


@cache
def dijkstra(graph, source):
    seen = defaultdict(lambda: -1)
    bag = []
    heapq.heappush(bag, (0, source))
    while len(bag) > 0:
        distance, current = heapq.heappop(bag)
        if seen[current] == -1:
            seen[current] = distance
            neighbors = list(graph[current])
            for neighbor in neighbors:
                heapq.heappush(
                    bag,
                    (1 + distance, neighbor),
                )
    return seen


center = set(light_field.keys())

for corner in corners:
    distances = dijkstra(light_field, corner)
    candidates = set()
    for light in distances:
        if distances[light] == size - 1:
            candidates.add(light)
    center = center.intersection(candidates)

print("Part 1:", center.pop())

size = size - 1
for corner in corners:
    bottom_left = corner
    bottom_right = None
    distances = dijkstra(light_field, bottom_left)
    for light in corners:
        if distances[light] == size:
            if bottom_right is None:
                bottom_right = light
            else:
                top_left = light
    for light in corners:
        if light not in (top_left, bottom_right, bottom_left):
            top_right = light

    ref = {}
    for i in [1, 2, 3]:
        d1 = dijkstra(light_field, bottom_left)[i]
        d2 = dijkstra(light_field, bottom_right)[i]
        d3 = dijkstra(light_field, top_left)[i]
        x1 = (d1 - d2 + size) // 2
        y1 = (d1 - d3 + size) // 2
        ref[i] = (x1, y1)

    delta12 = (ref[2][0] - ref[1][0], ref[2][1] - ref[1][1])
    delta13 = (ref[3][0] - ref[1][0], ref[3][1] - ref[1][1])
    delta23 = (ref[3][0] - ref[2][0], ref[3][1] - ref[2][1])

    if delta12 == (-18, 29) and delta13[0] == 9 and delta23[0] == 27:
        coord_shift = (47 - ref[1][0], 30 - ref[1][1])
        d1 = dijkstra(light_field, bottom_left)[2026]
        d2 = dijkstra(light_field, bottom_right)[2026]
        d3 = dijkstra(light_field, top_left)[2026]
        x = (d1 - d2 + size) // 2
        y = (d1 - d3 + size) // 2
        print(f"Part 2: {x + coord_shift[0]},{y + coord_shift[1]}")
        break

    top_left = corner
    top_left = None
    for light in corners:
        if distances[light] == size:
            if top_left is None:
                top_left = light
            else:
                bottom_right = light
    for light in corners:
        if light not in (top_left, bottom_right, bottom_left):
            top_right = light

    for i in [1, 2, 3]:
        d1 = dijkstra(light_field, bottom_left)[i]
        d2 = dijkstra(light_field, bottom_right)[i]
        d3 = dijkstra(light_field, top_left)[i]
        x1 = (d1 - d2 + size) // 2
        y1 = (d1 - d3 + size) // 2
        ref[i] = (x1, y1)

    delta12 = (ref[2][0] - ref[1][0], ref[2][1] - ref[1][1])
    delta13 = (ref[3][0] - ref[1][0], ref[3][1] - ref[1][1])
    delta23 = (ref[3][0] - ref[2][0], ref[3][1] - ref[2][1])

    if delta12 == (-18, 29) and delta13[0] == 9 and delta23[0] == 27:
        coord_shift = (47 - ref[1][0], 30 - ref[1][1])
        d1 = dijkstra(light_field, bottom_left)[2026]
        d2 = dijkstra(light_field, bottom_right)[2026]
        d3 = dijkstra(light_field, top_left)[2026]
        x = (d1 - d2 + size) // 2
        y = (d1 - d3 + size) // 2
        print(f"Part 2: {x + coord_shift[0]},{y + coord_shift[1]}")
        break
