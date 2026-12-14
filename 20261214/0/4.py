import asyncio

async def prod(q1):
	for i in range(5):
		val = f"value_{i}"
		await q1.put(val)
		print(f"prod: put {val} to q1")
		await asyncio.sleep(1)
	await q1.put(None)
	
async def mid(q1, q2):
	while True:
		val = await q1.get()
		if val is None:
			await q2.put(None)
			break
		await q2.put(val)
		print(f"mid: got {val} from q1, put to q2")

async def cons(q2):
	while True:
		val = await q2.get()
		if val is None:
			break
		print(f"cons: got {val} from q2")
	
async def main():
	q1 = asyncio.Queue()
	q2 = asyncio.Queue()
	await asyncio.gather(prod(q1), mid(q1, q2), cons(q2))

asyncio.run(main())
