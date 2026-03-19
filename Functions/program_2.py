#Parameters

#Sum of first n natural numbers

def addnum(n):
    sum = 0
    for i in range(1, n):
        sum+=i
    return sum

num = int(input("Enter number:"))
print(addnum(num))