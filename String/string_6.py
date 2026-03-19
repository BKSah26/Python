#Program to count the no. of special character in a string entered by the user

str1 = input("Enter string:")
count = 0
for i in str1:
    if i.isalnum() == False:
        count+=1
print(count, "number of special characters are present in the entered string.")