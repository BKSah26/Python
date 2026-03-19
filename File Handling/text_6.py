fh = open("shinchan_1.txt", "r")
data = fh.readlines()
chr_count = 0
word_count = 0
line_count = 0
for items in data:
    line_count+=1
    items = items.split()
    for words in items:
        word_count+=1
        for chr in words:
            chr_count+=1
print("No. of line in the text file is", line_count)
print("No. of words in the text file is", word_count)
print("No. of characters in the text file is", chr_count)

fh.close()