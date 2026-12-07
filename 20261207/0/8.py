class C:
	def __init__(self, a, b, c):
		self.a, self.b, self.c = a, b, c
	
while s := input():
	match(C(*s.split())):
		case C(a='q', b='w', c=var):
			print(var)
