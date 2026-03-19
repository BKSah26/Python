#Program to create a function with string as parameter which replaces all vowels with '*'

def Replace(string):
    dum_str = str()
    vowels = "aeiou"
    for i in string:
        if i.lower() in vowels:
            dum_str+="*"
        else:
            dum_str+=i
    print(dum_str)

user_str = input("Enter string:")
Replace(user_str)