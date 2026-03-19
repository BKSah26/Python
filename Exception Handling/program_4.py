def factorial(num):
    if num < 0:
        raise Exception
    else:
        fact = 1
        for i in range(1, num+1):
            fact = fact*i
        return fact

try:
    n = int(input("Enter number to find factorial:"))
    print(factorial(n))    
except ValueError:
    print("The entered value must be an integer.")
except Exception:
    print("The entered number must be positive.")
finally:
    print("Program executed successfully.")