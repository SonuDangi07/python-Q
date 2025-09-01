import math

a = int(input("enter coffecient a:"))
b = int(input("enter coffecient b:"))
c = int(input("enter coffecient c:"))

# calucalate formula :
discriminate = b**2 - 4*a*c

if discriminate > 0:
    # tow real and distinct roots
    root1 = (-b + math.sqrt(discriminate)) / (2*a)
    root2 = (-b - math.sqrt(discriminate)) / (2*a)
    print(f"root 1 : {root1}")
    print(f"root 2 : {root2}")
elif discriminate ==0:
    root = -b / (2*a)
    print(f"root: {root}")
else:
     ## complex root
    real_part = -b /  (2*a)
    imaginary_part = math.sqrt(abs(discriminate)) / (2*a)
    print(f"root 1: {real_part} + {imaginary_part}i")
    print(f"root 2: {real_part} + {imaginary_part}i")