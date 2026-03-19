#program to check whether user entered number is prime
n = int(input("Enter a number to check:"))
if n < 1:
    print("Number is less than 1.")
elif n == 1:
    print("1 is neither prime, nor composite.")
elif n > 1:
    for i in range(2, n // 2 + 1):
        if n % i == 0:
            print(n, "is not a prime number.")
            break
    else:
        print(n, "is a prime number.")
