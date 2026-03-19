#map function

def factorial(n):
    fact = 1
    i = 1
    while i <= n:
        fact=fact*i
        i+=1
    return fact
l1 = [1, 2, 3, 4, 5]
l2 = map(factorial, l1)
print(type(l2))
print(list(l2))