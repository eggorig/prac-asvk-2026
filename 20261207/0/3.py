class Doubleton(type):
	_instances = []
	_index = 0
	def __call__(cls, *args, **kwargs):
		if len(cls._instances) < 2:
			obj = super().__call__(*args, **kwargs)
			cls._instances.append(obj)
			return obj
		obj = cls._instances[cls._index % 2]
		cls._index += 1
		return obj
		
