fh = open("shinchan_1.txt", "r")
data = fh.read()
vowel_count = 0
cons_count = 0
digit_count = 0
vowels = "abcde"
for letters in data:
    if letters.isalpha() == True:
        if letters.lower() in vowels:
            vowel_count += 1
        else:
            cons_count += 1
    elif letters.isdigit() == True:
        digit_count += 1
print("No. of vowels in the file is ", vowel_count)
print("No. of consonants in the file is", cons_count)
print("No. of digits in the file is", digit_count)

fh.close()