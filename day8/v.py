i=10
j=20
def func():
	k=100
	l=200
	print(i)
	print(j)
	print(k)
	print(l)
	del k 
		
func()
print()
print(i)
print(j)