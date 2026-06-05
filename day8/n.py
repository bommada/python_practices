i=10

def func():
	global i
	i=100
	j=200
	print(i)
	print(j)
	
		
func()
print()
print(i)