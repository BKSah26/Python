num = int(input("Enter number:"))
i = 0
sum = 0
string = str(num)
while i < len(string) :
    rem = num%10
    sum+=rem
    num=num//10
    i+=1
print(sum)
