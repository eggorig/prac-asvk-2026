class Desc:
	def __set_name__(self, owner, name):
		self.name = name
	def __get__(self, obj, cls):
		match self.name:
			case 'h':
				return obj.w
			case 's':
				return obj.w ** 2
			case 'center':
				return (obj.x + obj.w/2, obj.y + obj.w/2)
	def __set__(self, obj, val):
		match self.name:
			case 'h':
				obj.w = val
			case 's':
				pass
			case 'center':
				if len(val) == 2:
					obj.x = val[0] - obj.w/2
					obj.y = val[1] - obj.w/2
				elif len(val) == 4:
					obj.x = val[0] + val[2] - obj.w/2
					obj.y = val[1] + val[3] - obj.w/2

class Square:
	__match_args__ = 'x', 'y', 'w'
	h = Desc()
	s = Desc()
	center = Desc()
	def __init__(self, x, y, w):
		self.x = x
		self.y = y
		self.w = w
