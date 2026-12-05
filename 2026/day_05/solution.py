from pathlib import Path
from collections.abc import Callable
from abc import ABC, abstractmethod
from queue import Queue

USE_SAMPLE_INPUT = False
in_path = Path.cwd() / 'input.txt'

if USE_SAMPLE_INPUT:
    input = """
[9] [*9] [/2] [1->9] [oct] [bksp]
""".strip()
else:
    with in_path.open("r") as inf:
        input = inf.read().strip()

class Op(ABC):
    @abstractmethod
    def is_noop(self, value: int) -> bool:
        pass

class Append(ABC):
    def __init__(self, value: int):
        self.value = value

    def __call__(self, x: int) -> int:
        return (x * 10) + self.value

    def is_noop(self, value: int):
        return False

    def __repr__(self):
        return f'Append({self.value})'

class Multiply:
    def __init__(self, value: int):
        self.value = value

    def __call__(self, x: int) -> int:
        return x * self.value

    def is_noop(self, value: int):
        return value == 0

    def __repr__(self):
        return f'Multiply({self.value})'

class Divide:
    def __init__(self, value: int):
        self.value = value

    def __call__(self, x: int) -> int:
        return x // self.value

    def is_noop(self, value: int):
        return value == 0

    def __repr__(self):
        return f'Divide({self.value})'

class Replace:
    def __init__(self, a: int, b: int):
        self.a = str(a)
        self.b = str(b)

    def __call__(self, x: int) -> int:
        return int(str(x).replace(self.a, self.b))

    def is_noop(self, value: int):
        return self.a not in str(value)

    def __repr__(self):
        return f'Replace({self.a}, {self.b})'

class Oct:
    def __call__(self, x: int) -> int:
        return int(f'{x:o}')

    def is_noop(self, value: int):
        return value < 8

    def __repr__(self):
        return f'Oct()'

class Bksp:
    def __call__(self, x: int) -> int:
        return x // 10

    def is_noop(self, value: int):
        return value == 0

    def __repr__(self):
        return f'Bksp()'

buttons: list[Callable[[int], int]] = set()

for button in input.strip().split('] ['):
    button = button.replace('[', '').replace(']', '')
    if button == 'oct':
        buttons.add(Oct())
    elif button == 'bksp':
        buttons.add(Bksp())
    elif '->' in button:
        a, b = button.split('->')
        buttons.add(Replace(int(a), int(b)))
    elif button.startswith('*'):
        buttons.add(Multiply(int(button[1:])))
    elif button.startswith('/'):
        buttons.add(Divide(int(button[1:])))
    else:
        buttons.add(Append(int(button)))

print(input)
for b in buttons:
   print(b)

reachable: set[int] = set()

def explore(value, depth, ops = []):
    #print(value, ops)
    reachable.add(value)
    if depth == 0:
        return

    for b in buttons:
        if b.is_noop(value):
            continue
        # if (value == b(value)) != b.is_noop(value):
        #     print(b, value, b(value))
        #     exit()
        explore(b(value), depth-1, ops + [b])


explore(0, 3)

#print(sorted(reachable))

print("Part 1", sum(reachable))

reachable = set()
def explore_dfs(value):
    q = Queue()
    q.put((0, []))

    while not q.empty():
        value, ops = q.get()

        #print(value, ops)

        for b in buttons:
            if b.is_noop(value):
                continue
            new_value = b(value)
            if new_value > 9999:
                continue
            if new_value in reachable:
                continue
            reachable.add(new_value)
            q.put((new_value, ops + [b]))

explore_dfs(0)
print("Part 2", sum(reachable))
