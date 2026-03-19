import random

print(random.random())
print(random.randint(1, 10))
print(random.randrange(0, 10, 2))

str1 = "Koi mujhko yeh bataye kyun yeh doori aur majboori, iss duniya ki kya story kiske haath mein iski dori."
list_1 = ["CSK", "SRH", "LSG", "GT", "PBKS", "RR", "RCB", "KKR", "DC", "MI"]
tuple1 = ("CSK", "SRH", "LSG", "GT", "PBKS", "RR", "RCB", "KKR", "DC", "MI")
print(random.choice(str1))
print(random.choice(list_1))
print(random.choice(tuple1))