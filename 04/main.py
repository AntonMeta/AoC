with open("input.txt") as f:
    barcodes = f.read().splitlines()

 # part 1

res = 0
for barcode in barcodes:
    for k in range(1, len(barcode) + 1):
        seen = {}
        isOk = True
        for i in range(len(barcode)):
            c = barcode[i]
            if c == '?':
                continue
            r = i%k
            if r in seen and seen[r] != barcode[i]:
                isOk = False
                break
            seen[r] = c
        if isOk:
            res += k
            break

print(res)

 # part 2

barcode = "".join(barcodes)
for k in range(1, len(barcode) + 1):
    seen = {}
    isOk = True
    for i in range(len(barcode)):
        c = barcode[i]
        if c == '?':
            continue
        r = i % k
        if r in seen and seen[r] != barcode[i]:
            isOk = False
            break
        seen[r] = c
    if isOk:
        print(k)
        break