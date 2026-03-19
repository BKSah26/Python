#program to find the roots of a quadratic equation
import math
print("Enter the coefficients of the equation:")
a = int(input("Enter a:"))
b = int(input("Enter b:"))
c = int(input("Enter c:"))
disc = b**2 - 4*a*c
if a == 0:
    print("Not a quadratic equation.")
else:
    if disc>0:
        print("The roots are real and unequal.")
        root1 = (-b + math.sqrt(disc))/2*a
        root2 = (-b-math.sqrt(disc))/2*a
        print("The roots of the equation are", root1, "and", root2)
    elif disc == 0:
        print("The roots are real and equal.")
        root = (-b)/2*a
        print("The root of the equation is", root)
    else:
        print("The roots are complex and unequal.")