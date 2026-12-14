import asyncio

async def squarer(x):
	return x ** 2

async def doubler(x):
	return x * 2
	
async def main(x, y):
	async with asyncio.TaskGroup() as tg:
		t1 = tg.create_task(squarer(x))
		t2 = tg.create_task(squarer(y))
	sq = [t1.result(), t2.result()]
	async with asyncio.TaskGroup() as tg:
		t3 = tg.create_task(doubler(sq[0]))
		t4 = tg.create_task(doubler(sq[1]))
	db = [t3.result(), t4.result()]
	print(db)

asyncio.run(main(2, 3))
