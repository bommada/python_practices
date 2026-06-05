i=10

def func():
	global i
	print(i)
	i=100
		
func()
print()
print(i)