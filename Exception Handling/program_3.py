def factorial(num):
    assert (num>=0)
    fact = 1
    for i in range(1, num+1):
        fact*=i
    return fact

try:    
    n = int(input("Enter number to calculate factorial:"))
    print(factorial(n))
except ValueError:
    print("The inputted value must be an integer.")
except AssertionError:
    print("Factorial can only be calculated for positive numbers.")
finally:
    print("Program executed successfully.")