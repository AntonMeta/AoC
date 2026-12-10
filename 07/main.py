import re, numpy as np

lines = open("input.txt").read().splitlines()
s = set()
for l in lines:
    for w in re.findall(r'\b[A-Z]+\b', l):
        s.add(w)
names = sorted(s)
idx = {}
for i, n in enumerate(names):
    idx[n] = i
A, b = [], []

def eq(terms, x, y):
    row = np.zeros(len(names))
    for n, c in terms:
        row[idx[n]] += c
    A.append(row); b.append((x, y))

for l in lines:
    if m := re.fullmatch(r'(\w+) is at (-?\d+),(-?\d+)', l):
        eq([(m[1], 1)], int(m[2]), int(m[3]))
    elif m := re.fullmatch(r'(\w+) is ([+-]\d+),([+-]\d+) from (\w+)', l):
        eq([(m[1], 1), (m[4], -1)], int(m[2]), int(m[3]))
    elif m := re.fullmatch(r'(\w+) is between (\w+) and (\w+)', l):
        eq([(m[1], 2), (m[2], -1), (m[3], -1)], 0, 0)

sol = np.linalg.lstsq(np.array(A), np.array(b, float))[0]
print(*np.round(sol[idx['SHOVEL']]).astype(int))   # część 1
print(*np.round(sol[idx['X']]).astype(int))        # część 2