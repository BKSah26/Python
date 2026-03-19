fh = open("shinchan_3.txt", "r")
str1 = fh.readlines()
str2 = str()
for items in str1:
    items = items.split()
    for words in items:
        print(words, end="#")
    print()
fh.close()