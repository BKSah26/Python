#Exponent

def power(base, power):
    exponent = base**power
    return exponent

b = int(input("Enter base value:"))
p = int(input("Enter power value:"))
exp = power(b, p)
print(exp)