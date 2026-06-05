def sum_of_natural_num(n):
    i=1
    sum=0
    while i<=n:
        sum+=i
        i+=1
    return sum

print(sum_of_natural_num(int(input('Please enter a number:'))))