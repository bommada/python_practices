def func():
	j=i+1
	global i
	i=100
	print(i)
			
func()
print()
print(i)