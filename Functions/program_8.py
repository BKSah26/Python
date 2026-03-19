#local and global scope
a = 10
b = 5
print(a)
print(b)

def dummy():
    global a
    global b
    a+=10
    b+=10
    print(a)
    print(b)

dummy()
