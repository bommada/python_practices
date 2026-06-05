num = int(input('Please enter a number:'))

def isDivisible(n):
    if not n:
        print('Entered Number is Zero, Invalid')
        return False

    if n<0:
        print('Entered Number is Negative, Invalid')
        return False
    
    if n%5==0 and n%15==0:
        return True
    else:
        return False

print(isDivisible(num))
