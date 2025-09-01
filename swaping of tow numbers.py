  ### swapping of tow numbers by using third varible ###
a = int(input("enter first number: "))
b = int(input("enter second number: "))

print(f"orignal values: a = {a}   b = {b}")

temp = a
a = b
b = temp

print(f"After Swapping: a = {a}   b = {b}")