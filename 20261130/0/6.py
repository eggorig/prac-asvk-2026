import sys
import io
from pathlib import Path
from binascii import hexlify

if len(sys.argv) < 2:
	f = sys.stdin.buffer
elif (p := Path(sys.argv[1])).exists():
	f = p.open('rb')
else:
	f = io.BytesIO(sys.argv[1].encode())

with f:
	addr = 0
	while by := f.read(16):
		print(f"{addr:08x}:", hexlify(by, ' ').decode())
		addr += 16
