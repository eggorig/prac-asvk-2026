import sys

text = sys.stdin.buffer.read().decode('utf-8', errors='replace')
data = text.encode('latin1', errors='replace')
res = data.decode('cp1251', errors='replace').replace('\ufffd', '?')

sys.stdout.buffer.write(res.encode('utf-8'))
