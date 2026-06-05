def func():
	i=100
	global i
	i=100
	print(i)
			
func()
print()
print(i)