def func(a):
    if a:
        return 1
        return 4
    else:
        return 5
        return 2
    return 6
    return 3
    return 10

print(func(True))
print(func(False))
print(func('abc'))
print(func(''))
print(func(0))
