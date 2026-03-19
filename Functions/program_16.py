from math import pi as p
def f1(p = 4):
    print(p*2)
    return p
print(p)
p = 2
p = f1()
print(p)
p = f1(10)
print(p)