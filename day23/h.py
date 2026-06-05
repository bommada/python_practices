def func():
    print('func started..')
    for i in range(5):
        print(i)
        if i==3:
            return i
    print('func ended..')

x = func()
print(x)