#factorial using for loop

def factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact*=i
    return fact

num = int(input("Enter number:"))
data = factorial(num)
print("The factorail of entered no. is", data)