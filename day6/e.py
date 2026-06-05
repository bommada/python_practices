i=10
j=20
k=j

def func():
	print('inside func..')

print(id(func))
func=k
print(id(j))
print(id(k))
print(id(func))


