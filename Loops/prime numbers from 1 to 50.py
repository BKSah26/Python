#program to print all the prime numbers between 1 and 50
for i in range(2, 50):
    for j in range(2, ((i//2)+1)):
        if i%j ==0:
            break
    else:
        print(i)