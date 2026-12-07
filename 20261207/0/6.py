s1, s2, s3 = input().split()

while s := input():
	match s.split():
		case [w1, *rest] if w1 == s1 and 'yes' in rest:
			print(1)
		case [w2] if w2 == s2:
			print(2)
		case [w1, *rest, w2] and w1 == s3 and w2 == s2:
			print(3)
