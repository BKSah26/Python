#program that returns the first n terms of fibonacci series, where n is entered by user
n = int(input("Enter no. of terms of the Fibonacci series:"))
s0 = 0
s1 = 1
print(s0)
print(s1)
for i in range(n-2):
    s2 = s0+s1
    print(s2)
    s0=s1
    s1=s2