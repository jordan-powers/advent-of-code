from pathlib import Path
from collections import defaultdict
from queue import Queue
import math

USE_SAMPLE_INPUT = False
in_path = Path.cwd() / 'input.txt'

if USE_SAMPLE_INPUT:
        input = """
1-2,6
2-7,3
3-8,4
4-9,5
5-10
7-6,8
9-8,10
11-6,12,16
12-7,13,17
13-8,14,18
14-9,15,19
15-10,20
17-16,18
19-18,20
21-16,22
22-17,23
23-18,24
24-19,25
25-20
    """.strip()

#     input = """
# 7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3
#     """.strip()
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
#print("grid_size", grid_size, len(edges.keys()))
assert grid_size % 1 == 0
grid_size = int(grid_size)

def print_grid(points: dict[str, tuple[int, int]]):
    try:
        l = max(len(k) for k in points.keys())
    except ValueError:
        l = 1
    pp = {v2: v1 for (v1, v2) in points.items()}
    for r in range(grid_size):
        for c in range(grid_size):
            if (r, c) in pp:
                print(pp[r,c].ljust(l), end=' ')
            else:
                print('?'.ljust(l), end=' ')
        print()

def assign(open_set: dict[tuple[int, int], set[int]]):
    assignment: dict[int, tuple[int, int]] = {}
    while len(assignment.keys()) < len(edges.keys()):
        # print()
        # print(open_set)
        # print(assignment)
        #print_grid(assignment)

        grid = min(open_set.keys(), key=lambda x: len(open_set[x]))
        possible_nodes = open_set.pop(grid)

        node = next(iter(possible_nodes))

        assignment[node] = grid
        for possibilities in open_set.values():
            if node in possibilities:
                possibilities.remove(node)

        next_points = [
            (grid[0] - 1, grid[1]),
            (grid[0], grid[1] + 1),
            (grid[0] + 1, grid[1]),
            (grid[0], grid[1] - 1)
        ]

        def valid(p):
            if p[0] < 0 or p[1] < 0:
                return False
            if p[0] >= grid_size or p[1] >= grid_size:
                return False
            if p in assignment.values():
                return False
            return True
        # print(next_points, valid(next_points[0]))
        next_points = [p for p in next_points if valid(p)]

        next_nodes = set(n for n in edges[node] if n not in assignment)
        # print(node, edges[node], next_nodes, next_points)
        for p in next_points:
            if p in open_set:
                open_set[p].intersection_update(next_nodes)
            else:
                open_set[p] = set(next_nodes)
    return assignment

corners = [corner for corner in edges.keys() if len(edges[corner]) == 2]
open_set: dict[tuple[int, int], set[int]] = {(0, 0): set((corners[0],))}
p1 = assign(open_set)
print_grid(p1)

midpoint = (grid_size//2, grid_size//2)
print("Part 1", next(iter(n for n, p in p1.items() if p == midpoint)))

corners = [corner for corner in edges.keys() if len(edges[corner]) == 2]
open_set: dict[tuple[int, int], set[int]] = {
    (0, 0): set(('1267',)),
    (0, 1): set(('133',))
}
p2 = assign(open_set)
#print_grid(p2)
v12 = (p2['2'][0] - p2['1'][0], p2['2'][1] - p2['1'][1])
v13 = (p2['3'][0] - p2['1'][0], p2['3'][1] - p2['1'][1])

print(v12, v13)

def plus(p1, p2):
    return (p1[0] + p2[0], p1[1] + p2[1])

base = (47 - p2['1'][0], 30 - p2['1'][1])

print('1', plus(p2['1'], base), (47, 30))
print('2', plus(p2['2'], base), (29, 59))
print('3', plus(p2['3'], base), (56, 35))

print("Part 2", plus(p2['2026'], base))
