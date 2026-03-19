#Finding smallest no in the list
l1 = list()
n = int(input("Enter number of elements to be added to the list:"))
i = 0
while i<n:
    num = int(input("Enter number:"))
    l1.append(num)
    i+=1

min_value = l1[0]
for i in range(len(l1)):
    if l1[i] < min_value:
        min_value = l1[i]
print("The smallest no in the list is", min_value)