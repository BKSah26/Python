def function_1():
    x = 4
    y = 2
    return x+y, x*y
    print(x/y)   #any statement after the return statement is never executed
z = function_1()
print(z)
a, b = function_1()
print(a + b)