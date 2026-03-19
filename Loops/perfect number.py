#program to check whether the user entered number is a perfect number
num = int(input("Enter number:"))
sum = 0
for i in range(1, num // 2 + 1):
    if num % i == 0:
            sum += i
if sum == num:
    print(num, "is a perfect number.")
else:
    print(num, "is not a perfect number.")