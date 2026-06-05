i=10

def func(i):
    print(i)
    i=100
    del i
    print(i)

def func2():
    i=200
    j=300
    del i
    print(j)

func2()
