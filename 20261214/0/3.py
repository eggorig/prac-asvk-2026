import asyncio

async def snd(evsnd):
	print("snd: generated evsnd")
	evsnd.set()

async def mid(k, evsnd, evmid0, evmid1):
	await evsnd.wait()
	print(f"mid{k}: received evsnd")
	if k == 0:
		evmid0.set()
		print("mid(0): generated evmid0")
	else:
		evmid1.set()
		print("mid(1): generated evmid1")

async def rcv(evmid0, evmid1):
	await evmid0.wait()
	print('rcv: received evmid0')
	await evmid1.wait()
	print('rcv: received evmid1')

async def main():
	evsnd = asyncio.Event()
	evmid0 = asyncio.Event()
	evmid1 = asyncio.Event()
	tasks = [asyncio.create_task(rcv(evmid0, evmid1)),
	asyncio.create_task(mid(1, evsnd, evmid0, evmid1)),
	asyncio.create_task(mid(0, evsnd, evmid0, evmid1)),
	asyncio.create_task(snd(evsnd))]
	await asyncio.gather(*tasks)

asyncio.run(main())
