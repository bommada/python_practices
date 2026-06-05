i=10
j=20
def func():
	global i,j
	i=100
	j=200
	print(i)
	print(j)
	
		
func()
print()
print(i)
print(j)