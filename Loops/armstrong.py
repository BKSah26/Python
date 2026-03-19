#program to check whether the user entered number is an armstrong
num = int(input("Enter a number to check:"))
power = len(str(num))
rem = 0
temp = num
sum = 0
for i in range(temp):
    rem = temp % 10
    rem **= power
    sum += rem
    temp //= 10
if num == sum:
    print(num, "is an armstrong.")
else:
    print(num, "is not an armstrong.")