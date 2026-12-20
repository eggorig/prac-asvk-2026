import asyncio
import random

async def merge(A1, B, start, middle, finish, event_in1, event_in2, event_out):
    await event_in1.wait()
    await event_in2.wait()

    i, j = start, middle
    for k in range(start, finish):
        if j == finish or (i < middle and A1[i] <= A1[j]):
            B[k] = A1[i]
            i += 1
        else:
            B[k] = A1[j]
            j += 1
    event_out.set()

async def mtasks(A):
    A1 = A.copy()
    B = [None] * len(A)
    n = len(A)
    ready = asyncio.Event()
    ready.set()
    events = [ready] * (n + 1)
    tasks = []
    size = 1
    while size < n:
        for start in range(0, n, 2 * size):
            middle = min(start + size, n)
            finish = min(start + 2 * size, n)
            e = asyncio.Event()
            tasks.append(merge(A1, B, start, middle, finish, events[start], events[middle], e))
            events[start] = e
        A1, B = B, A1
        size *= 2
    return tasks, A1

import sys
exec(sys.stdin.read())
