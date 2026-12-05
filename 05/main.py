with open("input.txt") as f:
    operations = [c.strip("[]") for c in f.read().split()]

def apply(op, value):
    if op == "oct":
        new = int(oct(value)[2:])
    elif op == "bksp":
        new = value // 10
    elif op.startswith("*"):
        a = int(op[1:])
        new = value * a
    elif op.startswith("/"):
        a = int(op[1:])
        new = value // a
    elif "->" in op:
        a, b = op.split("->")
        new = int(str(value).replace(a, b))
    else:
        new = int(str(value) + op) if value != 0 else int(op)

    if new > 9999:
        return value
    return new

 # part 1

reachable = {0}
current = {0}
for _ in range(3):
    next_level = set()
    for value in current:
        for op in operations:
            next_level.add(apply(op, value))
    current = next_level
    reachable |= next_level

print(sum(reachable))

 # part 2

reachable = {0}
current = {0}
while current:
    next_level = set()
    for value in current:
        for op in operations:
            next_level.add(apply(op, value))
    next_level -= reachable
    reachable |= next_level
    current = next_level

print(sum(reachable))