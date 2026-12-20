import asyncio

stop = asyncio.Event()

async def writer(q, delay):
    i = 0
    while not stop.is_set():
        await asyncio.sleep(delay)
        if stop.is_set():
            break
        await q.put(f"{i}_{delay}")
        i += 1

async def stacker(q, stack):
    while not stop.is_set():
        await stack.put(await q.get())

async def reader(stack, n, delay):
    for i in range(n):
        await asyncio.sleep(delay)
        print(await stack.get())
    stop.set()

async def main():
    d1, d2, d3, n = eval(input())
    q = asyncio.Queue()
    stack = asyncio.LifoQueue()
    asyncio.create_task(writer(q, d1))
    asyncio.create_task(writer(q, d2))
    asyncio.create_task(stacker(q, stack))
    await reader(stack, n, d3)

asyncio.run(main())
