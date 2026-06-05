def isEvenorOdd(n):
    if n<=0:
        print('Not a valid Number')
        return None
    
    if n%2==0:
        print('Even Number')
    else:
        print('Odd Number')


num=int(input('Please enter a number:'))

isEvenorOdd(num)




