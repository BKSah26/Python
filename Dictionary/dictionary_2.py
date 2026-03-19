#Dictionary Functions

dict1 = {"Apple": "Red", "Mango": "Yellow", "Banana": "Yellow"}
dict2 = {"Guava": "Green", "Grapes": "Green"}
print(len(dict1), "len()")   #returns the length of the dictionary

print(dict1.keys())   #returns the keys of the dictionary
print(dict1.values())   #returns the values of the dictionary
print(dict1.items())   #returns the key-value pairs of the dictionary

print(dict1.get("Mango"), ".get()")   #returns the value of the searched key in the dictionary

dict1.update(dict2)   #joins two dictionaries
print(dict1, ".update()")

del dict1["Mango"]   #deletes the specified key of the dictionary
print(dict1, "del")
dict1.popitem()
print(dict1, ".popitem()")

dict1.clear()
print(dict1, ".clear()")
