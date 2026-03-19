#methods of copying a list

l1 = [10, 20, 30]
l2 = l1
print(id(l1))
print(id(l2))

l1.pop()
print(l1)
print(l2)

#method 1
l1 = [10, 20, 30]
l2 = l1[:]
print(id(l1))
print(id(l2))
l1.pop()
print(l1)
print(l2)

#method 2
l1 = [10, 20, 30]
l2 = list(l1)
print(id(l1))
print(id(l2))
l1.pop()
print(l1)
print(l2)

#method 3
import copy
l1 = [10, 20, 30]
l2 = copy.copy(l1)
print(id(l1))
print(id(l2))
l1.pop()
print(l1)
print(l2)
