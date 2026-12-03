with open("input.txt") as f:
    forest = f.read().splitlines()

n = len(forest)

 # part 1

res = 0
for i in range(n):
    for j in range(n):
        if forest[i][j] == '#':
            for x in range(j+1,n):
                    if forest[i][x] == '#':
                        if i+x-j< n and forest[i+x-j][j] == '#' and forest[i+x-j][x] == '#':
                            res+= 1

print(res)

 # part 2

trees=[]
for i in range(n):
    for j in range(n):
        if forest[i][j] == '#':
            trees.append([i, j])

for x in trees:
    for y in trees:
        dx, dy = y[0] - x[0], y[1] - x[1]
        if dx > 0 and dy > 0 and [y[0]+dy,y[1]-dx] in trees and [x[0] + dy, x[1] - dx] in trees:
                res+=1

print(res)