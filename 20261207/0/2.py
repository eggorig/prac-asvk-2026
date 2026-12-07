class sole(type):
	def __new__(mcs, name, parents, namespace, **kwargs):
		if len(parents) > 1:
			raise TypeError('> 1')
		return super().__new__(mcs, name, parents, namespace, **kwargs)
