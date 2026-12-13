import sys
import math

ops = {
    'add': lambda a, b: a + b,
    'sub': lambda a, b: a - b,
    'mul': lambda a, b: a * b,
    'div': lambda a, b: a / b if b != 0 else math.inf
}

cmp = {
    'ifeq': lambda a, b: a == b,
    'ifne': lambda a, b: a != b,
    'ifgt': lambda a, b: a > b,
    'ifge': lambda a, b: a >= b,
    'iflt': lambda a, b: a < b,
    'ifle': lambda a, b: a <= b
}

coms = []
labels = {}

for line in sys.stdin:
    p = line.split()
    if p and p[0][-1] == ':':
        labels[p[0][:-1]] = len(coms)
        p = p[1:]
    match p:
        case ['stop'] | ['out', _] | ['store', _, _]:
            coms.append(p)
        case [op, _, _, _] if op in ops or op in cmp:
            coms.append(p)

for cmd in coms:
    if cmd[0] in cmp and cmd[3] not in labels:
        sys.exit()

vals = {}
i = 0
while i < len(coms):
    cmd = coms[i]
    i += 1
    match cmd:
        case ['stop']:
            break
        case ['out', s]:
            print(vals.get(s, 0.0))
        case ['store', num, p]:
            try:
                vals[p] = float(num)
            except ValueError:
                vals[p] = 0.0
        case [op, a, b, p]:
            if op in ops:
                vals[p] = ops[op](vals.get(a, 0.0), vals.get(b, 0.0))
            elif op in cmp:
                if cmp[op](vals.get(a, 0.0), vals.get(b, 0.0)):
                    i = labels[p]

