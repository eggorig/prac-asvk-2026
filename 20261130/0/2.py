import pickle

class SerCls:
	def __init__(self, lst, dct, num, st):
		self.lst = lst
		self.dct = dct
		self.num = num
		self.st = st
	


ser = SerCls([1,2,3], {'a': 1}, 42, 'hi')
data = pickle.dumps(ser)
print("Сериализовано", data[:100])

del ser
ser1 = pickle.loads(data)
print('десериализация', ser1)
