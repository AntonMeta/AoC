import copy
with open("input.txt") as f:
    inst = f.read().splitlines()

 # part 1

con = {}
for line in inst:
    a, r = line.split("-")
    a = int(a)
    for x in r.split(","):
        x = int(x)
        con.setdefault(a, set()).add(x)
        con.setdefault(x, set()).add(a)

con2 = copy.deepcopy(con)
while len(con) > 1:
    side = []
    for x in con:
        if len(con[x]) <4:
            side.append(x)
    for x in side:
        for u in con[x]:
            con[u].discard(x)
        del con[x]
print(*con)

# TODO: part 2