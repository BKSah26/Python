#program that returns the frequency of each character in a user entered string
str1 = input("Enter string:")
dic = dict()
for ch in str1:
    if ch in dic:
        dic[ch] +=1
    else:
        dic[ch] = 1
for keys in dic:
    print(keys, ":", dic[keys])