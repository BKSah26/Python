#String with multiple words taken as input from user and capitalize the first letter of each word forming a new string

str1 = input("Enter a string:")
str2 = str()

i = 0
while i < len(str1):
    if i == 0:
        str2+=str1[i].upper()
        i+=1
    elif str1[i].isspace():
        str2+=" "+str1[i+1].upper()
        i+=2
    else:
        str2+=str1[i]
        i+=1
print("Old string:", str1)
print("New string:", str2)