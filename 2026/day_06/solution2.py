from pathlib import Path
from collections import defaultdict
from queue import Queue
import math

USE_SAMPLE_INPUT = False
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

#edges: set[tuple[int, int]] = set()

edges: dict[str, set[str]] = defaultdict(set)

for line in input.split('\n'):
    source, dests = line.split('-')
    for dest in dests.split(','):
        #edges.add((int(source), int(dest)))
        edges[source].add(dest)
        edges[dest].add(source)

grid_size = math.sqrt(len(edges.keys()))
assert grid_size % 1 == 0

def bfs_slice(start):
    q: 'Queue[tuple[int, int]]' = Queue()
    q.put((start, 1))
    slice: set[int] = set()
    seen: set[int] = set()
    while not q.empty():
        curr = q.get()
        #print(curr)
        if curr[1] == grid_size:
            slice.add(curr[0])
        else:
            for edge in edges[curr[0]]:
                if not edge in seen:
                    seen.add(edge)
                    q.put((edge, curr[1]+1))
    return slice

corners = set(edge for edge in edges.keys() if len(edges[edge]) == 2)

center: set[int]|None = None
for corner in corners:
    if center is None:
        center = bfs_slice(corner)
    else:
        center.intersection_update(bfs_slice(corner))

print("Part 1", center)
