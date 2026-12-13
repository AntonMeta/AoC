S = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL', '#': ''}
D = [(-1, 0, 'U', 'D'), (1, 0, 'D', 'U'), (0, -1, 'L', 'R'), (0, 1, 'R', 'L')]
COST = dict(zip('|-F7LJ', (2, 3, 5, 7, 11, 13)))

board = open("input.txt").read().split()
opt = {(r, c): set(COST) if ch == '.' else {ch}
       for r, row in enumerate(board) for c, ch in enumerate(row)}

changed = True
while changed:
    changed = False
    for (r, c), shapes in opt.items():
        if shapes == {'#'}:
            continue
        ok = {s for s in shapes if all(
            any((d in S[s]) == (back in S[n]) for n in opt.get((r + dr, c + dc), '#'))
            for dr, dc, d, back in D)}
        if ok != shapes:
            opt[r, c], changed = ok, True

print(sum(COST[s] * (1 + r + 1000 * c)
          for (r, c), v in opt.items() if len(v) == 1
          for s in v if s != '#'))