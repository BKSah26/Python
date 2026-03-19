#String Functions ---> 2

str1 = "     pythonmykvs2014     "
str2 = "--"

print(str1.islower(), ".islower()")   #checks whether each letter of the string is in lowercase
print(str1.isupper(), ".isupper()")   #checks whether each letter of the string is in uppercase
print(str1.isalnum(), ".isalnum()")   #checks whether each component of the string is alphanumeric
print(str1.isalpha(), ".isalpha()")   #checks whether each component of the string is an alphabet
print(str1.isdigit(), "isdigit()")   #checks whether each component of the string is numeric
print(str1.isspace(), ".isspace()")   #checks whether each index of the string is an empty space

print(str1.lstrip(), ".lstrip()")   #removes all the blank spaces to the left of first character
print(str1.rstrip(), ".rstrip()")   #removes all the blank spaces to the right of last character
print(str1.strip(), ".strip()")   #removes all the blank spaces to the left of first character and right of last character

print(str1.replace("python", "java"), ".replace('oldstr', 'newstr')")   #replaces the old string with the new string

print(str2.join(str1), ".join()")   #joins two strings
print(str1.join(str2), ".join()")   #joins two strings
