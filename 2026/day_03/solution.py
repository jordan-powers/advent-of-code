from pathlib import Path
from collections import defaultdict

USE_SAMPLE_INPUT = False
in_path = Path.cwd() / 'input.txt'

if USE_SAMPLE_INPUT:
    input = """
#######
#######
#######
#######
#######
#######
#######
""".strip()
else:
    with in_path.open("r") as inf:
        input = inf.read().strip()

grid = [[c == '#' for c in row] for row in input.split('\n')]

def check_square(pt, dist):
    try:
        return grid[pt[0]][pt[1]] \
            and grid[pt[0] + dist][pt[1]] \
            and grid[pt[0]][pt[1] + dist] \
            and grid[pt[0] + dist][pt[1] + dist]
    except IndexError:
        return False

squares = 0
for r, row in enumerate(grid):
    for c in range(len(row)):
        for d in range(0, len(row) - c):
            if check_square((r, c), d+1):
                squares += 1

print("Part 1", squares)

def check_square_2(pt1, pt2):
        dr = pt2[0] - pt1[0]
        dc = pt2[1] - pt1[1]
        points = (pt1, pt2, (pt1[0] + dc, pt1[1] - dr), (pt2[0] + dc, pt2[1] - dr))

        for point in points:
            if point[0] < 0 or point[0] >= len(grid):
                return False
            if point[1] < 0 or point[1] >= len(grid[0]):
                return False
            if grid[point[0]][point[1]] == False:
                return False
        return True

RED = "\033[31m"
RESET = "\033[0m"

def print_square(pt1, pt2):
    dr = pt2[0] - pt1[0]
    dc = pt2[1] - pt1[1]
    points = (pt1, pt2, (pt1[0] + dc, pt1[1] - dr), (pt2[0] + dc, pt2[1] - dr))

    for r, row in enumerate(grid):
        for c, tree in enumerate(row):
            if (r, c) in points:
                print(RED, end='')
            if tree:
                print('#', end='')
            else:
                print('.', end='')
            if (r, c) in points:
                print(RESET, end='')
        print()
    print()

squares = 0
for r, row in enumerate(grid):
    for c in range(len(row)):
        for r2 in range(r, len(grid)):
            for c2 in range(c+1, len(row)):
                if grid[r2][c2]:
                    if check_square_2((r, c), (r2, c2)):
                        #print_square((r, c), (r2, c2))
                        squares += 1

print("Part 2", squares)
