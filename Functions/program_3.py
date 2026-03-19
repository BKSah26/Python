#mean of numbers in a list

def mean(list_1):
    sum = 0
    count = 0
    for i in list_1:
        sum+=i
        count+=1
    mean = sum/count
    return mean

l1 = list()
n = int(input("Enter no. of values to be added in the list:"))
i = 0
while i<n:
    num = float(input("Enter value:"))
    l1.append(num)
    i+=1
print("The list is", l1)

data = mean(l1)
print("The mean is", data)