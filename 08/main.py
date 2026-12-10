seed = list("ntrhmspb")
start=1383
l=16

i=0
while len(seed) < start + l:
    seed.extend(seed[i:2*i+1][::-1])
    i += 1
print(''.join(seed[start-1:start-1+l]))

# TODO: part 2 (string to long to just generate)