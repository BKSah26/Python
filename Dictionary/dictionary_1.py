#Traversing a dictionary
#for loop
dict1 = {"Apple": "Red", "Mango": "Yellow", "Banana": "Yellow"}
for items in dict1:
    print(items, ":", dict1[items])

#while loop
l1 = list()
for items in dict1:
    l1.append(items)
i = 0
while i < len(l1):
    print(l1[i], ":", dict1[l1[i]])
    i+=1