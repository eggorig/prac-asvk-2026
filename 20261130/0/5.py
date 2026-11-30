import sys
from pathlib import Path
from binascii import hexlify

with Path(sys.argv[1]).open(sys.argv[1]) as f:
	while ch := f.read(16):
		print(ch)
