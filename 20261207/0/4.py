match(eval(input()):
	case int(x), *_:
		print(x)
	case *_, str(s):
		print(s)
