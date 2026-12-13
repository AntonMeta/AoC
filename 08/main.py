 # part 1

seed = list("ntrhmspb")
n = len(seed)
start=1383
l=16

i=0
while len(seed) < start + l:
    seed.extend(seed[i:2*i+1][::-1])
    i += 1
print(''.join(seed[start-1:start-1+l]))

 # part 2
from math import isqrt

seed = seed[:n]
start = start + 100000000000000

def char_at(p):
    while p >= n:
        N = max(1, isqrt(2 * (p - n)))
        while n + N * (N + 1) // 2 <= p:
            N += 1
        while N > 1 and n + (N - 1) * N // 2 > p:
            N -= 1
        j = p - (n + (N - 1) * N // 2)
        p = 2 * N - 2 - j
    return seed[p]

print(''.join(char_at(start - 1 + k) for k in range(l)))