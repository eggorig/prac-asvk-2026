import asyncio

async def squarer(x):
	return x ** 2

async def doubler(x):
	return x * 2
	
async def main(x, y):
	sq = await asyncio.gather(squarer(x), squarer(y))
	db = await asyncio.gather(doubler(sq[0]), doubler(sq[1]))
	print(db[0], db[1])

asyncio.run(main(2, 3))
