num = int(input("enter a number: "))
factorial = 1
if num < 0:
    print("ffffffff")
elif num == 0:
    print("factorioal of 0 is 1")
else:
    for i in range(1, num+1):
        factorial = factorial*i
    print(f'The factorial of {num} is {factorial}')            