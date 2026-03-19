#factorial using while loop

def factorial(n):
    i = 1
    fact = 1
    while i<=n:
        fact=fact*i
        i+=1
    print("The factorial of the entered no. is", fact)

num = int(input("Enter number:"))
factorial(num)