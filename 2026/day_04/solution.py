from pathlib import Path
from math import ceil

USE_SAMPLE_INPUT = False
in_path = Path.cwd() / 'input.txt'

if USE_SAMPLE_INPUT:
    input = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
""".strip()
else:
    with in_path.open("r") as inf:
        input = inf.read().strip()

class Seq:
    def __init__(self, code: str, seq: int):
        assert seq > 0
        self.code = list(code)
        self.seq = list(code[:seq])

    def check(self):
        itr = ceil(len(self.code) / len(self.seq))
        for i in range(len(self.seq)):
            for j in range(itr):
                code_idx =  j * len(self.seq) + i
                if code_idx >= len(self.code):
                    break
                seq_c = self.seq[i]
                code_c = self.code[code_idx]
                if seq_c == '?' and code_c == '?':
                    continue
                elif seq_c == '?':
                    self.seq[i] = code_c
                elif code_c == '?':
                    self.code[code_idx] = seq_c
                elif seq_c == code_c:
                    continue
                else:
                    return False
        return True

    def __str__(self):
        return f"Seq({''.join(self.code)}, {''.join(self.seq)})"

# s = Seq('rgbrgbrgbr', 3)
# print(s, s.check())

# exit()

def shortest_sequence(code: str) -> Seq:
    assert len(code) > 0
    for i in range(len(code)):
        s = Seq(code, i+1)
        if s.check():
            return s
    return None

total_instructions = 0
for code in input.split('\n'):
    s = shortest_sequence(code)
    total_instructions += len(s.seq)
    #print(code, s)

print("Part 1", total_instructions)

if USE_SAMPLE_INPUT:
    input = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
""".strip()
else:
    with in_path.open("r") as inf:
        input = inf.read().strip()

code = input.replace('\n', '')
seq = shortest_sequence(code)
#print(code, seq)
print("Part 2", len(seq.seq))
