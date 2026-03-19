#Tuple Functions

tup1 = (16, 25, 9, 16, 1, 4, 25)

print(len(tup1), "len()")   #returns the length of the tuple

print(tup1.count(9), ".count()")   #returns the occurance of the serached element in a tuple
print(tup1.index(9), ".index()")   #returns the position of the searched element in a tuple

tup2 = sorted(tup1)   #sorts the tuple and returns the sequence in the form of a list
print(tup2, "sorted()")

print(min(tup1), "min()")   #returns the smallest value in the tuple
print(max(tup1), "max()")   #returns the largest value in the tuple
print(sum(tup1), "sum()")   #returns the sum of all the values in the tuple