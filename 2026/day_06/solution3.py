from pathlib import Path
from collections import defaultdict
from queue import Queue
import math

USE_SAMPLE_INPUT = True
in_path = Path.cwd() / 'input.txt'

if USE_SAMPLE_INPUT:
    #     input = """
    # 1-2,6
    # 2-7,3
    # 3-8,4
    # 4-9,5
    # 5-10
    # 7-6,8
    # 9-8,10
    # 11-6,12,16
    # 12-7,13,17
    # 13-8,14,18
    # 14-9,15,19
    # 15-10,20
    # 17-16,18
    # 19-18,20
    # 21-16,22
    # 22-17,23
    # 23-18,24
    # 24-19,25
    # 25-20
    # """.strip()

    input = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
    """.strip()
else:
    with in_path.open("r") as inf:
        input = inf.read().strip()

edges: dict[str, set[str]] = defaultdict(set)

for line in input.split('\n'):
    source, dests = line.split('-')
    for dest in dests.split(','):
        #edges.add((int(source), int(dest)))
        edges[source].add(dest)
        edges[dest].add(source)

grid_size = math.sqrt(len(edges.keys()))
assert grid_size % 1 == 0
grid_size = int(grid_size)

def print_grid(points: dict[str, tuple[int, int]]):
    pp = {v2: v1 for (v1, v2) in points.items()}
    for r in range(grid_size):
        for c in range(grid_size):
            if (r, c) in pp:
                print(f'{pp[r,c]:>2} ', end='')
            else:
                print('?? ', end='')
        print()

corners = [corner for corner in edges.keys() if len(edges[corner]) == 2]

def assign(node: str, points: dict[str, tuple[int, int]]):
    if len(points.keys()) == len(edges.keys()):
        return points

    curr_p = points[node]
    next_points = [
        (curr_p[0] - 1, curr_p[1]),
        (curr_p[0], curr_p[1] + 1),
        (curr_p[0] + 1, curr_p[1]),
        (curr_p[0], curr_p[1] - 1)
    ]

    def valid(p):
        if p[0] < 0 or p[1] < 0:
            return False
        if p[0] >= grid_size or p[1] >= grid_size:
            return False
        if p in points.values():
            return False
        return True
    next_points = [p for p in next_points if valid(p)]

    if len(next_points) == 0:
        return None

    for next_node in edges[node]:
        if next_node in points:
            continue
        for point in next_points:
            result = assign(next_node, points | {next_node: point})
            if result is not None:
                return result

assignment = assign(corners[0], {corners[0]: (0, 0)})

print_grid(assignment)
