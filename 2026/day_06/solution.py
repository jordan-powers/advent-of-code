from pathlib import Path
from collections import defaultdict

USE_SAMPLE_INPUT = True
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

def remove_node(node: int):
    print("===>", node)
    adjacent = edges.pop(node)
    for adj in adjacent:
        edges[adj].remove(node)

def remove_min_node():
    min_node = None
    for edge in edges.keys():
        if min_node == None or len(edges[edge]) < len(edges[min_node]):
            min_node = edge
    remove_node(min_node)

while len(edges.keys()) > 1:
    for edge, adjacent in edges.items():
       print(edge, ','.join(adjacent))

    remove_min_node()

    print()

print("Part 1", next(iter(edges.keys())))
