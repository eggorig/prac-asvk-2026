import struct

sz = struct.calcsize('!f3si')
with open('data.bin', 'rb') as f:
	while res := f.read(sz):
		print(*struct.unpack('!f3si', res))
