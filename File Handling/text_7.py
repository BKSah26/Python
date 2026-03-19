fh = open("shinchan_1.txt", "r")
line_count = 0
word_count = 0
chr_count = 0

data_1 = fh.readlines()
for items in data_1:
    line_count+=1
    items = items.split()
    for words in items:
        word_count+=1

fh.seek(0)

data_2 = fh.read()
for chr in data_2:
    chr_count+=1


print("No. of lines in the text file is", line_count)
print("No. of words in the text file is", word_count)
print("No. of characters in the text file is", chr_count)

fh.close()