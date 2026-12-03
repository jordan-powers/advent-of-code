from pathlib import Path
from collections import defaultdict

USE_SAMPLE_INPUT = False
in_path = Path.cwd() / 'input.txt'

if USE_SAMPLE_INPUT:
    input = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".strip()
else:
    with in_path.open("r") as inf:
        input = inf.read().strip()

freqs = defaultdict(lambda: 0)

for n in input.split('\n'):
    freqs[int(n)] += 1

sfreqs = sorted(freqs.items(), key=lambda x: x[1], reverse=True)
top = sfreqs[:3]

print(top)

print("Part 1", top[0][0] * top[1][0] * top[2][0])

bottom = sfreqs[::-1][:3]
print(bottom)

print("Part 2", bottom[0][0] * bottom[1][0] * bottom[2][0])
