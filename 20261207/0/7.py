from annotationlib import get_annotations

class Typed:
	var: str
	
	def __init__(self, var):
		cl = get_annotations(self.__class__)['var']
		if isinstance(var, cl):
			self.var = var
		else:
			raise TypeError(f"Var not {cl}")
