#program to check whether the user entered number is a palindrome
num = int(input("Enter number to check:"))
rev = 0
rem = 0
temp = num
while temp > 0:
    rem = temp % 10
    rev = rev * 10 + rem
    temp //= 10
if rev == num:
    print(num, "is a palindrome.")
else:
    print(num, "is not a palindrome.")