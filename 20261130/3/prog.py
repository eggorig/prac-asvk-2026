import sys
import struct

head = sys.stdin.buffer.read(44)
if len(head) < 44:
    print("NO")
else:
    riff, size, wave, fmt, length, typ, channels, rate, rate2, bits_, bits, data, data_size = struct.unpack("<4sI4s4sIHHIIHH4sI", head)
    if riff != b"RIFF" or wave != b"WAVE" or fmt != b"fmt " or data != b"data":
        print("NO")
    else:
        print(f"Size={size}, Type={typ}, Channels={channels}, Rate={rate}, Bits={bits}, Data size={data_size}")

