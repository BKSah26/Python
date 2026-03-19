#program to count the occurence of a word in a string without using count function
str1 = "Python is fun and interesting to learn."
str2 = input("Enter a string:")
l1 = len(str1)
l2 = len(str2)
count = 0
for i in range(l1):
    if l2 > 1:
        if str2[0] == str1[i]:
            for j in range(1, l2):
                if str2[j] == str1[i + 1]:
                    count += 1
    elif l2 == 1:
        if str2[0] == str1[i]:
            count += 1
print(count)