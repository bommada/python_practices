i=10
def func():
	print('func')
print(globals())
print()
print(i)
print(globals()['i'])

func()
globals()['func']()