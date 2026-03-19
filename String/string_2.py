#String Functions ---> 1
str1 = "python is fun to learn."

print(len(str1), "len()")   #prints the length of the string

print(str1.title(), ".title()")   #prints first letter of each word in caps
print(str1.capitalize(), ".capitalize")
print(str1.lower(), ".lower()")   #lowers each and every letter of the string
print(str1.upper(), ".upper()")   #changes each letter of the string to uppercase

print(str1.count("n", 0, len(str1)), ".count()")   #finds the occurance of the searched string
print(str1.find("fun", 0, len(str1)), ".find()")   #returns the index position of the searched string, returns -1 if the substring searched is not found.
print(str1.index("fun", 0, len(str1)), ".index")   #returns the index position of the searched string, gives ValueError if the substring is not found.

print(str1.startswith("python"), ".startswith()")   #checks if the entered string is same as the string in the start of the chosen string
print(str1.endswith("learn."), ".endswith()")   #checks if the entered string is same as the string in the end of the chosen string

print(str1.partition(" "), ".partition()")   #partitions the string into 3 parts, returns the value in the form of a tuple.
print(str1.split(" "), ".split()")   #partitions the string depending upon the entered value, returns the value in the form of a list.