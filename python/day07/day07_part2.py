import re

import numpy as np

names = {}
eqs = []


def col(name):
    if name not in names:
        names[name] = len(names)
    return names[name]


for line in open("../../data/day07-part02.txt"):
    line = line.strip()
    if not line:
        continue
    if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
        eqs.append(({col(m[1]): 1}, (int(m[2]), int(m[3]))))
    elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
        eqs.append(({col(m[1]): 1, col(m[4]): -1}, (int(m[2]), int(m[3]))))
    elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
        eqs.append(({col(m[1]): 2, col(m[2]): -1, col(m[3]): -1}, (0, 0)))
    else:
        raise ValueError(f"unparsed line: {line!r}")


A = np.zeros((len(eqs), len(names)))
B = np.zeros((len(eqs), 2))

for i, (coeffs, rhs) in enumerate(eqs):
    for j, c in coeffs.items():
        A[i, j] = c
    B[i] = rhs

X, _, _, _ = np.linalg.lstsq(A, B, rcond=None)
x, y = X[names["X"]]
print(f"{round(x)},{round(y)}")
