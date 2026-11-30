import random
import struct

eq = [(random.random(), bytes(random.sample(range(5),3)), random.randrange(10000)) for i in range(10)]

with open ('data.bin', 'wb') as f:
	for rec in eq:
		f.write(struct.pack('f3si', *rec))
