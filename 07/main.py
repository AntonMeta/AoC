with open("input.txt") as f:
    inst = f.read().splitlines()

cords = {}
for line in inst[:]:
    if line.find("is at") > 0:
        a, b = line.split(" is at ")
        x, y = b.split(',')
        cords[a] = [float(x), float(y)]
        inst.remove(line)

while inst and not ("SHOVEL" in cords and "X" in cords):
    progress = False
    for line in inst[:]:
        if line.find("is between") > 0:
            a, b = line.split(" is between ")
            p, q = b.split(" and ")
            if p in cords and q in cords and a not in cords:
                cords[a] = [(cords[p][0] + cords[q][0] )/2, (cords[p][1] + cords[q][1] )/2]
                inst.remove(line)
                progress = True
            elif a in cords and q in cords and p not in cords:
                cords[p] = [2* cords[a][0] - cords[q][0], 2* cords[a][1] - cords[q][1]]
                inst.remove(line)
                progress = True
            elif p in cords and a in cords and q not in cords:
                cords[q] = [2* cords[a][0] - cords[p][0], 2*cords[a][1] - cords[p][1] ]
                inst.remove(line)
                progress = True
        elif line.find("from") > 0:
            a, b = line.split(" is ")
            p, q = b.split(" from ")
            x, y = p.split(",")
            dx, dy = float(x), float(y)
            if q in cords and a not in cords:
                cords[a] = [cords[q][0] + dx, cords[q][1] + dy]
                inst.remove(line)
                progress = True
            elif a in cords and q not in cords:
                cords[q] = [cords[a][0] - dx, cords[a][1] - dy]
                inst.remove(line)
                progress = True
    if not progress:
        break

print(*cords['SHOVEL'])
# TODO: part 2 - print(cords['X'])