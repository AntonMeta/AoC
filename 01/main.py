from collections import Counter

with open("input.txt") as f:
    nums = [int(line) for line in f.read().split()]

 # part 1

cnt = Counter(nums)
res = 1

for x, _ in cnt.most_common(3):
    res = res * x

print(res)

# part 2

res = 1
for x, _ in cnt.most_common()[-3:]:
    res = res * x

print(res)