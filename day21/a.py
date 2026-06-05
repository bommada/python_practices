def sum_of_numbers(n):
    sum=0
    for e in range(1,n+1):
        sum = sum + e
    return sum

print(sum_of_numbers(int(input('please enter a number:'))))