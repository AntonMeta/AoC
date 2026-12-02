with open("input.txt") as f:
    inst = []
    for x in f.read():
        inst.append(x)

 # part 1

road = "roygbvroygbv"
start = "r"
res = 0

for x in inst:
    for y in range(road.find(start)+1, len(road)):
        if x == road[y]:
            res +=y - road.find(start)
            start = x
            break

print(res)

 # part 2
from collections import Counter

cnt= Counter(inst)
res = (sum(cnt.values()) - len(cnt.keys())) * 6 + len(cnt.keys()) * 5

print(res)