from pathlib import Path
from collections import defaultdict

USE_SAMPLE_INPUT = True
in_path = Path.cwd() / 'input.txt'

if USE_SAMPLE_INPUT:
    input = """
0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2
""".strip()

else:
    with in_path.open("r") as inf:
        input = inf.read().strip()

sections = input.split("\n\n")
blocks = {}
for block in sections[:-1]:
    lines = block.split("\n")
    bid = int(lines[0][:-1])
    block = lines[1:]
    blocks[bid] = blocks

regions = []

for line in sections[-1].split("\n"):
    size, counts = line.split(":")
    a, b = size.split("x")
    a = int(a)
    b = int(b)

    counts = {bid: count for bid, count in enumerate(counts.split())}

    regions.append(((a, b), counts))


for bid, block in blocks.items():
    print("bid:", bid)
    print("\n".join(bin(b).rjust(7) for b in block))
    print()

for region in regions:
    print(region)
