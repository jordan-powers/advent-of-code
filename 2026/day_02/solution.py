from pathlib import Path
from collections import defaultdict

USE_SAMPLE_INPUT = False
in_path = Path.cwd() / 'input.txt'

if USE_SAMPLE_INPUT:
    input = """
roygbvroygbvroygbv
""".strip()
else:
    with in_path.open("r") as inf:
        input = inf.read().strip()

colors = "roygbv"
input = [colors.index(c) for c in input]

pos = 0
for i in input:
    delta = i - (pos % 6)
    if delta <= 0:
        delta += 6

    #print(pos, i, delta)
    pos += delta

print("Part 1", pos)

instructions = defaultdict(lambda: 0)
for i in input:
    instructions[i] += 1

curr = 0
pos = 0
while True:
    found = False
    for step in range(6, 1, -1):
        next = (curr + step) % 6
        if instructions[next] > 0:
            found = True
            break

    if not found:
        assert all(i == 0 for i in instructions.values())
        break

    curr = next

    instructions[curr] -= 1
    pos += step

print("Part 2", pos)
