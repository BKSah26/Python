#List Functions
l1 = [2, 4, 8, 6, 12, 2, 10, 14, 16, 2, 30]
l2 = [24, 28, 26]

print(len(l1), "len()")   #returns the length of the list

l1.append(20)   #adds an element to the end of the list
print(l1, ".append()")
l1.insert(2, 22)   #adds an element at the specified index
print(l1, ".insert()")
l1.extend(l2)   #adds another list to the parent list
print(l1, ".extend")

print(l1.count(2), ".count()")   #counts the no. of times the entered element is present in the list
print(l1.index(4), ".index()")   #returns the index value of the searched element

l1.remove(14)   #removes the entered element from the string
print(l1, ".remove()")   
l1.pop()   #either removes the last element, or removes the element of the index passed as parameter to the pop function
print(l1, ".pop()")   

l1.reverse()   #reverses the order of the list
print(l1, ".reverse()")   
l1.sort()   #sorts the list
print(l1, ".sort()")
l3 = sorted(l1)
print(l3, "sorted()")

print(min(l1), "min()")   #returns the smallest value in the list
print(max(l1), "max()")   #returns the largest value in the list
print(sum(l1), "sum()")   #returns the sum of all the numbers in the list