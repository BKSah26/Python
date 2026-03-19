num1 = int(input("Enter 1st number:"))
num2 = int(input("Enter 2nd number:"))

if num2 == 0:
    raise Exception("Divisor cannot be zero.")   #raises an exception
else:
    div = num1/num2
    print(div)