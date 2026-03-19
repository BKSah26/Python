#Program to find the occurance of each character in a string

str1 = input("Enter a string:")
dict1 = dict()
for i in str1:
    if i in dict1:
        dict1[i]+=1
    elif i not in dict1:
        dict1[i] = 1

for items in dict1:
    print(items, ":", dict1[items])