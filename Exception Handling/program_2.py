num1 = int(input("Enter 1st number:"))
num2 = int(input("Enter 2nd number:"))
assert (num2!=0), "Divisor cannot be zero."   #causes an AssertionError
div = num1/num2
print(div)