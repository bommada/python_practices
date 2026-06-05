def func1():
    print('func1')
    return 10

def func2():
    print('func2')
    return 'xyz'

def func3():
    print('func3')
    return None

print(func1() and func2() and func3())
