#Check whether a string is palindrome or not

str1 = input("Enter a string:")
str2 = str()
i = len(str1)

while i>0:
    str2+=str1[i-1]
    i-=1
if str1 == str2:
    print("The entered string is a palindrome.")
else:
    print("The entered string is not a palindrome.")