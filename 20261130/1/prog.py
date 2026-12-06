import sys

text = sys.stdin.buffer.read()
n = text[0]
data = text[1:]
l = len(data)

res = sorted(data[round(i * l / n):round((i + 1) * l / n)] for i in range(n))
sys.stdout.buffer.write(text[:1] + b''.join(res))
