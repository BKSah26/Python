#program that returns the factorial of number entered by user
def factorial(x):
    i = 1
    fact = 1
    while i <= n:
        fact = fact*i
        i+=1
    return fact
n = int(input("Enter number:"))
fact = factorial(n)
print("The factorial of the entered number is", fact)
