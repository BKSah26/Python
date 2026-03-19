#program that returns all the factors of number entered by user
num = int(input("Enter number:"))
i = 2
while i <((num//2)+1):
    if num%i == 0:
        print(i, "is a factor of", num)
    i+=1